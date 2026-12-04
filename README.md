
# Rota do Sol 2.0 — Plataforma Digital de Turismo

## 1. Apresentação

O Rota do Sol 2.0 é uma plataforma digital de turismo desenvolvida para o município de Saquarema, no estado do Rio de Janeiro.

O projeto integra as atividades acadêmicas da disciplina Projeto de Extensão Integrador V (PEI V), da Universidade de Vassouras.

A plataforma tem como objetivo centralizar informações turísticas, promover estabelecimentos comerciais locais, facilitar o acesso a serviços e contribuir para o desenvolvimento turístico e econômico do município.

A versão 2.0 representa uma evolução estrutural, tecnológica e funcional do projeto original, consolidando uma arquitetura Full Stack baseada em HTML, CSS, JavaScript, Python, FastAPI e PostgreSQL.

Esta versão estabelece a integração efetiva entre interface, processamento das regras de negócio e persistência de dados em um banco de dados relacional.

### 1.1. Identificação do projeto

| Identificação | Valor |
|---|---|
| Nome oficial | Rota do Sol 2.0 |
| Marca da plataforma | Rota do Sol |
| Versão do projeto | 2.0 |
| Diretório padronizado | Rota_do_Sol_V2 |
| Repositório planejado | rota-do-sol-v2 |
| Banco principal | rota_do_sol |
| Banco de testes | rota_do_sol_test |
| Ano | 2026 |

### 1.2. Evolução do projeto

A segunda geração da plataforma foi desenvolvida com os seguintes objetivos:

- Reestruturar a arquitetura tecnológica.
- Organizar e consolidar o código-fonte.
- Estabelecer comunicação real entre frontend e backend.
- Implementar persistência em PostgreSQL.
- Implementar autenticação e gerenciamento de sessões.
- Permitir o gerenciamento de dados pessoais.
- Implementar solicitações de acesso comercial.
- Aprimorar a segurança da aplicação.
- Estabelecer testes automatizados.
- Padronizar a documentação técnica e acadêmica.
- Preparar o sistema para hospedagem independente.

A identidade visual e a finalidade turística do projeto original foram preservadas.

## 2. Tecnologias utilizadas

### 2.1. Frontend

- HTML5.
- CSS3.
- JavaScript.
- Interface responsiva.
- Temas claro e escuro.
- Suporte aos idiomas português e inglês.
- Comunicação com o backend por meio de requisições HTTP e JSON.

### 2.2. Backend

- Python 3.12.
- FastAPI.
- Uvicorn.
- SQLAlchemy.
- Alembic.
- Psycopg.
- Pydantic.
- Argon2.
- Python-dotenv.

### 2.3. Banco de dados

- PostgreSQL 17.
- Migrações versionadas.
- Separação entre os ambientes de desenvolvimento e testes.
- Controle de permissões de acesso.
- Restrições de integridade.
- Persistência de contas, sessões e solicitações comerciais.

### 2.4. Desenvolvimento e testes

- Visual Studio Code.
- Git.
- GitHub.
- Pytest.
- HTTPX.
- Node.js para testes JavaScript e componentes auxiliares.

### 2.5. Versões do ambiente local validado

| Tecnologia | Versão |
|---|---|
| Python | 3.12.10 |
| PostgreSQL | 17.9 |
| Git | 2.51.0.windows.1 |
| Sistema operacional | Windows |
| Terminal | PowerShell |

As versões das dependências Python encontram-se definidas no arquivo `backend/requirements.txt`.

## 3. Arquitetura do sistema

A arquitetura principal do Rota do Sol 2.0 é organizada em três camadas.

```text
+----------------------------------------+
|                FRONTEND                |
|         HTML, CSS e JavaScript         |
+----------------------------------------+
                    |
                    | HTTP / JSON
                    |
+----------------------------------------+
|                 BACKEND                |
|            Python e FastAPI           |
|     Validacao, autenticacao e regras   |
|               de negocio               |
+----------------------------------------+
                    |
                    | SQLAlchemy / Psycopg
                    |
+----------------------------------------+
|             BANCO DE DADOS             |
|               PostgreSQL               |
|       Persistencia e integridade       |
+----------------------------------------+
```

### 3.1. Camada de apresentação

O frontend é responsável por:

- Apresentar informações turísticas.
- Disponibilizar mecanismos de pesquisa e filtragem.
- Receber dados informados pelos usuários.
- Enviar requisições ao backend.
- Apresentar respostas e mensagens do sistema.
- Gerenciar a interação visual com os usuários.

### 3.2. Camada de aplicação

