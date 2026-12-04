
"""Configuração do servidor para desenvolvimento e produção."""

import os
from urllib.parse import urlparse

from dotenv import load_dotenv
from sqlalchemy.engine import make_url


load_dotenv()

LOCAL_HOSTS = ("localhost", "127.0.0.1", "::1")


def value(name, default=""):
    return os.getenv(name, default).strip()


def environment():
    selected = value("APP_ENV", "development")

    if selected not in ("development", "production"):
        raise RuntimeError("APP_ENV inválido.")

    return selected


def auth_url():
    return value("SUPABASE_URL").rstrip("/")


def public_key():
    key = value("SUPABASE_PUBLISHABLE_KEY")

    if key.startswith("sb_secret_"):
        raise RuntimeError(
            "Use apenas chave pública publishable/anon."
        )

    if key.count(".") == 2:
        import jwt

        try:
            role = jwt.decode(
                key,
                options={"verify_signature": False}
            ).get("role")

        except jwt.PyJWTError:
            raise RuntimeError("Chave pública inválida.") from None

        if role != "anon":
            raise RuntimeError("Use somente chave anon pública.")

    return key


def provider():
    selected = value("AUTH_PROVIDER", "local")

    if selected not in ("local", "supabase"):
        raise RuntimeError("AUTH_PROVIDER inválido.")

    env = environment()

    app_url = urlparse(
        value("APP_URL", "http://127.0.0.1:8000")
    )

    if env == "production":
        if (
            app_url.scheme != "https"
            or not app_url.hostname
            or app_url.hostname in LOCAL_HOSTS
            or app_url.username
            or app_url.password
            or app_url.path not in ("", "/")
            or app_url.query
            or app_url.fragment
        ):
            raise RuntimeError(
                "APP_URL de produção deve utilizar HTTPS."
            )

    elif selected == "local":
        if app_url.hostname not in LOCAL_HOSTS:
            raise RuntimeError(
                "Autenticação em desenvolvimento restrita ao loopback."
            )

    return selected


def database_url(variable="DATABASE_URL"):
    """Valida conexões PostgreSQL locais e de produção."""

    if variable not in ("DATABASE_URL", "TEST_DATABASE_URL"):
        raise RuntimeError("Variável de banco inválida.")

    try:
        env = environment()
        url = make_url(value(variable))

        if (
            url.drivername != "postgresql+psycopg"
            or not url.host
            or not url.database
            or not url.username
        ):
            raise ValueError()

        if variable == "TEST_DATABASE_URL":

            if env == "production":
                raise ValueError()

            if (
                url.host not in LOCAL_HOSTS
                or not url.database.endswith("_test")
                or url.query
            ):
                raise ValueError()

            if value("DATABASE_URL"):
                main_url = make_url(value("DATABASE_URL"))

                if main_url.database == url.database:
                    raise ValueError()

        elif env == "development":

            if url.host not in LOCAL_HOSTS or url.query:
                raise ValueError()

        elif env == "production":

            if (
                url.host in LOCAL_HOSTS
                or url.database.endswith("_test")
                or not url.password
            ):
                raise ValueError()

            if set(url.query) - {"sslmode"}:
                raise ValueError()

            if url.query.get("sslmode") not in (
                "require",
                "verify-ca",
                "verify-full",
            ):
                raise ValueError()

        return url

    except Exception:
        raise RuntimeError(
            "Configuração PostgreSQL inválida. "
            "Produção exige conexão remota com SSL; "
            "testes exigem banco local separado com sufixo _test."
        ) from None
