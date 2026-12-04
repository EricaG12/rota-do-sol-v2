# Desenvolvimento Local — Rota do Sol 2.0

## 1. Apresentação

Este documento apresenta os procedimentos necessários
para configuração, instalação, execução e validação
do Rota do Sol 2.0 em ambiente local.

A arquitetura operacional utiliza Python, FastAPI
e PostgreSQL, com integração real entre frontend,
backend e banco de dados.

O ambiente local constitui a base de desenvolvimento
e validação antes da disponibilização da aplicação
em infraestrutura independente.

## 2. Objetivos

- Padronizar a configuração do ambiente.
- Facilitar a instalação do projeto.
- Garantir a reprodução do ambiente operacional.
- Orientar a configuração do PostgreSQL.
- Separar os ambientes de desenvolvimento e testes.
- Facilitar a manutenção do código.
- Orientar a execução dos testes automatizados.
- Preservar a segurança das credenciais.
- Facilitar a avaliação técnica e acadêmica.

## 3. Arquitetura local

    Navegador
        |
        v
    HTML + CSS + JavaScript
        |
        v
    FastAPI + Python
        |
        v
    Serviços e regras de negócio
        |
        v
    SQLAlchemy + Psycopg
        |
        v
    PostgreSQL

O frontend e o backend são disponibilizados
pela mesma aplicação FastAPI.

Não é necessário executar um servidor separado
para disponibilizar o frontend.

## 4. Requisitos do ambiente

| Componente          | Requisito ou referência                                            |
| ------------------- | ------------------------------------------------------------------ |
| Sistema operacional | Windows 10 ou 11                                                   |
| Python              | 3.12 recomendado                                                   |
| PostgreSQL          | 17, versão validada                                                |
| Git                 | Controle de versões                                                |
| Editor              | Visual Studio Code recomendado                                     |
| Terminal            | PowerShell                                                         |
| Navegador           | Navegador moderno                                                  |
| Node.js             | Necessário apenas para ferramentas e testes JavaScript específicos |

Outros sistemas operacionais poderão ser utilizados,
desde que sejam realizadas as adaptações necessárias
nos comandos de instalação e configuração.

A execução documentada foi validada em Windows.

## 5. Ambiente utilizado na validação

| Componente          | Versão           |
| ------------------- | ---------------- |
| Python              | 3.12.10          |
| PostgreSQL          | 17.9             |
| Git                 | 2.51.0.windows.1 |
| Sistema operacional | Windows          |
| Terminal            | PowerShell       |

As dependências Python são definidas no arquivo:

    backend/requirements.txt

Esse arquivo deve ser utilizado como referência
para instalação das bibliotecas da aplicação.

## 6. Estrutura do projeto

    codigo/
    |-- backend/
    |   |-- app/
    |   |-- migrations/
    |   |-- scripts/
    |   |-- tests/
    |   |-- requirements.txt
    |   |-- seed.json
    |   |-- README.md
    |
    |-- dist/
    |   |-- assets/
    |   |-- index.html
    |   |-- account.html
    |   |-- account.js
    |   |-- auth-client.js
    |   |-- README.md
    |
    |-- docs/
    |   |-- [arquivo historico externo]
    |   |-- evidencias/
    |   |-- modulos/
    |
    |-- contracts/
    |-- scripts/
    |-- frontend-tests/
    |-- sites-compat/
    |-- .env.example
    |-- .gitignore
    |-- alembic.ini
    |-- pytest.ini
    |-- README.md
    |-- CHANGELOG.md
    |-- DOCUMENTACAO_PENDENTE.md

A estrutura preserva componentes históricos
e componentes operacionais da versão atual.

Nem todos os módulos históricos participam
da execução do backend atual.

## 7. Verificação das ferramentas

Abra o terminal PowerShell e execute:

    python --version

    git --version

Para verificar o PostgreSQL:

    psql --version

Caso o PostgreSQL não esteja configurado
na variável PATH do Windows, utilize
o caminho completo do executável.

Exemplo para PostgreSQL 17:

    & "C:\Program Files\PostgreSQL\17\bin\psql.exe" --version

Para verificar o serviço:

    Get-Service postgresql*

O serviço correspondente à instalação
deverá estar em execução.

## 8. Configuração do PostgreSQL