O backend é responsável por:

- Processar requisições HTTP.
- Validar dados recebidos.
- Aplicar regras de negócio.
- Gerenciar autenticação.
- Gerenciar sessões.
- Verificar permissões.
- Processar solicitações comerciais.
- Comunicar-se com o banco de dados.
- Retornar respostas estruturadas em JSON.

### 3.3. Camada de persistência

O PostgreSQL é responsável por:

- Armazenar informações persistentes.
- Manter registros de usuários.
- Armazenar informações de sessões.
- Registrar solicitações comerciais.
- Preservar a integridade dos dados.
- Aplicar restrições e relacionamentos definidos no esquema.

### 3.4. Integração entre as camadas

A integração foi validada no ambiente local mediante operações reais realizadas pelo navegador, processadas pelo FastAPI e persistidas no PostgreSQL.

Foram validados os seguintes fluxos:

- Consulta do catálogo turístico.
- Cadastro de usuário.
- Autenticação.
- Persistência de sessão.
- Encerramento de sessão.
- Consulta de dados pessoais.
- Alteração do nome do usuário.
- Envio de solicitação comercial.
- Persistência do status da solicitação comercial.

As alterações realizadas no perfil e na solicitação comercial foram confirmadas diretamente no banco de dados.

Componentes de compatibilidade e implementações anteriores permanecem preservados para referência técnica, sem representar a arquitetura operacional principal da versão 2.0.

## 4. Estrutura do projeto

```text
codigo/
├── backend/
│   ├── app/
│   ├── legacy/
│   ├── migrations/
│   │   └── versions/
│   ├── scripts/
│   ├── tests/
│   ├── .env.example
│   ├── requirements.txt
│   └── README.md
├── contracts/
├── dist/
├── docs/
├── drizzle/
├── frontend-tests/
├── scripts/
├── sites-compat/
├── .env.example
├── .gitignore
├── alembic.ini
├── package.json
├── package-lock.json
├── pytest.ini
├── render.yaml
├── DOCUMENTACAO_PENDENTE.md
└── README.md
```

### 4.1. Responsabilidades dos diretórios

| Diretório | Responsabilidade |
|---|---|
| backend/app | Aplicação FastAPI e módulos do backend |
| backend/migrations | Versionamento da estrutura do banco |
| backend/tests | Testes automatizados em Python |
| backend/scripts | Scripts auxiliares e operacionais |
| backend/legacy | Implementações anteriores preservadas |
| contracts | Contratos compartilhados |
| dist | Arquivos utilizados na apresentação do frontend |
| docs | Documentação acadêmica e técnica |
| frontend-tests | Testes automatizados do frontend |
| sites-compat | Componentes de compatibilidade da arquitetura anterior |
| drizzle | Artefatos de persistência da arquitetura anterior |
| scripts | Scripts auxiliares do projeto |

### 4.2. Principais módulos do backend

| Arquivo | Responsabilidade |
|---|---|
| main.py | Inicialização da aplicação e integração das rotas |
| config.py | Configurações do ambiente |
| database.py | Conexão e gerenciamento de sessões do banco |
| models.py | Modelos de dados |
| operational_models.py | Modelos do esquema operacional |
| schemas.py | Validação e estruturação dos dados |
| repository.py | Operações relacionadas ao catálogo |
| auth_routes.py | Endpoints de autenticação |
| auth_service.py | Regras de negócio da autenticação |
| auth_security.py | Mecanismos de segurança e permissões |
| auth_validation.py | Validação de dados de autenticação e perfil |
| profile_routes.py | Endpoints de perfil e solicitação comercial |
| profile_service.py | Regras de negócio do perfil e acesso comercial |

### 4.3. Principais arquivos do frontend

| Arquivo | Responsabilidade |
|---|---|
| dist/index.html | Página principal do portal |
| dist/app.js | Interações e apresentação do catálogo |
| dist/account.html | Interface de autenticação e conta |
| dist/account.js | Gerenciamento das interações da conta |
| dist/auth-client.js | Comunicação com a API de autenticação e perfil |
| dist/login-visual.css | Estilização da interface de autenticação |
| dist/privacy.html | Política de privacidade |
| dist/terms.html | Termos de utilização |
| dist/portal.js | Funcionalidades complementares do portal |

## 5. Perfis de acesso

O escopo do projeto contempla cinco atores.

| Ator | Responsabilidade |
|---|---|
| Visitante | Consultar informações públicas sem autenticação |
| Turista | Utilizar funcionalidades vinculadas à conta pessoal |
| Comerciante | Gerenciar estabelecimentos mediante autorização comercial |
| Moderador | Analisar solicitações e conteúdos submetidos à moderação |
| Administrador | Gerenciar permissões e operações administrativas |

