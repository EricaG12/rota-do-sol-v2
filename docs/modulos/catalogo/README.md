> **Atualização local:** a configuração ativa é AUTH_PROVIDER=local com SQLite temporário e autenticação por cookie HttpOnly. Supabase/PostgreSQL externos permanecem pendentes. Consulte o guia atual no README da raiz.

# Catálogo e gestão

app.js conserva busca, cards e ordenação. Gestão genérica agora usa apiFetch/Bearer, não chave em sessionStorage. Gravações privadas nunca usam fallback local. API indisponível não impede visualizar o catálogo inicial público. Os catálogos detalhados continuam independentes.

[Configuração e limites atuais](../../../docs/AUTENTICACAO.md)