A arquitetura atual utiliza PostgreSQL real.

O SQLite não constitui mais o banco
operacional do Rota do Sol 2.0.

São utilizados dois bancos independentes:

| Banco            | Finalidade             |
| ---------------- | ---------------------- |
| rota_do_sol      | Operações da aplicação |
| rota_do_sol_test | Testes automatizados   |

Também são utilizados usuários distintos:

| Usuário   | Finalidade                  |
| --------- | --------------------------- |
| rota_app  | Acesso ao banco operacional |
| rota_test | Acesso ao banco de testes   |

Essa separação reduz o risco de alterações
indevidas nos dados da aplicação durante
a execução dos testes.

## 9. Criação dos bancos e usuários

Os procedimentos desta seção destinam-se
a uma instalação nova.

Não recrie bancos ou usuários existentes
sem verificar previamente sua configuração.

Acesse o PostgreSQL com uma conta
administrativa autorizada:

    & "C:\Program Files\PostgreSQL\17\bin\psql.exe" -U postgres -h localhost -p 5432

Crie o banco operacional:

    CREATE DATABASE rota_do_sol;

Crie o usuário da aplicação:

    CREATE ROLE rota_app LOGIN;

Defina sua senha interativamente:

    \password rota_app

Conceda acesso ao banco:

    GRANT CONNECT ON DATABASE rota_do_sol TO rota_app;

Conecte-se ao banco operacional:

    \c rota_do_sol

Conceda as permissões necessárias
para utilização do esquema e das migrações:

    GRANT USAGE, CREATE ON SCHEMA public TO rota_app;

Crie o usuário dedicado aos testes:

    CREATE ROLE rota_test LOGIN;

Defina sua senha:

    \password rota_test

Crie o banco de testes:

    CREATE DATABASE rota_do_sol_test OWNER rota_test;

Restrinja a conexão pública aos bancos:

    REVOKE CONNECT ON DATABASE rota_do_sol FROM PUBLIC;

    REVOKE CONNECT ON DATABASE rota_do_sol_test FROM PUBLIC;

O usuário rota_app deverá acessar
somente o banco operacional.

O usuário rota_test deverá acessar
somente o banco de testes, entre os dois
bancos específicos do projeto.

As senhas devem ser definidas individualmente
e não devem ser compartilhadas ou versionadas.

Para encerrar o terminal PostgreSQL:

    \q

## 10. Verificação das permissões

Acesse o PostgreSQL com a conta administrativa
e execute:

    SELECT
        rolname,
        has_database_privilege(
            rolname,
            'rota_do_sol',
            'CONNECT'
        ) AS banco_operacional,
        has_database_privilege(
            rolname,
            'rota_do_sol_test',
            'CONNECT'
        ) AS banco_testes
    FROM pg_roles
    WHERE rolname IN ('rota_app', 'rota_test');

Resultado esperado:

| Usuário   | Banco operacional | Banco de testes |
| --------- | ----------------- | --------------- |
| rota_app  | true              | false           |
| rota_test | false             | true            |

Essa consulta permite verificar a separação
das permissões de conexão.

## 11. Criação do ambiente virtual

Abra o terminal na raiz do código-fonte,
onde se encontra o arquivo alembic.ini.

Crie o ambiente virtual:

    py -3.12 -m venv .venv

Ative o ambiente:

    .\.venv\Scripts\Activate.ps1

Atualize o gerenciador de pacotes:

    python -m pip install --upgrade pip

Instale as dependências:

    python -m pip install -r backend/requirements.txt

Caso já exista um ambiente virtual válido,
não é necessário recriá-lo.

Na configuração utilizada durante
o desenvolvimento, o ambiente virtual
também pode estar no diretório superior.

Nesse caso, a ativação a partir da raiz
do código será:

    ..\.venv\Scripts\Activate.ps1

Utilize somente o caminho correspondente
à instalação existente.

Ambientes virtuais não devem ser incluídos
no repositório Git.

## 12. Configuração das variáveis de ambiente

O projeto disponibiliza um arquivo de exemplo:

    .env.example

Caso ainda não exista um arquivo .env,
execute:

    Copy-Item .env.example .env

Não sobrescreva um arquivo .env existente
sem verificar suas configurações.