### 5.1. Papéis técnicos

O esquema operacional utiliza os seguintes papéis:

| Papel | Identificador |
|---|---|
| Turista | tourist |
| Moderador | moderator |
| Administrador | admin |

A autorização comercial é independente do papel principal da conta.

Um turista pode solicitar acesso comercial sem que seja necessária a criação de uma nova identidade.

### 5.2. Situação dos perfis na versão 2.0

| Perfil | Situação |
|---|---|
| Visitante | Funcional |
| Turista | Funcional em ambiente local |
| Comerciante | Solicitação de acesso implementada |
| Moderador | Papel previsto; painel operacional pendente |
| Administrador | Papel previsto; painel operacional pendente |

A existência de papéis e permissões no backend não representa, isoladamente, a conclusão de todas as funcionalidades associadas a esses atores.

## 6. Funcionalidades do projeto

### 6.1. Portal turístico

A plataforma disponibiliza seis categorias principais de informações turísticas:

- Praias de Saquarema.
- Turismo religioso.
- Gastronomia.
- Área do surfista.
- Hospedagem.
- Eventos.

O portal também disponibiliza:

- Pesquisa de informações.
- Filtros por categoria.
- Filtros por localização.
- Agenda de eventos.
- Informações de rotas.
- Notícias.
- Galerias de imagens.
- Planejamento de viagem.
- Alternância entre português e inglês.
- Alternância entre tema claro e escuro.
- Política de privacidade.
- Termos de utilização.

As informações complementares do portal podem utilizar arquivos de dados próprios do frontend.

A integração do catálogo principal com PostgreSQL não significa que todas as informações turísticas detalhadas estejam armazenadas no banco relacional.

### 6.2. Cadastro de usuários

O cadastro operacional permite:

- Informar nome completo.
- Definir nome de usuário.
- Informar endereço de e-mail.
- Definir senha.
- Confirmar senha.
- Registrar a aceitação dos termos aplicáveis.

O backend realiza validações, verifica conflitos de identificação e armazena as informações da conta no PostgreSQL.

As contas são inicialmente registradas com o papel `tourist`.

### 6.3. Autenticação

A autenticação operacional permite:

- Login por nome de usuário ou e-mail.
- Validação das credenciais.
- Criação de sessão.
- Persistência da sessão.
- Consulta da sessão ativa.
- Encerramento da sessão.
- Redirecionamento ao portal.

O login foi validado mediante utilização de uma conta fictícia no ambiente local.

A autenticação por provedores externos não integra o fluxo operacional validado desta versão.

### 6.4. Gerenciamento do perfil

O usuário autenticado pode:

- Consultar seus dados pessoais.
- Alterar o nome completo.
- Alterar o nome de usuário.
- Alterar o endereço de e-mail.

O backend aplica validações e verifica conflitos de identificação.

A alteração do nome completo foi validada de ponta a ponta pelo navegador e confirmada diretamente no PostgreSQL.

Os demais campos possuem cobertura de testes automatizados no backend.

### 6.5. Solicitação de acesso comercial

O usuário autenticado pode enviar uma solicitação de acesso comercial.

A operação registra:

- Identificador único da solicitação.
- Identificação do usuário solicitante.
- Status da solicitação.
- Data de criação.
- Data de atualização.

Os estados previstos são:

| Estado | Identificador |
|---|---|
| Pendente | pending |
| Aprovado | approved |
| Rejeitado | rejected |

O envio de uma solicitação não concede automaticamente acesso comercial.

A aprovação depende de autorização administrativa ou de moderação.

O envio e a persistência do estado pendente foram validados no ambiente local.

A aprovação e a rejeição por meio de um painel operacional permanecem pendentes.

### 6.6. Funcionalidades pendentes

As seguintes funcionalidades permanecem previstas no escopo geral, mas não integram o conjunto operacional homologado da versão 2.0:

- Painel funcional do moderador.
- Painel funcional do administrador.
- Aprovação e rejeição de solicitações comerciais.
- Gerenciamento de estabelecimentos pelo comerciante.
- Gerenciamento operacional de imagens comerciais.
- Moderação de estabelecimentos.
- Gerenciamento administrativo de papéis.
- Consulta administrativa de registros de auditoria.
- Descoberta automática de novos eventos.
- Migração de registros das arquiteturas anteriores.

As estruturas de dados e os componentes existentes relacionados a essas funcionalidades permanecem preservados para evolução futura.

