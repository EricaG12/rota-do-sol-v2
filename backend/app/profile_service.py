"""Operações de perfil pessoal e solicitação de acesso comercial."""

from datetime import timezone
from uuid import uuid4

from sqlalchemy import select, update, or_
from sqlalchemy.exc import IntegrityError

from . import auth_security as security
from .auth_service import AuthFailure, USERS
from .auth_validation import validate_profile_fields


EDITABLE_FIELDS = {
    'full_name',
    'username',
    'email',
}

PROFILE_FIELDS = (
    'id',
    'full_name',
    'username',
    'email',
    'role',
    'created_at',
    'updated_at',
)

REQUEST_FIELDS = (
    'merchant_request_id',
    'merchant_request_status',
    'merchant_request_created_at',
    'merchant_request_updated_at',
)

SELECT_FIELDS = tuple(
    USERS.c[field]
    for field in PROFILE_FIELDS + REQUEST_FIELDS
)


def iso_date(value):
    """Converte datas PostgreSQL para o formato JSON do Worker."""

    if value is None:
        return None

    return value.astimezone(timezone.utc).isoformat(
        timespec='milliseconds'
    ).replace('+00:00', 'Z')


def profile_dto(row):
    """Retorna somente os dados permitidos do perfil."""

    result = {
        field: row[field]
        for field in PROFILE_FIELDS
    }

    result['created_at'] = iso_date(row['created_at'])
    result['updated_at'] = iso_date(row['updated_at'])

    return result


def request_dto(row):
    """Retorna a solicitação comercial do próprio usuário."""

    if not row['merchant_request_id']:
        return None

    return {
        'id': row['merchant_request_id'],
        'user_id': row['id'],
        'status': row['merchant_request_status'],
        'created_at': iso_date(
            row['merchant_request_created_at']
        ),
        'updated_at': iso_date(
            row['merchant_request_updated_at']
        ),
    }


def get_account(db, user_id, lock=False):
    """Consulta a conta sem carregar senha ou outros dados sensíveis."""

    statement = select(*SELECT_FIELDS).where(
        USERS.c.id == user_id
    )

    if lock:
        statement = statement.with_for_update()

    row = db.execute(statement).mappings().first()

    if not row:
        raise AuthFailure(401, 'Entre na sua conta.')

    return row


def profile_conflicts(db, user_id, value):
    """Verifica duplicidade de usuário e e-mail."""

    rows = db.execute(
        select(
            USERS.c.username,
            USERS.c.email,
        ).where(
            USERS.c.id != user_id,
            or_(
                USERS.c.username == value['username'],
                USERS.c.email == value['email'],
            ),
        )
    ).mappings().all()

    errors = {}

    if any(
        row['username'] == value['username']
        for row in rows
    ):
        errors['username'] = (
            'Este nome de usuário já está em uso.'
        )

    if any(
        row['email'] == value['email']
        for row in rows
    ):
        errors['email'] = (
            'Este e-mail já está cadastrado.'
        )

    return errors


def get_profile(factory, user_id):
    """Consulta o perfil pessoal."""

    with factory() as db:
        row = get_account(db, user_id)
        return {'profile': profile_dto(row)}


def update_profile(factory, user_id, data):
    """Atualiza exclusivamente os campos pessoais permitidos."""

    if not isinstance(data, dict):
        raise AuthFailure(
            422,
            'Confira os dados informados.',
        )

    if not data or set(data) - EDITABLE_FIELDS:
        raise AuthFailure(
            422,
            'Campo não permitido.',
        )

    value = None

    try:
        with factory() as db, db.begin():
            row = get_account(db, user_id, lock=True)

            current = {
                field: row[field]
                for field in EDITABLE_FIELDS
            }

            errors, value = validate_profile_fields({
                **current,
                **data,
            })

            if errors:
                raise AuthFailure(
                    422,
                    'Confira os dados informados.',
                    errors=errors,
                )

            errors = profile_conflicts(
                db,
                user_id,
                value,
            )

            if errors:
                raise AuthFailure(
                    409,
                    'Confira os dados informados.',
                    errors=errors,
                )

            db.execute(
                update(USERS)
                .where(USERS.c.id == user_id)
                .values(
                    **value,
                    updated_at=security.moment(),
                )
            )

            saved = get_account(db, user_id)

            return {
                'message': 'Perfil salvo.',
                'profile': profile_dto(saved),
            }

    except IntegrityError:
        # A restrição UNIQUE protege contra alterações simultâneas.
        if value is not None:
            with factory() as db:
                errors = profile_conflicts(
                    db,
                    user_id,
                    value,
                )

            if errors:
                raise AuthFailure(
                    409,
                    'Confira os dados informados.',
                    errors=errors,
                )

        raise


def get_commercial_request(factory, user_id):
    """Consulta a solicitação de acesso comercial."""

    with factory() as db:
        row = get_account(db, user_id)

        return {
            'request': request_dto(row),
        }


def create_commercial_request(factory, user_id, data):
    """Cria uma única solicitação comercial por usuário."""

    if not isinstance(data, dict):
        raise AuthFailure(
            422,
            'Confira os dados informados.',
        )

    if data:
        raise AuthFailure(
            422,
            'Não envie dados adicionais nesta solicitação.',
        )

    with factory() as db, db.begin():
        row = get_account(db, user_id, lock=True)

        if row['merchant_request_id']:
            raise AuthFailure(
                409,
                'Você já possui uma solicitação. Consulte o status.',
                request=request_dto(row),
            )

        request_id = str(uuid4())
        now = security.moment()

        db.execute(
            update(USERS)
            .where(
                USERS.c.id == user_id,
                USERS.c.merchant_request_id.is_(None),
            )
            .values(
                merchant_request_id=request_id,
                merchant_request_status='pending',
                merchant_request_created_at=now,
                merchant_request_updated_at=now,
            )
        )

        saved = get_account(db, user_id)

        return {
            'message': 'Solicitação enviada para análise.',
            'request': request_dto(saved),
        }


def get_commercial_access(factory, user_id):
    """Verifica se o acesso comercial foi aprovado."""

    with factory() as db:
        row = get_account(db, user_id)

        permissions = security.permissions_for(row)

        if not permissions.get('commercial_access'):
            raise AuthFailure(
                403,
                'Seu acesso comercial ainda não foi aprovado.',
            )

        return {
            'commercial_access': True,
        }