O arquivo .env deve ser configurado
com as credenciais locais.

Exemplo:

    AUTH_PROVIDER=local

    DATABASE_URL=postgresql+psycopg://rota_app:SENHA_APP@127.0.0.1:5432/rota_do_sol

    TEST_DATABASE_URL=postgresql+psycopg://rota_test:SENHA_TEST@127.0.0.1:5432/rota_do_sol_test

    APP_URL=http://127.0.0.1:8000

    LEGAL_READY=false
    TERMS_VERSION=2026-11-draft

    PRIVACY_READY=0
    PRIVACY_CONTROLLER=
    PRIVACY_CONTACT=tur.rotadosol@gmail.com

    AUTH_ENABLED=0
    REGISTRATION_ENABLED=0
    SITES_DEV_PREVIEW=0

    SUPABASE_URL=
    SUPABASE_PUBLISHABLE_KEY=
    SUPABASE_AUDIENCE=authenticated

Os valores SENHA_APP e SENHA_TEST
são exemplos e deverão ser substituídos
pelas credenciais locais correspondentes.

Caracteres reservados presentes nas senhas
devem receber a codificação apropriada
para utilização em URLs de conexão.

As variáveis LEGAL*READY, TERMS_VERSION
e SUPABASE*\* permanecem associadas
a configurações anteriores ou complementares.

Elas não substituem os controles operacionais
de privacidade e autenticação da versão atual.

A versão dos termos exigida pelo cadastro
operacional é definida em auth_validation.py.

## 13. Variáveis operacionais

| Variável             | Finalidade                                |
| -------------------- | ----------------------------------------- |
| AUTH_PROVIDER        | Identificação do provedor configurado     |
| DATABASE_URL         | Conexão com o banco operacional           |
| TEST_DATABASE_URL    | Conexão com o banco de testes             |
| APP_URL              | Origem da aplicação                       |
| PRIVACY_READY        | Condição de prontidão de privacidade      |
| PRIVACY_CONTROLLER   | Identificação do controlador              |
| PRIVACY_CONTACT      | Canal de contato                          |
| AUTH_ENABLED         | Disponibilidade da autenticação           |
| REGISTRATION_ENABLED | Disponibilidade do cadastro               |
| SITES_DEV_PREVIEW    | Habilitação controlada de desenvolvimento |

O provedor operacional utilizado é local.

As configurações de autenticação externa
não são necessárias para executar
o fluxo atual de autenticação.

## 14. Habilitação da autenticação local

Para testar cadastro, login, perfil
e solicitação comercial em ambiente local,
configure:

    AUTH_ENABLED=development
    REGISTRATION_ENABLED=development
    SITES_DEV_PREVIEW=1

Essa configuração permite a utilização
das funcionalidades autenticadas
em condições controladas de desenvolvimento.

A aplicação deve permanecer acessível
somente pelo endereço de loopback.

Não utilize essa configuração
para disponibilização pública.

A configuração padrão segura mantém
as funcionalidades autenticadas desabilitadas:

    AUTH_ENABLED=0
    REGISTRATION_ENABLED=0
    SITES_DEV_PREVIEW=0

## 15. Verificação da conexão com o banco

Com o ambiente virtual ativo
e o arquivo .env configurado, execute:

    python -c "from backend.app.config import database_url; from sqlalchemy import create_engine, text; e = create_engine(database_url(), hide_parameters=True); c = e.connect(); print(c.execute(text('SELECT current_user, current_database()')).fetchone()); c.close(); e.dispose()"

Resultado esperado:

    ('rota_app', 'rota_do_sol')

Para verificar o banco de testes:

    python -c "from backend.app.config import database_url; from sqlalchemy import create_engine, text; e = create_engine(database_url('TEST_DATABASE_URL'), hide_parameters=True); c = e.connect(); print(c.execute(text('SELECT current_user, current_database()')).fetchone()); c.close(); e.dispose()"

Resultado esperado:

    ('rota_test', 'rota_do_sol_test')

Essas verificações não exibem
as senhas utilizadas na conexão.

## 16. Aplicação das migrações

A estrutura do banco é gerenciada
pelo Alembic.

Execute:

    python -m alembic upgrade head

Verifique a revisão aplicada:

    python -m alembic current

