/*
 * Rota do Sol
 * Cliente HTTP da autenticação, perfil pessoal
 * e solicitação de acesso comercial.
 * A sessão é mantida pelo servidor em cookie HttpOnly.
 */

let csrfToken = null;

async function request(path, method = 'GET', body) {
    const headers = {
        'Accept': 'application/json'
    };

    if (body !== undefined) {
        headers['Content-Type'] = 'application/json';
    }

    if (csrfToken && method !== 'GET') {
        headers['X-CSRF-Token'] = csrfToken;
    }

    const response = await fetch(path, {
        method,
        headers,
        credentials: 'same-origin',
        cache: 'no-store',
        ...(body !== undefined
            ? { body: JSON.stringify(body) }
            : {})
    });

    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
        const error = new Error(
            data.message ||
            data.detail ||
            'Não foi possível concluir a solicitação.'
        );

        error.status = response.status;
        error.fields = data.errors || {};

        if (response.status === 401) {
            csrfToken = null;
        }

        throw error;
    }

    return data;
}


/* Cadastro */

export async function registrationConfig() {
    return request('/api/auth/register');
}

export async function registerAccount(data) {
    return request('/api/auth/register', 'POST', {
        full_name: data.full_name,
        username: data.username,
        email: data.email,
        password: data.password,
        confirm_password: data.confirm_password,
        accept_terms: data.accept_terms,
        terms_version: data.terms_version
    });
}


/* Sessão e autenticação */

export async function getSession() {
    const data = await request('/api/auth/session');

    csrfToken = data.user
        ? data.csrf_token || null
        : null;

    return data;
}

export async function login(identifier, password) {
    csrfToken = null;

    await request('/api/auth/login', 'POST', {
        identifier,
        password
    });

    const session = await getSession();

    if (!session.user) {
        throw new Error(
            'Não foi possível confirmar a sessão.'
        );
    }

    return session;
}


/* Proteção das operações autenticadas de escrita */

async function requireActiveSession() {
    const session = await getSession();

    if (!session.user || !csrfToken) {
        const error = new Error(
            'Sua sessão não está ativa. Entre novamente.'
        );

        error.status = 401;

        throw error;
    }

    return session;
}


/* Identidade e permissões */

export async function getProfile() {
    const data = await request('/api/me');

    return data.user;
}

export async function getPermissions() {
    const data = await request('/api/me/permissions');

    return data.permissions;
}


/* Perfil pessoal completo */

export async function getPersonalProfile() {
    const data = await request('/api/me/profile');

    return data.profile;
}

export async function updatePersonalProfile(data) {
    await requireActiveSession();

    const editable = {};

    for (const field of [
        'full_name',
        'username',
        'email'
    ]) {
        if (
            Object.prototype.hasOwnProperty.call(
                data,
                field
            )
        ) {
            editable[field] = data[field];
        }
    }

    return request(
        '/api/me/profile',
        'PATCH',
        editable
    );
}


/* Solicitação de acesso comercial */

export async function getCommercialRequest() {
    const data = await request(
        '/api/me/commercial-request'
    );

    return data.request;
}

export async function createCommercialRequest() {
    await requireActiveSession();

    return request(
        '/api/me/commercial-request',
        'POST',
        {}
    );
}

export async function getCommercialAccess() {
    const data = await request(
        '/api/merchant/access'
    );

    return data.commercial_access === true;
}


/* Encerramento da sessão */

export async function logout() {
    await getSession();

    if (!csrfToken) {
        throw new Error('Nenhuma sessão ativa.');
    }

    const data = await request(
        '/api/auth/logout',
        'POST'
    );

    csrfToken = null;

    return data;
}