## 7. Banco de dados

O Rota do Sol 2.0 utiliza PostgreSQL como banco de dados relacional principal.

### 7.1. Ambiente de desenvolvimento

| Configuração | Valor |
|---|---|
| SGBD | PostgreSQL 17.9 |
| Servidor | 127.0.0.1 |
| Porta | 5432 |
| Banco | rota_do_sol |
| Usuário | rota_app |
| Codificação prevista | UTF-8 |

### 7.2. Ambiente de testes

| Configuração | Valor |
|---|---|
| SGBD | PostgreSQL 17.9 |
| Servidor | 127.0.0.1 |
| Porta | 5432 |
| Banco | rota_do_sol_test |
| Usuário | rota_test |
| Codificação prevista | UTF-8 |

Os bancos possuem usuários distintos e permissões de conexão isoladas.

O usuário de testes não possui autorização para conectar-se ao banco principal.

O usuário da aplicação não possui autorização para conectar-se ao banco de testes.

### 7.3. Migrações

O versionamento da estrutura do banco é realizado pelo Alembic.

| Revisão | Descrição |
|---|---|
| 0001 | Estrutura inicial de conteúdos e perfis |
| 0002 | Proteção de dados privados |
| 0003 | Contas e sessões locais |
| 0004 | Estrutura operacional do Rota do Sol |

Revisão atual validada:

```text
0004 (head)
```

As quatro migrações foram executadas com sucesso em PostgreSQL real em 04/12/2026.

### 7.4. Tabelas existentes

O banco principal possui 15 tabelas:

- alembic_version
- contents
- local_accounts
- local_sessions
- login_throttles
- profiles
- revoked_sessions
- rota_administrative_audit
- rota_auth_limits
- rota_establishment_events
- rota_establishment_images
- rota_establishments
- rota_registered_users
- rota_registration_limits
- rota_sessions

As estruturas anteriores de contas e sessões permanecem preservadas juntamente com o esquema operacional.

A existência de uma tabela não implica que todas as operações relacionadas estejam disponíveis na interface.

### 7.5. Persistência validada

Foram confirmadas operações reais de persistência relacionadas a:

- Catálogo turístico.
- Cadastro de contas.
- Autenticação e sessões.
- Atualização de dados pessoais.
- Solicitação de acesso comercial.

As verificações foram realizadas por meio da aplicação, de testes automatizados e de consultas SQL.

## 8. Requisitos para execução local

- Python 3.12.
- PostgreSQL 17.
- Git.
- PowerShell, no ambiente Windows.
- Ambiente virtual Python.
- Bancos de desenvolvimento e testes previamente configurados.
- Node.js, quando necessário para testes JavaScript.

A aplicação operacional utiliza os arquivos de frontend disponibilizados no diretório `dist`.

## 9. Configuração do ambiente

Os comandos apresentados nesta seção devem ser executados na raiz do código-fonte, onde se encontram os arquivos `alembic.ini`, `pytest.ini` e `README.md`.

### 9.1. Criar o ambiente virtual

```powershell
py -3.12 -m venv .venv
```

### 9.2. Ativar o ambiente virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

Caso o ambiente virtual esteja localizado no diretório imediatamente superior:

```powershell
..\.venv\Scripts\Activate.ps1
```

Ambientes virtuais não devem ser transferidos entre computadores ou diretórios como substituição ao procedimento de instalação.

Em caso de alteração do caminho do projeto, recomenda-se recriar o ambiente virtual.

### 9.3. Instalar as dependências

```powershell
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
```

### 9.4. Preparar os bancos de dados

Devem ser disponibilizados dois bancos PostgreSQL:

- `rota_do_sol`, destinado à aplicação.
- `rota_do_sol_test`, destinado aos testes.

Devem ser configurados usuários distintos, com permissões restritas aos respectivos bancos.

O usuário da aplicação deve possuir as permissões necessárias para executar as migrações e utilizar as tabelas do sistema.

O usuário de testes deve possuir as permissões necessárias para criar e remover os esquemas temporários utilizados pela suíte de testes.

### 9.5. Configurar as variáveis de ambiente

Caso ainda não exista um arquivo `.env`:

```powershell
Copy-Item .env.example .env
```

Exemplo de configuração padrão:

```env
AUTH_PROVIDER=local

DATABASE_URL=postgresql+psycopg://rota_app:SENHA_APP@127.0.0.1:5432/rota_do_sol

TEST_DATABASE_URL=postgresql+psycopg://rota_test:SENHA_TEST@127.0.0.1:5432/rota_do_sol_test

APP_URL=http://127.0.0.1:8000

LEGAL_READY=false
TERMS_VERSION=2026-11-draft

AUTH_ENABLED=0
REGISTRATION_ENABLED=0
PRIVACY_READY=0

PRIVACY_CONTROLLER=
PRIVACY_CONTACT=tur.rotadosol@gmail.com

SITES_DEV_PREVIEW=0

SUPABASE_URL=
SUPABASE_PUBLISHABLE_KEY=
SUPABASE_AUDIENCE=authenticated
```

Substituir os valores fictícios pelas credenciais locais, utilizando codificação de URL quando necessário.

O arquivo `.env` contém informações confidenciais e não deve ser publicado ou incluído no controle de versão.

As variáveis de compatibilidade com arquiteturas anteriores não representam, isoladamente, integrações operacionais.

A versão efetiva dos termos utilizada pelo fluxo de cadastro é definida pelo módulo operacional de validação e disponibilizada pela API.

### 9.6. Habilitação para demonstração local

Para demonstrações exclusivamente locais, utilizando dados fictícios, podem ser utilizadas as seguintes configurações:

```env
AUTH_ENABLED=development
REGISTRATION_ENABLED=development
SITES_DEV_PREVIEW=1
```

Essa configuração destina-se exclusivamente ao ambiente de desenvolvimento em endereço de loopback.

Não deve ser utilizada como mecanismo de habilitação pública.

Após a demonstração, recomenda-se retornar os valores ao estado padrão:

```env
AUTH_ENABLED=0
REGISTRATION_ENABLED=0
SITES_DEV_PREVIEW=0
```

A habilitação pública depende do atendimento das exigências técnicas, operacionais e de privacidade aplicáveis.

## 10. Migrações e inicialização dos dados

### 10.1. Aplicar as migrações

```powershell
python -m alembic upgrade head
```

### 10.2. Verificar a revisão atual

```powershell
python -m alembic current
```

Resultado esperado:

```text
0004 (head)
```

### 10.3. Consultar o histórico

```powershell
python -m alembic history --verbose
```

### 10.4. Inicializar o catálogo turístico

Após a aplicação das migrações, executar:

```powershell
python -m backend.scripts.bootstrap
```

O procedimento permite inicializar o catálogo turístico quando a tabela de conteúdos estiver vazia.

Na inicialização validada foram carregados seis registros:

| Categoria | Conteúdo |
|---|---|
| Praias | Praias de Saquarema |
| Atrativos | Turismo Religioso |
| Gastronomia | Gastronomia em Saquarema |
| Surfe | Área do Surfista |
| Hospedagem | Onde ficar em Saquarema |
| Eventos | Eventos em Saquarema |

O procedimento não deve ser utilizado para substituir indiscriminadamente dados existentes.

## 11. Inicialização do servidor

Executar na raiz do código-fonte:

```powershell
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

### 11.1. Endereços locais

| Recurso | Endereço |
|---|---|
| Portal | http://127.0.0.1:8000 |
| Minha conta | http://127.0.0.1:8000/account |
| Catálogo | http://127.0.0.1:8000/api/contents |
| Swagger | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI | http://127.0.0.1:8000/openapi.json |

O portal, a página de conta e os endpoints utilizados nos fluxos operacionais foram acessados durante a validação local.

A disponibilidade dos demais recursos deve ser confirmada conforme a configuração utilizada.

O parâmetro `--reload` destina-se exclusivamente ao desenvolvimento.

### 11.2. Principais endpoints operacionais

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/health | Verificação da aplicação |
| GET | /api/ready | Verificação de disponibilidade |
| GET | /api/contents | Consulta do catálogo |
| GET | /api/contents/{id} | Consulta de conteúdo |
| GET | /api/auth/register | Configuração do cadastro |
| POST | /api/auth/register | Cadastro de usuário |
| POST | /api/auth/login | Autenticação |
| POST | /api/auth/logout | Encerramento da sessão |
| GET | /api/auth/session | Consulta da sessão |
| GET | /api/me | Identificação do usuário |
| GET | /api/me/permissions | Consulta de permissões |
| GET | /api/me/profile | Consulta de dados pessoais |
| PATCH | /api/me/profile | Atualização de dados pessoais |
| GET | /api/me/commercial-request | Consulta da solicitação comercial |
| POST | /api/me/commercial-request | Criação da solicitação comercial |
| GET | /api/merchant/access | Verificação do acesso comercial |

Os endpoints privados dependem de autenticação e das permissões aplicáveis.

Operações protegidas de escrita utilizam mecanismos de proteção contra requisições indevidas.

Rotas administrativas e comerciais ainda não integradas permanecem indisponíveis.

## 12. Testes automatizados e validação

### 12.1. Execução dos testes do backend

```powershell
python -m pytest -q -rs --tb=short
```

Os testes de integração devem utilizar exclusivamente o banco destinado aos testes.

Nenhum teste destrutivo deve ser executado no banco principal.

### 12.2. Resultado consolidado

Data da execução: 04/12/2026.

| Indicador | Resultado |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos | 5 |
| Tempo de execução | 22,14 segundos |

Resultado apresentado pelo Pytest:

```text
214 passed, 44 skipped, 5 warnings in 22.14s
```

Todos os testes executados foram aprovados.

### 12.3. Testes ignorados

Os 44 testes ignorados são classificados da seguinte forma:

- 42 testes relacionados a contratos históricos preservados.
- 2 testes de comparação com a implementação anterior, dependentes de Node.js e hash-wasm no ambiente de qualidade.

Os testes ignorados não devem ser contabilizados como testes aprovados.

### 12.4. Avisos identificados

Os cinco avisos estão relacionados a:

- Depreciação da integração entre HTTPX e Starlette TestClient.
- Configuração de separação de caminhos do Alembic.

Os avisos não impediram a aprovação dos testes executados.

Sua revisão permanece registrada como manutenção técnica futura.

### 12.5. Testes de perfil e acesso comercial

A suíte específica de perfil e solicitação comercial apresentou:

```text
46 passed, 2 warnings
```

Esses testes integram o total consolidado de 214 testes aprovados.

A cobertura inclui:

- Consulta do próprio perfil.
- Atualização de dados pessoais.
- Validação de campos.
- Verificação de conflitos de identificação.
- Controle de acesso.
- Proteção contra alterações indevidas.
- Criação de solicitação comercial.
- Prevenção de solicitações duplicadas.
- Validação de permissões.
- Proteção de operações autenticadas.
- Verificação de concorrência.

Os estados aprovado e rejeitado foram exercitados em testes controlados do backend, sem representar a conclusão de um painel de moderação.

### 12.6. Testes do frontend

O projeto preserva testes JavaScript no diretório `frontend-tests`.

Comando existente:

```powershell
node --test frontend-tests/auth-client.test.mjs
```

A compatibilidade dessa suíte com os contratos atualizados deve ser revisada antes de sua utilização como evidência de homologação da versão 2.0.

Os resultados consolidados apresentados neste documento referem-se à suíte Python executada em PostgreSQL.

### 12.7. Validação funcional manual

| Funcionalidade | Resultado |
|---|---|
| Inicialização do FastAPI | Validado |
| Comunicação com PostgreSQL | Validado |
| Carregamento do catálogo | Validado |
| Apresentação das seis categorias | Validado |
| Cadastro de usuário | Validado |
| Login | Validado |
| Persistência da sessão | Validado |
| Logout | Validado |
| Consulta do perfil | Validado |
| Alteração do nome completo | Validado |
| Persistência da alteração | Validado |
| Solicitação comercial | Validado |
| Persistência do status pendente | Validado |

A validação manual foi realizada no ambiente local com dados fictícios.

Os resultados não representam uma homologação integral de produção ou de todos os requisitos previstos no escopo acadêmico.

## 13. Segurança

### 13.1. Mecanismos implementados

A versão operacional contempla:

- Armazenamento de senhas mediante Argon2id.
- Validação de dados recebidos pela API.
- Controle de autenticação no backend.
- Gerenciamento de sessões.
- Armazenamento protegido dos identificadores de sessão.
- Cookies com atributos de segurança.
- Proteção contra CSRF.
- Verificação da origem de requisições protegidas.
- Limitação de tentativas de autenticação.
- Controle de acesso baseado em permissões.
- Separação entre bancos de desenvolvimento e testes.
- Restrições de acesso às funcionalidades não integradas.
- Prevenção de solicitações comerciais duplicadas.
- Controle de exposição de dados pessoais nas respostas da API.

### 13.2. Proteção do repositório

O arquivo `.gitignore` estabelece exclusões para:

- Variáveis de ambiente confidenciais.
- Ambientes virtuais.
- Arquivos temporários.
- Arquivos de backup.
- Bancos de dados locais.
- Chaves privadas.
- Dependências instaladas.
- Artefatos auxiliares gerados.

Os arquivos `.env.example` devem conter exclusivamente valores ilustrativos e configurações não confidenciais.

A exclusão de arquivos pelo Git não substitui a revisão de segurança antes da publicação.

### 13.3. Limitações e requisitos de produção

O ambiente local validado não deve ser considerado uma configuração pronta para produção.

Antes da disponibilização pública, devem ser avaliados:

- Configuração de HTTPS.
- Credenciais exclusivas para produção.
- Configuração segura das variáveis de ambiente.
- Compatibilidade com o banco de dados hospedado.
- Configuração do domínio.
- Revisão dos mecanismos de autenticação.
- Monitoramento e registro de falhas.
- Política de backups.
- Procedimentos de recuperação.
- Revisão de privacidade e proteção de dados.

Credenciais compartilhadas durante o desenvolvimento devem ser substituídas antes de eventual utilização em ambientes externos.

## 14. Privacidade e proteção de dados

O tratamento de dados pessoais deverá observar os princípios e requisitos da Lei Geral de Proteção de Dados Pessoais, Lei nº 13.709/2018.

O projeto contempla como requisitos:

- Finalidade do tratamento.
- Adequação e necessidade.
- Minimização da coleta.
- Transparência.
- Segurança das informações.
- Direitos dos titulares.
- Identificação do controlador.
- Definição das bases legais aplicáveis.
- Política de retenção e exclusão.
- Canal de atendimento relacionado à privacidade.

### 14.1. Contato institucional

E-mail:

tur.rotadosol@gmail.com

### 14.2. Documentos disponibilizados

- Política de privacidade.
- Termos de utilização.

A disponibilização desses documentos não representa, isoladamente, conformidade integral com a legislação.

### 14.3. Habilitação de contas

O cadastro e a autenticação permanecem desabilitados na configuração padrão.

A utilização em ambiente local para demonstração técnica deve ocorrer exclusivamente com dados fictícios.

A habilitação pública depende da conclusão das exigências aplicáveis de privacidade, identificação do controlador, definição das bases legais e revisão da segurança operacional.

## 15. Estado atual do desenvolvimento

Última atualização: 04/12/2026.

### 15.1. Infraestrutura e integração

| Componente | Situação |
|---|---|
| Python | Instalado e validado |
| Git | Instalado |
| PostgreSQL | Instalado e operacional |
| Ambiente virtual | Configurado no ambiente validado |
| Dependências Python | Instaladas |
| Banco principal | Criado e validado |
| Banco de testes | Criado e validado |
| Usuários do banco | Configurados |
| Isolamento dos bancos | Validado |
| Variáveis de ambiente | Configuradas |
| Comunicação Python/PostgreSQL | Validada |
| Migrações | Concluídas |
| Estrutura do banco | 15 tabelas criadas |
| Inicialização do FastAPI | Validada |
| Integração frontend/backend | Validada nos fluxos principais |
| Integração backend/PostgreSQL | Validada |

### 15.2. Funcionalidades

| Componente | Situação |
|---|---|
| Portal turístico | Funcional |
| Catálogo principal | Integrado ao PostgreSQL |
| Pesquisa e filtros | Validados manualmente |
| Temas claro e escuro | Validados manualmente |
| Português e inglês | Validados manualmente |
| Cadastro de usuários | Validado localmente |
| Login e logout | Validados localmente |
| Gerenciamento de sessões | Validado localmente |
| Consulta do perfil | Validada localmente |
| Edição do perfil | Nome validado de ponta a ponta |
| Solicitação comercial | Validada de ponta a ponta |
| Painel do moderador | Pendente |
| Painel do administrador | Pendente |
| Área do comerciante | Pendente |
| Aprovação comercial | Pendente de integração operacional |
| Gerenciamento de estabelecimentos | Pendente de integração operacional |

### 15.3. Qualidade e entrega

| Componente | Situação |
|---|---|
| Testes automatizados Python | 214 aprovados |
| Falhas nos testes executados | Nenhuma |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Validação funcional principal | Concluída localmente |
| Documentação técnica | Em atualização |
| Documentação acadêmica | Em consolidação |
| Migração de dados anteriores | Pendente |
| Publicação no GitHub | Pendente |
| Hospedagem independente | Pendente |
| Habilitação pública de contas | Pendente de requisitos aplicáveis |

## 16. Consolidação do MVP e próximas etapas

### 16.1. Encerramento da expansão funcional

Para a entrega acadêmica da versão 2.0, foi estabelecido o encerramento da expansão de funcionalidades do MVP.

A prioridade passa a ser:

- Preservar as funcionalidades existentes.
- Consolidar a documentação.
- Revisar a segurança da publicação.
- Disponibilizar o código-fonte.
- Preparar a demonstração acadêmica.
- Registrar as limitações e pendências.

O encerramento da expansão funcional não representa a conclusão integral do escopo originalmente previsto.

As funcionalidades pendentes permanecem documentadas como possibilidades de evolução futura.

### 16.2. Etapas técnicas restantes

1. Consolidar os arquivos README.
2. Atualizar a documentação técnica.
3. Atualizar o registro de pendências.
4. Padronizar a identificação da versão 2.0.
5. Renomear o diretório principal do projeto.
6. Recriar o ambiente virtual, quando necessário.
7. Validar novamente a execução local.
8. Revisar os arquivos destinados à publicação.
9. Inicializar ou vincular o controle de versão.
10. Publicar o código no GitHub.
11. Preparar a hospedagem independente.
12. Validar o ambiente hospedado.

### 16.3. Etapas acadêmicas restantes

| Atividade | Finalidade |
|---|---|
| Exercício 4 | Coleta de feedback de usuários reais |
| Exercício 5 | Elaboração do documento de refinamento |
| Exercício 6 | Entrega do MVP aprimorado e sua descrição |
| Exercício 7 | Preparação dos slides e apresentação acadêmica |

A coleta de feedback deverá ser realizada com usuários reais.

Resultados de avaliações, entrevistas e testes com usuários não devem ser inventados ou apresentados como concluídos antes de sua realização.

## 17. Documentação complementar

A documentação técnica e os registros das etapas anteriores encontram-se no diretório `docs/`.

Os registros históricos devem ser utilizados como referência, considerando as diferenças entre as arquiteturas anteriores e a implementação atual.

- Histórico do projeto (arquivado separadamente)
- [Documentação do backend](backend/README.md)
- [Documentação do frontend](dist/README.md)
- [Guia de desenvolvimento local](docs/DESENVOLVIMENTO_LOCAL.md)
- [Autenticação](docs/AUTENTICACAO.md)
- [Pendências do projeto](DOCUMENTACAO_PENDENTE.md)
- [Evolução do projeto — Rota do Sol 2.0](docs/EVOLUCAO_DO_PROJETO.md)
- [Módulo de Moderação](docs/MODULO_MODERACAO.md)
- Documentação histórica (arquivado separadamente)
- [Histórico original de implementação](HISTORICO_IMPLEMENTACAO_ORIGINAL.md)



A documentação complementar deverá ser revisada para manter consistência com a versão operacional 2.0.

## 18. Controle de versão e publicação

### 18.1. Identificação do repositório

Nome planejado:

```text
rota-do-sol-v2
```

O Git será utilizado para o controle de versões do projeto, com armazenamento remoto no GitHub.

A publicação deverá preservar:

- Código-fonte.
- Arquivos do frontend.
- Código do backend.
- Migrações.
- Testes automatizados.
- Documentação.
- Arquivos de configuração ilustrativos.
- Registros históricos relevantes.

Não deverão ser publicados:

- Credenciais reais.
- Arquivos `.env` privados.
- Dados pessoais de usuários.
- Senhas.
- Tokens de sessão.
- Chaves privadas.
- Backups confidenciais.
- Ambientes virtuais.
- Dependências instaladas.

### 18.2. Hospedagem independente

A hospedagem independente constitui uma etapa posterior à validação local e à revisão do repositório.

A arquitetura operacional atualmente validada utiliza PostgreSQL local.

A configuração de um banco remoto exigirá revisão das restrições de conexão, das variáveis de ambiente e dos mecanismos de segurança.

A existência de arquivos de configuração de hospedagem não representa uma implantação concluída.

### 18.3. Preservação do histórico

A versão 2.0 deverá preservar os registros relevantes da evolução do projeto.

Implementações anteriores, contratos históricos e componentes de compatibilidade devem ser identificados de maneira distinta da arquitetura operacional atual.

## 19. Informações acadêmicas

**Projeto:** Rota do Sol 2.0 — Plataforma Digital de Turismo.

**Instituição:** Universidade de Vassouras.

**Disciplina:** Projeto de Extensão Integrador V (PEI V).

**Área de aplicação:** Turismo, tecnologia e desenvolvimento local.

**Município atendido:** Saquarema — RJ.

**Ano:** 2026.

**Arquitetura:** HTML, CSS, JavaScript, Python, FastAPI e PostgreSQL.

**Versão:** 2.0.

**Situação:** MVP funcional validado em ambiente local, em preparação para entrega acadêmica e publicação.

---

**Rota do Sol 2.0 — Tecnologia aplicada à valorização do turismo e ao desenvolvimento local.**