Revisão esperada:

    0004_operational_schema (head)

A aplicação não deve depender
da criação manual de suas tabelas.

As alterações estruturais devem ser
controladas por migrações versionadas.

## 17. Estrutura do banco de dados

A configuração validada possui 15 tabelas:

    alembic_version
    contents
    local_accounts
    local_sessions
    login_throttles
    profiles
    revoked_sessions
    rota_administrative_audit
    rota_auth_limits
    rota_establishment_events
    rota_establishment_images
    rota_establishments
    rota_registered_users
    rota_registration_limits
    rota_sessions

As tabelas incluem estruturas operacionais,
estruturas históricas preservadas
e componentes preparados para continuidade.

A existência de uma tabela não significa
que todas as funcionalidades relacionadas
estejam disponíveis pela API.

## 18. Inicialização do catálogo turístico

Após a aplicação das migrações, execute:

    python -m backend.scripts.bootstrap

Em um banco operacional vazio,
o resultado esperado é:

    Catálogo carregado: 6 registros.

A carga inicial contempla:

| ID  | Conteúdo                 |
| --- | ------------------------ |
| 1   | Praias de Saquarema      |
| 2   | Turismo Religioso        |
| 3   | Gastronomia em Saquarema |
| 4   | Área do Surfista         |
| 5   | Onde ficar em Saquarema  |
| 6   | Eventos em Saquarema     |

O procedimento verifica a existência
de registros antes de realizar a carga.

Não deve duplicar o catálogo existente.

Os conteúdos turísticos detalhados
permanecem parcialmente organizados
em arquivos JavaScript e JSON.

A migração integral desses conteúdos
para o PostgreSQL não integra
o escopo atual.

## 19. Inicialização da aplicação

Execute na raiz do código-fonte:

    python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

O servidor deverá disponibilizar
a aplicação no endereço:

    http://127.0.0.1:8000

O parâmetro --reload permite
o recarregamento do servidor durante
alterações no código Python.

Esse parâmetro é destinado
ao desenvolvimento local.

Para encerrar a execução:

    Ctrl+C

Não utilize --host 0.0.0.0
com a configuração de desenvolvimento
autenticado.

## 20. Endereços disponíveis

| Recurso              | Endereço                               |
| -------------------- | -------------------------------------- |
| Portal turístico     | http://127.0.0.1:8000                  |
| Página de conta      | http://127.0.0.1:8000/account          |
| Documentação OpenAPI | http://127.0.0.1:8000/docs             |
| Saúde da aplicação   | http://127.0.0.1:8000/api/health       |
| Prontidão do banco   | http://127.0.0.1:8000/api/health/ready |
| Catálogo turístico   | http://127.0.0.1:8000/api/contents     |

A documentação OpenAPI permite consultar
os contratos HTTP disponibilizados
pela aplicação.

Nem todas as operações autenticadas
podem ser testadas diretamente
sem os cookies e controles de segurança
exigidos pelo backend.

## 21. Funcionalidades disponíveis

### 21.1. Portal turístico

- Exibição do catálogo.
- Pesquisa de conteúdos.
- Filtros por categoria.
- Filtros por localização.
- Consulta de praias.
- Consulta de eventos.
- Consulta de turismo religioso.
- Consulta de gastronomia.
- Consulta de hospedagens.
- Área do Surfista.
- Preferências de idioma.
- Tema claro e escuro.
- Consulta das páginas legais.

### 21.2. Autenticação

- Cadastro de usuário.
- Login por nome de usuário ou e-mail.
- Validação de credenciais.
- Proteção de senhas por Argon2id.
- Criação de sessões persistentes.
- Consulta da identidade autenticada.
- Consulta de permissões.
- Logout e revogação de sessão.

### 21.3. Perfil pessoal

- Consulta dos próprios dados.
- Atualização do nome completo.
- Atualização do nome de usuário.
- Atualização do endereço de e-mail.
- Validação de unicidade.
- Restrição de campos privilegiados.

### 21.4. Acesso comercial

- Criação de solicitação comercial.
- Consulta da solicitação.
- Persistência do estado.
- Prevenção de solicitações duplicadas.
- Verificação da habilitação comercial.

A aprovação administrativa e o gerenciamento
comercial completo permanecem pendentes.

