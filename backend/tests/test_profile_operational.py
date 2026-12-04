"""Testes operacionais de perfil pessoal e acesso comercial."""

from concurrent.futures import ThreadPoolExecutor

import pytest
import sqlalchemy as sa

from fastapi.testclient import TestClient

from backend.app.main import app
from backend.app import auth_security as sec

from test_auth_operational import (
    store,
    auth,
    register,
    login,
    cookie,
    U,
    ORIGIN,
)


PROFILE = '/api/me/profile'
COMMERCIAL = '/api/me/commercial-request'
ACCESS = '/api/merchant/access'
PERMISSIONS = '/api/me/permissions'


def authenticated(auth, username='turista_test'):
    """Cria uma conta fictícia e autentica o usuário."""

    response = register(auth, name=username)

    assert response.status_code == 201

    user_id = response.json()['user']['id']

    response = login(auth, identifier=username)

    assert response.status_code == 200

    session = auth[0].get('/api/auth/session').json()

    return user_id, {
        'x-csrf-token': session['csrf_token'],
    }


def test_get_own_profile(auth):

    user_id, headers = authenticated(auth)

    response = auth[0].get(PROFILE)

    assert response.status_code == 200

    profile = response.json()['profile']

    assert profile['id'] == user_id
    assert profile['full_name'] == 'Pessoa de Teste'
    assert profile['username'] == 'turista_test'
    assert profile['email'] == 'turista_test@example.invalid'
    assert profile['role'] == 'tourist'

    assert set(profile) == {
        'id',
        'full_name',
        'username',
        'email',
        'role',
        'created_at',
        'updated_at',
    }

    assert 'password_hash' not in response.text
    assert response.headers['cache-control'].startswith('no-store')


def test_update_profile_and_database_persistence(auth):

    user_id, headers = authenticated(auth)

    response = auth[0].patch(
        PROFILE,
        headers=headers,
        json={
            'full_name': ' Nome  Atualizado ',
            'username': ' NOVO_USUARIO ',
            'email': ' NOVO@EXAMPLE.INVALID ',
        },
    )

    assert response.status_code == 200

    profile = response.json()['profile']

    assert profile['full_name'] == 'Nome Atualizado'
    assert profile['username'] == 'novo_usuario'
    assert profile['email'] == 'novo@example.invalid'
    assert profile['role'] == 'tourist'

    with auth[1].connect() as connection:

        row = connection.execute(
            sa.select(U).where(U.c.id == user_id)
        ).mappings().one()

        assert row['full_name'] == 'Nome Atualizado'
        assert row['username'] == 'novo_usuario'
        assert row['email'] == 'novo@example.invalid'
        assert row['role'] == 'tourist'

    assert login(auth, identifier='novo_usuario').status_code == 200


def test_partial_profile_update(auth):

    user_id, headers = authenticated(auth)

    response = auth[0].patch(
        PROFILE,
        headers=headers,
        json={'full_name': 'Novo Nome'},
    )

    assert response.status_code == 200

    profile = response.json()['profile']

    assert profile['full_name'] == 'Novo Nome'
    assert profile['username'] == 'turista_test'
    assert profile['email'] == 'turista_test@example.invalid'


@pytest.mark.parametrize(
    'data,field',
    [
        ({'full_name': ''}, 'full_name'),
        ({'username': 'x'}, 'username'),
        ({'email': 'invalido'}, 'email'),
    ],
)
def test_invalid_profile_fields(auth, data, field):

    user_id, headers = authenticated(auth)

    response = auth[0].patch(
        PROFILE,
        headers=headers,
        json=data,
    )

    assert response.status_code == 422
    assert field in response.json()['errors']


@pytest.mark.parametrize(
    'data',
    [
        {},
        {'role': 'admin'},
        {'password': 'senha_nao_permitida'},
        {'merchant_request_status': 'approved'},
        {'id': 'outro_usuario'},
    ],
)
def test_forbidden_profile_fields(auth, data):

    user_id, headers = authenticated(auth)

    response = auth[0].patch(
        PROFILE,
        headers=headers,
        json=data,
    )

    assert response.status_code == 422

    profile = auth[0].get(PROFILE).json()['profile']

    assert profile['role'] == 'tourist'
    assert profile['id'] == user_id


