> **Atualização local:** a configuração ativa é AUTH_PROVIDER=local com SQLite temporário e autenticação por cookie HttpOnly. Supabase/PostgreSQL externos permanecem pendentes. Consulte o guia atual no README da raiz.

# Camadas da API

main.py reúne aplicação e catálogo; auth.py valida identidade e permissões; accounts.py define contratos do próprio perfil; models.py define entidades; database.py cria sessões; repository.py mantém o CRUD; config.py lê ambiente. Não há armazenamento de senhas.

[Configuração e limites atuais](../../docs/AUTENTICACAO.md)