## 22. Endpoints operacionais

### 22.1. Catálogo e infraestrutura

| Método | Endpoint           |
| ------ | ------------------ |
| GET    | /api/health        |
| GET    | /api/health/ready  |
| GET    | /api/contents      |
| GET    | /api/contents/{id} |

### 22.2. Autenticação

| Método | Endpoint            |
| ------ | ------------------- |
| GET    | /api/auth/register  |
| POST   | /api/auth/register  |
| POST   | /api/auth/login     |
| POST   | /api/auth/logout    |
| GET    | /api/auth/session   |
| GET    | /api/me             |
| GET    | /api/me/permissions |

### 22.3. Perfil e acesso comercial

| Método | Endpoint                   |
| ------ | -------------------------- |
| GET    | /api/me/profile            |
| PATCH  | /api/me/profile            |
| GET    | /api/me/commercial-request |
| POST   | /api/me/commercial-request |
| GET    | /api/merchant/access       |

As rotas privadas anteriores
que não integram os contratos operacionais
permanecem bloqueadas ou indisponíveis.

## 23. Segurança do ambiente local

A arquitetura operacional contempla:

- Proteção de senhas por Argon2id.
- Tokens de sessão aleatórios.
- Hash SHA-256 dos tokens persistidos.
- Cookies HttpOnly.
- Cookies Secure.
- SameSite=Lax.
- Expiração de sessões.
- Revogação de sessões.
- Proteção contra CSRF.
- Verificação de origem.
- Limitação de tentativas.
- Controle centralizado de permissões.
- Separação dos bancos de dados.
- Restrição de campos privilegiados.
- Respostas sensíveis com no-store.

Esses mecanismos não substituem
uma auditoria completa de segurança.

## 24. Testes automatizados

Os testes devem utilizar exclusivamente
o banco dedicado:

    rota_do_sol_test

Não configure o banco operacional
como destino dos testes.

O backend verifica a separação
entre DATABASE_URL e TEST_DATABASE_URL.

A configuração do banco de testes
deve utilizar um nome terminado em \_test.

Para executar a suíte geral:

    python -m pytest -q -rs --tb=short

Para executar os testes de perfil
e solicitação comercial:

    python -m pytest backend/tests/test_profile_operational.py -q --tb=short

Para verificar a sintaxe dos arquivos Python:

    python -m compileall -q backend

## 25. Resultados dos testes

Última execução consolidada:

    04/12/2026

| Indicador         |      Resultado |
| ----------------- | -------------: |
| Testes coletados  |            258 |
| Testes aprovados  |            214 |
| Testes com falha  |              0 |
| Testes ignorados  |             44 |
| Avisos técnicos   |              5 |
| Tempo de execução | 22,14 segundos |

Os 46 testes específicos de perfil
e acesso comercial estão incluídos
na quantidade total de testes aprovados.

Os testes ignorados incluem testes históricos
e verificações com dependências adicionais.

Os resultados não representam
a aprovação dos testes ignorados.

A suíte JavaScript histórica não foi
reexecutada durante a última consolidação.

## 26. Validação manual do portal

Com a aplicação em execução:

1. Acesse a página inicial.
2. Verifique a apresentação dos seis cards.
3. Confira o carregamento das imagens.
4. Utilize a pesquisa.
5. Utilize os filtros de categoria.
6. Utilize os filtros de localização.
7. Consulte a agenda de eventos.
8. Verifique os recursos de navegação.
9. Alterne entre português e inglês.
10. Alterne entre tema claro e escuro.
11. Consulte os termos e a política de privacidade.
12. Abra a página de conta.

A validação local realizada confirmou
o funcionamento dos principais recursos
turísticos examinados.

Uma auditoria completa de acessibilidade
e compatibilidade entre dispositivos
permanece pendente.

## 27. Validação manual da autenticação

Utilize exclusivamente dados fictícios
durante os testes de desenvolvimento.

Procedimento:

1. Acesse a página de conta.
2. Selecione a opção de cadastro.
3. Preencha os dados solicitados.
4. Utilize uma senha entre 15 e 128 caracteres.
5. Confirme a senha.
6. Registre o aceite solicitado.
7. Conclua o cadastro.
8. Realize o login.
9. Verifique a identificação da conta.
10. Recarregue a página.
11. Confirme a persistência da sessão.
12. Retorne ao portal.
13. Acesse novamente a página de conta.
14. Encerre a sessão.
15. Verifique a perda do acesso autenticado.