@pytest.mark.parametrize(
    'data,field',
    [
        ({'username': 'segundo_usuario'}, 'username'),
        (
            {'email': 'segundo_usuario@example.invalid'},
            'email',
        ),
    ],
)
def test_duplicate_profile_identifiers(auth, data, field):

    assert register(
        auth,
        name='segundo_usuario',
    ).status_code == 201

    user_id, headers = authenticated(auth)

    response = auth[0].patch(
        PROFILE,
        headers=headers,
        json=data,
    )

    assert response.status_code == 409
    assert field in response.json()['errors']


def test_initial_commercial_request_is_empty(auth):

    authenticated(auth)

    response = auth[0].get(COMMERCIAL)

    assert response.status_code == 200
    assert response.json() == {'request': None}


def test_create_commercial_request_and_persistence(auth):

    user_id, headers = authenticated(auth)

    response = auth[0].post(
        COMMERCIAL,
        headers=headers,
        json={},
    )

    assert response.status_code == 201

    request = response.json()['request']

    assert request['user_id'] == user_id
    assert request['status'] == 'pending'
    assert request['id']

    assert auth[0].get(COMMERCIAL).json() == {
        'request': request,
    }

    with auth[1].connect() as connection:

        row = connection.execute(
            sa.select(U).where(U.c.id == user_id)
        ).mappings().one()

        assert row['merchant_request_id'] == request['id']
        assert row['merchant_request_status'] == 'pending'
        assert row['merchant_request_created_at'] is not None
        assert row['role'] == 'tourist'


def test_duplicate_commercial_request(auth):

    user_id, headers = authenticated(auth)

    first = auth[0].post(
        COMMERCIAL,
        headers=headers,
        json={},
    )

    second = auth[0].post(
        COMMERCIAL,
        headers=headers,
        json={},
    )

    assert first.status_code == 201
    assert second.status_code == 409

    assert (
        first.json()['request']
        == second.json()['request']
    )


@pytest.mark.parametrize(
    'data',
    [
        {'status': 'approved'},
        {'role': 'admin'},
        {'user_id': 'outro_usuario'},
        {'email': 'outro@example.invalid'},
        [],
    ],
)
def test_commercial_request_rejects_extra_fields(auth, data):

    user_id, headers = authenticated(auth)

    response = auth[0].post(
        COMMERCIAL,
        headers=headers,
        json=data,
    )

    assert response.status_code == 422

    assert auth[0].get(COMMERCIAL).json() == {
        'request': None,
    }


def test_commercial_access_before_approval(auth):

    user_id, headers = authenticated(auth)

    assert auth[0].get(ACCESS).status_code == 403

    assert auth[0].post(
        COMMERCIAL,
        headers=headers,
        json={},
    ).status_code == 201

    assert auth[0].get(ACCESS).status_code == 403

    permissions = auth[0].get(
        PERMISSIONS
    ).json()['permissions']

    assert permissions['commercial_access'] is False


@pytest.mark.parametrize(
    'status,expected',
    [
        ('approved', 200),
        ('rejected', 403),
    ],
)
def test_commercial_access_after_review(auth, status, expected):

    user_id, headers = authenticated(auth)

    assert auth[0].post(
        COMMERCIAL,
        headers=headers,
        json={},
    ).status_code == 201

    # Simula uma decisão administrativa no banco de teste.
    # O endpoint de moderação será implementado posteriormente.

    with auth[1].begin() as connection:

        connection.execute(
            U.update()
            .where(U.c.id == user_id)
            .values(
                merchant_request_status=status,
                merchant_request_updated_at=sec.moment(),
            )
        )

    response = auth[0].get(ACCESS)

    assert response.status_code == expected

    if status == 'approved':
        assert response.json() == {
            'commercial_access': True,
        }

    permissions = auth[0].get(
        PERMISSIONS
    ).json()['permissions']

    assert permissions['commercial_access'] == (
        status == 'approved'
    )

    assert permissions['roles_manage'] is False

    profile = auth[0].get(PROFILE).json()['profile']

    assert profile['role'] == 'tourist'


