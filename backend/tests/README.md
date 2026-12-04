> **Atualização local:** a configuração ativa é AUTH_PROVIDER=local com SQLite temporário e autenticação por cookie HttpOnly. Supabase/PostgreSQL externos permanecem pendentes. Consulte o guia atual no README da raiz.

# Testes

26 testes de API e autenticação. Fixtures usam SQLite por padrão, RSA de teste e rede simulada; TEST_DATABASE_URL habilita PostgreSQL isolado. Não equivalem a testes Google/Supabase reais.

[Configuração e limites atuais](../../docs/AUTENTICACAO.md)
