
import { getSession } from './auth-client.js';

const accountLink = document.getElementById('accountLink');

let currentUser = null;
let checkingSession = false;

/* Identificacao do idioma */

function isEnglish() {

    const language =
        window.rotaPreferences?.language ||
        document.documentElement.lang;

    return String(language)
        .toLowerCase()
        .startsWith('en');
}

/* Atualizacao do cabecalho */

function updateAccountLink() {

    if (!accountLink) return;

    const english = isEnglish();

    const label = currentUser
        ? (english ? 'My account' : 'Minha conta')
        : (english ? 'Sign in' : 'Entrar');

    accountLink.href = '/account';

    accountLink.textContent = label;

    accountLink.setAttribute('aria-label', label);
}

/* Consulta da sessao ao FastAPI */

async function refreshSession() {

    if (checkingSession) return;

    checkingSession = true;

    try {

        const session = await getSession();

        currentUser =
            session.enabled === true
                ? session.user || null
                : null;

    } catch {

        currentUser = null;

    } finally {

        checkingSession = false;

        updateAccountLink();
    }
}

/* Atualizacao ao retornar para o portal */

window.addEventListener('pageshow', refreshSession);

document.addEventListener('visibilitychange', () => {

    if (document.visibilityState === 'visible') {

        refreshSession();
    }
});

/* Atualizacao quando o idioma mudar */

const languageObserver = new MutationObserver(() => {

    updateAccountLink();
});

languageObserver.observe(document.documentElement, {

    attributes: true,

    attributeFilter: ['lang']
});

/* Inicializacao */

updateAccountLink();

refreshSession();
