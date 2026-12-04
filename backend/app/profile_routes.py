"""Rotas de perfil pessoal e solicitação de acesso comercial."""

from fastapi import APIRouter, Request, Depends
from starlette.concurrency import run_in_threadpool
from sqlalchemy.exc import SQLAlchemyError

from . import profile_service as service
from .auth_service import AuthFailure

from .auth_routes import (
    factory_dependency,
    require_session,
    reply,
    body,
    BodyFailure,
)


router = APIRouter()


ROUTE_METHODS = {
    '/api/me/profile': ('GET', 'PATCH'),
    '/api/me/commercial-request': ('GET', 'POST'),
    '/api/merchant/access': ('GET',),
}

PATHS = tuple(ROUTE_METHODS)


def operate(request, factory, data):
    """Executa as operações protegidas pela autenticação."""

    path = request.url.path
    method = request.method
    write = method != 'GET'

    try:
        identity = require_session(
            request,
            factory,
            write=write,
        )

        user_id = identity['user']['id']

        if path == '/api/me/profile':

            if method == 'GET':
                return reply(
                    service.get_profile(
                        factory,
                        user_id,
                    )
                )

            return reply(
                service.update_profile(
                    factory,
                    user_id,
                    data,
                )
            )

        if path == '/api/me/commercial-request':

            if method == 'GET':
                return reply(
                    service.get_commercial_request(
                        factory,
                        user_id,
                    )
                )

            return reply(
                service.create_commercial_request(
                    factory,
                    user_id,
                    data,
                ),
                201,
            )

        if path == '/api/merchant/access':
            return reply(
                service.get_commercial_access(
                    factory,
                    user_id,
                )
            )

        return reply(
            {'message': 'Não encontrado.'},
            404,
        )

    except AuthFailure as error:
        return reply(
            error.body,
            error.status,
        )

    except (
        SQLAlchemyError,
        RuntimeError,
        ValueError,
        UnicodeError,
    ):
        return reply(
            {
                'message': (
                    'Não foi possível concluir agora. '
                    'Tente novamente.'
                )
            },
            503,
        )


async def endpoint(
    request: Request,
    factory=Depends(factory_dependency),
):
    """Valida o método HTTP e recebe o corpo da requisição."""

    path = request.url.path
    method = request.method

    allowed = ROUTE_METHODS[path]

    if method not in allowed:
        return reply(
            {'message': 'Método não permitido.'},
            405,
            headers={
                'Allow': ', '.join(allowed),
            },
        )

    data = None

    if method != 'GET':

        content_type = (
            request.headers
            .get('content-type', '')
            .split(';', 1)[0]
            .strip()
            .lower()
        )

        if content_type != 'application/json':
            return reply(
                {'message': 'Envie JSON.'},
                415,
            )

        try:
            data = await body(request, 8192)

        except BodyFailure as error:

            if error.large:
                return reply(
                    {'message': 'Solicitação muito grande.'},
                    413,
                )

            return reply(
                {'message': 'Confira os dados informados.'},
                422,
            )

    return await run_in_threadpool(
        operate,
        request,
        factory,
        data,
    )


for path, allowed in ROUTE_METHODS.items():

    for method in (
        'GET',
        'POST',
        'PATCH',
        'PUT',
        'DELETE',
        'HEAD',
        'OPTIONS',
    ):
        router.add_api_route(
            path,
            endpoint,
            methods=[method],
            include_in_schema=method in allowed,
            name=(
                path.strip('/').replace('/', '_')
                + '_'
                + method.lower()
            ),
        )