O fluxo de cadastro, login,
persistência de sessão e logout
foi validado em navegador.

## 28. Validação manual do perfil

Com uma conta autenticada:

1. Acesse a seção de dados pessoais.
2. Altere o nome completo.
3. Salve as alterações.
4. Recarregue a página.
5. Verifique a persistência do novo nome.
6. Consulte o registro no PostgreSQL.

A atualização do nome completo
foi validada manualmente.

A atualização do nome de usuário
e do endereço de e-mail foi contemplada
pelos testes automatizados.

A titularidade do endereço de e-mail
não é confirmada por serviço externo.

## 29. Validação manual do acesso comercial

Com uma conta autenticada:

1. Acesse a seção de acesso comercial.
2. Selecione a opção de solicitação.
3. Confirme o envio.
4. Verifique o estado de análise.
5. Recarregue a página.
6. Confirme a persistência da solicitação.
7. Consulte o registro no PostgreSQL.

O estado esperado após a criação é:

    pending

O envio da solicitação não concede
automaticamente habilitação comercial.

O fluxo de criação e persistência
foi validado manualmente.

## 30. Consulta dos registros no PostgreSQL

Para consultar o banco operacional:

    & "C:\Program Files\PostgreSQL\17\bin\psql.exe" -U rota_app -h 127.0.0.1 -p 5432 -d rota_do_sol -W

Para listar as tabelas:

    \dt

Para consultar contas de desenvolvimento:

    SELECT
        full_name,
        username,
        role,
        merchant_request_status
    FROM rota_registered_users;

Para consultar solicitações comerciais:

    SELECT
        username,
        merchant_request_id,
        merchant_request_status,
        merchant_request_created_at
    FROM rota_registered_users
    WHERE merchant_request_id IS NOT NULL;

Não inclua hashes de senhas,
tokens ou outros dados sensíveis
nas evidências acadêmicas.

## 31. Moderação e administração

A arquitetura contempla os papéis:

    tourist
    moderator
    admin

O cadastro cria exclusivamente
contas com o papel tourist.

A habilitação comercial é independente
do papel da conta.

Não existe administrador padrão
com credenciais predefinidas.

Os painéis completos de moderação
e administração ainda não estão
operacionais na arquitetura atual.

Não utilize procedimentos históricos
de promoção administrativa sem verificar
sua compatibilidade com o esquema atual.

A criação do primeiro administrador
operacional deverá ser objeto
de procedimento específico e autorizado.

Consulte:

[Modulo de Moderação](MODULO_MODERACAO.md).

## 32. Diagnóstico de problemas

### 32.1. PostgreSQL indisponível

Verifique:

    Get-Service postgresql*

Confirme se o serviço está em execução
e se a porta configurada corresponde
à instalação local.

### 32.2. Erro de autenticação no PostgreSQL

Verifique:

- Nome do usuário.
- Senha configurada.
- Nome do banco.
- Permissões de conexão.
- Endereço e porta.
- Codificação dos caracteres da senha.

Não divulgue a URL completa de conexão
em registros de erro compartilhados.

### 32.3. Tabelas inexistentes

Verifique a revisão Alembic:

    python -m alembic current

Caso necessário, aplique as migrações:

    python -m alembic upgrade head

### 32.4. Catálogo vazio

Verifique:

    http://127.0.0.1:8000/api/contents

Caso o banco esteja vazio,
execute o bootstrap:

    python -m backend.scripts.bootstrap

### 32.5. Cadastro ou login indisponível

Verifique as variáveis:

    AUTH_ENABLED
    REGISTRATION_ENABLED
    SITES_DEV_PREVIEW

Confirme que a aplicação está sendo
executada exclusivamente em loopback.

Reinicie o servidor após alterações
nas configurações do arquivo .env.

### 32.6. Erro na execução dos testes

Verifique:

- Ambiente virtual ativo.
- Dependências instaladas.
- Serviço PostgreSQL disponível.
- Banco de testes existente.
- Credenciais independentes.
- Sufixo \_test no nome do banco.
- Separação entre DATABASE_URL
  e TEST_DATABASE_URL.

