
"""Política de segurança operacional para desenvolvimento e produção."""

import hashlib
import hmac
import re
import secrets
import threading

from datetime import datetime, timezone
from argon2 import PasswordHasher, Type
from argon2.exceptions import VerificationError, InvalidHashError

from .config import value, environment, provider, LOCAL_HOSTS


ROLES = ("tourist", "moderator", "admin")

COOKIE = "__Host-rota_session"

LIFETIME_SECONDS = 604800

HASHER = PasswordHasher(
    time_cost=2,
    memory_cost=19456,
    parallelism=1,
    hash_len=32,
    salt_len=16,
    type=Type.ID
)

HASH_LOCK = threading.Semaphore(1)


def utf8(text):
    return (
        text.encode("utf-16-le", "surrogatepass")
        .decode("utf-16-le", "replace")
        .encode("utf-8")
    )


def digest(text):
    return hashlib.sha256(utf8(text)).hexdigest()


def hash_password(password):
    with HASH_LOCK:
        return HASHER.hash(utf8(password))


def verify_password(password, encoded):
    if not isinstance(encoded, str):
        return False

    if not encoded.startswith("$argon2id$"):
        return False

    try:
        with HASH_LOCK:
            return HASHER.verify(encoded, utf8(password))

    except (VerificationError, InvalidHashError, ValueError):
        return False


DUMMY_HASH = hash_password(
    "Apenas comparação sem conta de usuário 123!"
)


def moment():
    return datetime.now(timezone.utc)


def milliseconds(dt):
    return int(dt.timestamp() * 1000)


def permissions_for(account):
    valid = account.get("role") in ROLES

    review = (
        valid
        and account["role"] in ("moderator", "admin")
    )

    return dict(
        profile_read=valid,
        profile_update=valid,
        commercial_request=valid,
        commercial_access=(
            valid
            and account.get("merchant_request_status") == "approved"
        ),
        commercial_requests_review=review,
        establishments_review=review,
        roles_manage=(
            valid and account["role"] == "admin"
        ),
        administrative_audit_read=(
            valid and account["role"] == "admin"
        )
    )


def has_permission(account, permission):
    return permissions_for(account).get(permission) is True


def development(request):
    """Permite recursos de desenvolvimento somente em loopback."""

    return (
        environment() == "development"
        and value("SITES_DEV_PREVIEW") == "1"
        and request.url.hostname in LOCAL_HOSTS
        and request.client is not None
        and request.client.host in LOCAL_HOSTS
    )


def enabled(request, key):
    """Controla a disponibilidade da autenticação e do cadastro."""

    if development(request) and value(key) == "development":
        return True

    return (
        value(key) == "1"
        and value("PRIVACY_READY") == "1"
        and bool(value("PRIVACY_CONTROLLER"))
        and bool(value("PRIVACY_CONTACT"))
    )


def origin(request):
    """Determina a origem autorizada da aplicação."""

    if environment() == "production":
        provider()
        return value("APP_URL").rstrip("/")

    return str(request.base_url).rstrip("/")


def secure(request):
    """Exige HTTPS em produção."""

    if environment() == "production":
        return (
            request.url.scheme == "https"
            and str(request.base_url).rstrip("/") == origin(request)
        )

    return (
        request.url.scheme == "https"
        or development(request)
    )


def safe_origin(request):
    """Protege operações contra requisições de outras origens."""

    return (
        secure(request)
        and request.headers.get("origin") == origin(request)
        and request.headers.get("sec-fetch-site") != "cross-site"
    )


def session_token(request):
    values = [
        item.strip().split("=", 1)[1]
        for item in request.headers.get("cookie", "").split(";")
        if item.strip().startswith(COOKIE + "=")
    ]

    if (
        len(values) == 1
        and re.fullmatch("[a-f0-9]{64}", values[0])
    ):
        return values[0]

    return None


def csrf_for(token):
    return digest("rota-csrf:" + token)


def same_csrf(actual, expected):
    return (
        isinstance(actual, str)
        and bool(re.fullmatch("[a-f0-9]{64}", actual))
        and hmac.compare_digest(actual, expected)
    )


def new_token():
    return secrets.token_hex(32)