@pytest.mark.parametrize(
    'method,path',
    [
        ('GET', PROFILE),
        ('PATCH', PROFILE),
        ('GET', COMMERCIAL),
        ('POST', COMMERCIAL),
        ('GET', ACCESS),
    ],
)
def test_profile_requires_authentication(auth, method, path):

    response = auth[0].request(
        method,
        path,
        json={} if method != 'GET' else None,
    )

    assert response.status_code == 401


@pytest.mark.parametrize(
    'method,path,data',
    [
        ('PATCH', PROFILE, {'full_name': 'Alteração'}),
        ('POST', COMMERCIAL, {}),
    ],
)
@pytest.mark.parametrize(
    'mode',
    [
        'missing',
        'invalid',
        'origin',
        'cross-site',
    ],
)
def test_profile_csrf_protection(auth, method, path, data, mode):

    user_id, headers = authenticated(auth)

    if mode == 'missing':
        headers = {}

    elif mode == 'invalid':
        headers['x-csrf-token'] = '0' * 64

    elif mode == 'origin':
        headers['origin'] = 'https://evil.test'

    elif mode == 'cross-site':
        headers['sec-fetch-site'] = 'cross-site'

    response = auth[0].request(
        method,
        path,
        headers=headers,
        json=data,
    )

    assert response.status_code == 403

    profile = auth[0].get(PROFILE).json()['profile']

    assert profile['full_name'] == 'Pessoa de Teste'

    assert auth[0].get(COMMERCIAL).json() == {
        'request': None,
    }


def test_profile_isolation_between_users(auth):

    first_id, headers = authenticated(auth)

    assert auth[0].post(
        COMMERCIAL,
        headers=headers,
        json={},
    ).status_code == 201

    auth[0].cookies.clear()

    second_id, headers = authenticated(
        auth,
        username='segundo_usuario',
    )

    assert first_id != second_id

    response = auth[0].get(
        PROFILE,
        params={'user_id': first_id},
    )

    assert response.status_code == 200
    assert response.json()['profile']['id'] == second_id

    assert auth[0].get(COMMERCIAL).json() == {
        'request': None,
    }

    assert auth[0].patch(
        PROFILE,
        headers=headers,
        json={'full_name': 'Segundo Nome'},
    ).status_code == 200

    with auth[1].connect() as connection:

        first = connection.execute(
            sa.select(U).where(U.c.id == first_id)
        ).mappings().one()

        assert first['full_name'] == 'Pessoa de Teste'
        assert first['merchant_request_status'] == 'pending'


def test_concurrent_commercial_requests(auth):

    user_id, headers = authenticated(auth)

    token = auth[0].cookies.get(sec.COOKIE)

    def work(_):

        with TestClient(
            app,
            base_url=ORIGIN,
            headers={'origin': ORIGIN},
        ) as client:

            response = client.post(
                COMMERCIAL,
                headers={
                    'cookie': f'{sec.COOKIE}={token}',
                    **headers,
                },
                json={},
            )

            return response.status_code

    with ThreadPoolExecutor(max_workers=2) as pool:

        statuses = list(pool.map(work, range(2)))

    assert sorted(statuses) == [201, 409]


@pytest.mark.parametrize(
    'method,path',
    [
        ('POST', PROFILE),
        ('DELETE', PROFILE),
        ('PATCH', COMMERCIAL),
        ('DELETE', COMMERCIAL),
        ('POST', ACCESS),
    ],
)
def test_unsupported_profile_methods(auth, method, path):

    response = auth[0].request(
        method,
        path,
        json={},
    )

    assert response.status_code == 405


def test_profile_disabled_by_privacy_flags(auth, monkeypatch):

    authenticated(auth)

    monkeypatch.setenv('PRIVACY_READY', '0')

    assert auth[0].get(PROFILE).status_code == 503
    assert auth[0].get(COMMERCIAL).status_code == 503
    assert auth[0].get(ACCESS).status_code == 503


def test_profile_openapi_contract(auth):

    paths = auth[0].get('/openapi.json').json()['paths']

    assert set(paths[PROFILE]) == {'get', 'patch'}
    assert set(paths[COMMERCIAL]) == {'get', 'post'}
    assert set(paths[ACCESS]) == {'get'}