Não substitua globalmente DATABASE_URL
pela URL do banco de testes.

A configuração e as fixtures existentes
gerenciam o ambiente de testes.

### 32.7. Porta 8000 ocupada

Verifique os processos associados à porta:

    Get-NetTCPConnection -LocalPort 8000 -ErrorAction SilentlyContinue

Identifique o processo antes
de realizar qualquer encerramento.

Caso seja necessário utilizar outra porta,
ajuste também a configuração da origem
da aplicação.

## 33. Proteção de credenciais e arquivos locais

Não devem ser publicados:

- Arquivos .env com credenciais reais.
- Senhas do PostgreSQL.
- Tokens de autenticação.
- Chaves privadas.
- Bancos de dados locais.
- Exportações contendo dados pessoais.
- Ambientes virtuais.
- Arquivos temporários.
- Backups contendo informações sensíveis.
- Logs contendo informações privadas.

O arquivo .env.example deve conter
somente valores demonstrativos.

O arquivo .gitignore estabelece
as exclusões destinadas ao versionamento.

Antes de publicar o repositório,
deverá ser realizada uma revisão
dos arquivos efetivamente versionados.

## 34. Renomeação ou transferência do projeto

O ambiente virtual pode conter
referências ao caminho original
de sua criação.

Ao renomear ou transferir o diretório,
recomenda-se recriar o ambiente virtual
e reinstalar as dependências.

A transferência do código-fonte
não transfere automaticamente
os dados do PostgreSQL.

O banco permanece associado
à instalação do servidor PostgreSQL.

Uma eventual transferência dos dados
deverá utilizar procedimento específico
de exportação, importação e validação.

## 35. Limitações do ambiente atual

A configuração operacional possui
restrições destinadas ao desenvolvimento local.

Permanecem pendentes:

- Configuração de hospedagem independente.
- Conexão com PostgreSQL remoto.
- Configuração de HTTPS em produção.
- Configuração de domínio.
- Revisão dos controles de origem.
- Revisão jurídica e operacional.
- Confirmação de e-mail.
- Recuperação de senha.
- Google OAuth.
- Autenticação multifator.
- Gerenciamento comercial completo.
- Moderação operacional.
- Administração operacional.
- Migração de dados da infraestrutura anterior.

A publicação externa exige adequação
controlada da configuração atual.

## 36. Diretrizes de publicação

A arquitetura local foi validada
como preparação para disponibilização
em infraestrutura independente.

A publicação deverá contemplar:

- Revisão das configurações.
- Proteção das credenciais.
- Banco de dados adequado.
- Comunicação HTTPS.
- Validação dos controles de segurança.
- Revisão das condições de privacidade.
- Testes no ambiente publicado.

A escolha definitiva da infraestrutura
e a execução da publicação
deverão ser registradas separadamente.

Não utilizar configurações de desenvolvimento
como substituição das configurações
necessárias à produção.

## 37. Documentação acadêmica

Os procedimentos apresentados
permitem reproduzir o ambiente técnico
e demonstrar a integração real
entre frontend, backend e PostgreSQL.

A documentação técnica deverá permanecer
alinhada aos requisitos funcionais,
requisitos não funcionais,
casos de uso e regras de negócio
anteriormente aprovados.

As funcionalidades pendentes
não devem ser apresentadas
como implementadas ou homologadas.

A atualização dos capítulos acadêmicos
e da matriz de rastreabilidade
constitui uma etapa complementar.

## 38. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- [Autenticação](AUTENTICACAO.md)
- [Decisões arquiteturais](DECISOES_ARQUITETURAIS.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- Documentação histórica (arquivado separadamente)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 39. Considerações finais

O ambiente local do Rota do Sol 2.0
estabelece uma base integrada
para desenvolvimento, manutenção,
validação e avaliação acadêmica.

A utilização de PostgreSQL real,
migrações versionadas,
autenticação própria e testes automatizados
representa uma evolução significativa
em relação às implementações anteriores.

Os procedimentos documentados permitem
reproduzir a configuração operacional,
respeitando as particularidades
de cada ambiente de instalação.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Manual técnico de desenvolvimento local.

**Última atualização:** 04/12/2026.
