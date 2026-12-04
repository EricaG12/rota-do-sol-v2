/* Preferências locais aplicadas antes da página para evitar flashes do tema. */
(()=>{let theme='light',lang='pt';try{theme=localStorage.getItem('rota-theme')||'light';lang=localStorage.getItem('rota-language')||'pt'}catch{}document.documentElement.dataset.theme=theme==='dark'?'dark':'light';document.documentElement.lang=lang==='en'?'en':'pt-BR';})();
