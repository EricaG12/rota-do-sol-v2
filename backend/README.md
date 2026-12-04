
# Rota do Sol 2.0 — Backend

## 1. Apresentação

O backend do Rota do Sol 2.0 é responsável pelo processamento das operações da plataforma digital de turismo do município de Saquarema, no estado do Rio de Janeiro.

Desenvolvido em Python, utilizando FastAPI e PostgreSQL, constitui a camada de aplicação da arquitetura Full Stack do projeto.

Suas principais responsabilidades são:

- Processamento de requisições HTTP.
- Validação de dados.
- Aplicação das regras de negócio.
- Comunicação com o banco de dados.
- Persistência de informações.
- Cadastro de usuários.
- Autenticação e autorização.
- Gerenciamento de sessões.
- Gerenciamento de dados pessoais.
- Processamento de solicitações comerciais.
- Controle de permissões.
- Proteção de informações confidenciais.

## 2. Evolução para o Rota do Sol 2.0

Em 04/12/2026, foi estabelecida oficialmente a identificação da segunda geração do projeto: Rota do Sol 2.0.

A atualização representa uma evolução estrutural, tecnológica e funcional da plataforma original.

A arquitetura operacional da versão 2.0 consolida a utilização de Python, FastAPI e PostgreSQL, estabelecendo comunicação efetiva entre o frontend, o backend e o banco de dados.

As principais evoluções incluem:

- Reestruturação da camada de aplicação.
- Organização dos módulos Python.
- Integração com PostgreSQL.
- Implementação de migrações versionadas.
- Separação entre ambientes de desenvolvimento e testes.
- Implementação de autenticação operacional.
- Implementação de gerenciamento de sessões.
- Implementação de gerenciamento de perfil.
- Implementação de solicitações de acesso comercial.
- Ampliação dos mecanismos de segurança.
- Validação automatizada das funcionalidades.
- Validação funcional de ponta a ponta.

O histórico detalhado das alterações encontra-se no arquivo [CHANGELOG.md](../CHANGELOG.md).

## 3. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.12 | Linguagem de programação |
| FastAPI | Framework de desenvolvimento da API |
| Uvicorn | Servidor ASGI |
| PostgreSQL 17 | Sistema gerenciador de banco de dados |
| SQLAlchemy | Mapeamento e operações de persistência |
| Alembic | Versionamento do esquema do banco |
| Psycopg | Comunicação com PostgreSQL |
| Pydantic | Validação e estruturação de dados |
| Argon2 | Proteção de senhas |
| Python-dotenv | Carregamento de variáveis de ambiente |
| Pytest | Testes automatizados |
| HTTPX | Testes e comunicação HTTP |

### 3.1. Ambiente validado

| Componente | Versão |
|---|---|
| Python | 3.12.10 |
| PostgreSQL | 17.9 |
| Sistema operacional | Windows |
| Terminal | PowerShell |

As dependências da aplicação encontram-se especificadas no arquivo `requirements.txt`.

## 4. Arquitetura do backend

A aplicação utiliza uma arquitetura organizada em módulos, separando as responsabilidades de configuração, roteamento, validação, regras de negócio e persistência.

```text
Frontend
    |
    | Requisicao HTTP / JSON
    |
FastAPI
    |
    +-- Rotas e endpoints
    |
    +-- Autenticacao e autorizacao
    |
    +-- Validacao de dados
    |
    +-- Regras de negocio
    |
    +-- Camada de persistencia
    |
SQLAlchemy / Psycopg
    |
PostgreSQL
```

### 4.1. Fluxo de processamento

1. O frontend envia uma requisição HTTP.
2. O FastAPI recebe a requisição.
3. A aplicação identifica o endpoint correspondente.
4. Os mecanismos de segurança verificam as condições de acesso, quando aplicáveis.
5. Os dados recebidos são validados.
6. As regras de negócio são executadas.
7. A aplicação consulta ou modifica o banco de dados, quando necessário.
8. O backend retorna uma resposta HTTP.
9. O frontend apresenta o resultado ao usuário.

A ordem específica das verificações depende do endpoint e da operação solicitada.

## 5. Organização do backend

```text
backend/
├── app/
│   ├── __init__.py
│   ├── accounts.py
│   ├── auth.py
│   ├── auth_routes.py
│   ├── auth_security.py
│   ├── auth_service.py
│   ├── auth_validation.py
│   ├── config.py
│   ├── database.py
│   ├── local_auth.py
│   ├── main.py
│   ├── models.py
│   ├── operational_models.py
│   ├── profile_routes.py
│   ├── profile_service.py
│   ├── repository.py
│   └── schemas.py
├── legacy/
├── migrations/
│   ├── env.py
│   └── versions/
├── scripts/
│   ├── bootstrap.py
│   └── seed.py
├── tests/
├── .env.example
├── requirements.txt
├── seed.json
└── README.md
```

A estrutura apresentada destaca os principais arquivos e diretórios do backend, sem incluir todos os componentes auxiliares.

### 5.1. Responsabilidades dos diretórios

| Diretório | Responsabilidade |
|---|---|
| app/ | Aplicação principal e módulos operacionais |
| migrations/ | Migrações do banco de dados |
| migrations/versions/ | Revisões versionadas do esquema |
| scripts/ | Scripts auxiliares e operacionais |
| tests/ | Testes automatizados |
| legacy/ | Implementações anteriores preservadas |

### 5.2. Responsabilidades dos módulos operacionais

| Módulo | Responsabilidade |
|---|---|
| main.py | Inicialização do FastAPI, integração das rotas e tratamento de requisições |
| config.py | Configurações e validação das variáveis de ambiente |
| database.py | Conexão e gerenciamento de sessões do banco |
| models.py | Modelos de dados da aplicação |
| operational_models.py | Modelos do esquema operacional |
| schemas.py | Validação e estruturação dos dados do catálogo |
| repository.py | Operações de persistência do catálogo |
| auth_routes.py | Endpoints de autenticação e sessão |
| auth_service.py | Regras de negócio relacionadas à autenticação |
| auth_security.py | Mecanismos de segurança e permissões |
| auth_validation.py | Validação dos dados de cadastro e perfil |
| profile_routes.py | Endpoints de perfil e solicitação comercial |
| profile_service.py | Regras de negócio de perfil e solicitação comercial |

### 5.3. Componentes anteriores

Os módulos `accounts.py`, `auth.py`, `local_auth.py` e os componentes do diretório `legacy/` permanecem preservados como parte do histórico técnico e da compatibilidade do projeto.

A presença desses componentes não significa que seus contratos anteriores estejam disponíveis na API operacional.

A implementação atual utiliza os módulos operacionais de autenticação, segurança e perfil integrados ao FastAPI.

## 6. Banco de dados

O PostgreSQL é o sistema gerenciador de banco de dados relacional utilizado pelo Rota do Sol 2.0.

### 6.1. Ambiente de desenvolvimento

| Configuração | Valor |
|---|---|
| Banco | rota_do_sol |
| Usuário | rota_app |
| Servidor | 127.0.0.1 |
| Porta | 5432 |
| SGBD | PostgreSQL 17.9 |

### 6.2. Ambiente de testes

| Configuração | Valor |
|---|---|
| Banco | rota_do_sol_test |
| Usuário | rota_test |
| Servidor | 127.0.0.1 |
| Porta | 5432 |
| SGBD | PostgreSQL 17.9 |

### 6.3. Isolamento dos ambientes

Os bancos possuem usuários e credenciais distintos.

As permissões de conexão foram configuradas e verificadas para impedir que o usuário de testes acesse o banco principal e que o usuário da aplicação acesse o banco de testes.

| Usuário | rota_do_sol | rota_do_sol_test |
|---|---|---|
| rota_app | Permitido | Negado |
| rota_test | Negado | Permitido |

A separação reduz o risco de alterações ou exclusões acidentais de dados durante a execução dos testes automatizados.

### 6.4. Comunicação com PostgreSQL

A comunicação utiliza SQLAlchemy e Psycopg.

O módulo `database.py` é responsável pela configuração do mecanismo de conexão e pelo gerenciamento das sessões de persistência.

O módulo `config.py` realiza a validação das configurações utilizadas pela aplicação.

A configuração atualmente validada restringe as conexões PostgreSQL ao ambiente local.

A utilização de um banco remoto dependerá de adequações específicas para produção.

### 6.5. Estrutura do banco

O banco principal possui 15 tabelas.

| Tabela | Finalidade |
|---|---|
| alembic_version | Controle da revisão do esquema |
| contents | Catálogo de conteúdos turísticos |
| local_accounts | Estrutura anterior de contas locais |
| local_sessions | Estrutura anterior de sessões |
| login_throttles | Estrutura anterior de controle de tentativas |
| profiles | Estrutura anterior de perfis |
| revoked_sessions | Estrutura anterior de revogação de sessões |
| rota_administrative_audit | Estrutura de auditoria administrativa |
| rota_auth_limits | Limitação de tentativas de autenticação |
| rota_establishment_events | Histórico de eventos de estabelecimentos |
| rota_establishment_images | Metadados de imagens comerciais |
| rota_establishments | Estrutura de estabelecimentos comerciais |
| rota_registered_users | Usuários registrados e solicitações comerciais |
| rota_registration_limits | Limitação de tentativas de cadastro |
| rota_sessions | Sessões operacionais |

As estruturas anteriores foram preservadas juntamente com o esquema operacional.

A existência de tabelas relacionadas à administração, moderação e estabelecimentos não representa a conclusão das respectivas funcionalidades.

## 7. Migrações

O versionamento da estrutura do banco é realizado pelo Alembic.

### 7.1. Histórico das migrações

| Revisão | Descrição |
|---|---|
| 0001 | Estrutura inicial de conteúdos e perfis |
| 0002 | Proteção de dados privados |
| 0003 | Contas e sessões locais |
| 0004 | Estrutura operacional do Rota do Sol |

### 7.2. Revisão validada

```text
0004 (head)
```

As quatro migrações foram executadas com sucesso no PostgreSQL em 04/12/2026.

### 7.3. Aplicação das migrações

Executar na raiz do código-fonte:

```powershell
python -m alembic upgrade head
```

Verificar a revisão atual:

```powershell
python -m alembic current
```

Consultar o histórico:

```powershell
python -m alembic history --verbose
```

As migrações devem ser executadas utilizando as configurações do ambiente correspondente.

Operações de reversão ou alterações destrutivas devem ser previamente avaliadas.

## 8. Configuração do ambiente

As variáveis de ambiente utilizadas pela aplicação devem ser configuradas no arquivo `.env` localizado na raiz do código-fonte.

Os arquivos `.env.example` apresentam modelos de configuração sem credenciais reais.

### 8.1. Principais variáveis

| Variável | Finalidade |
|---|---|
| AUTH_PROVIDER | Configuração do provedor de autenticação |
| DATABASE_URL | Conexão com o banco principal |
| TEST_DATABASE_URL | Conexão com o banco de testes |
| APP_URL | Endereço configurado para a aplicação |
| AUTH_ENABLED | Controle de habilitação da autenticação |
| REGISTRATION_ENABLED | Controle de habilitação do cadastro |
| PRIVACY_READY | Controle das condições de privacidade |
| PRIVACY_CONTROLLER | Identificação do controlador |
| PRIVACY_CONTACT | Canal de contato relacionado à privacidade |
| SITES_DEV_PREVIEW | Controle do modo de demonstração local |

Variáveis relacionadas a componentes anteriores podem permanecer presentes nos modelos de configuração.

Sua presença não representa uma integração operacional ativa.

### 8.2. Configuração ilustrativa

```env
AUTH_PROVIDER=local

DATABASE_URL=postgresql+psycopg://rota_app:SENHA_APP@127.0.0.1:5432/rota_do_sol

TEST_DATABASE_URL=postgresql+psycopg://rota_test:SENHA_TEST@127.0.0.1:5432/rota_do_sol_test

APP_URL=http://127.0.0.1:8000

AUTH_ENABLED=0
REGISTRATION_ENABLED=0
PRIVACY_READY=0

PRIVACY_CONTROLLER=
PRIVACY_CONTACT=tur.rotadosol@gmail.com

SITES_DEV_PREVIEW=0
```

Os valores `SENHA_APP` e `SENHA_TEST` são exclusivamente ilustrativos.

As credenciais reais devem ser armazenadas no arquivo `.env`, que não deve ser publicado no repositório.

### 8.3. Demonstração local

Para demonstrações exclusivamente locais, utilizando dados fictícios:

```env
AUTH_ENABLED=development
REGISTRATION_ENABLED=development
SITES_DEV_PREVIEW=1
```

O modo de desenvolvimento possui restrições relacionadas ao endereço e à origem da conexão.

Não deve ser utilizado como mecanismo de habilitação pública da autenticação.

Após a demonstração, recomenda-se restaurar:

```env
AUTH_ENABLED=0
REGISTRATION_ENABLED=0
SITES_DEV_PREVIEW=0
```

## 9. Instalação das dependências

Os comandos devem ser executados na raiz do código-fonte.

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

### 9.3. Instalar as dependências

```powershell
python -m pip install --upgrade pip
python -m pip install -r backend/requirements.txt
```

O ambiente virtual deve ser recriado quando necessário, especialmente após alterações no caminho do projeto.

## 10. Inicialização dos dados

Após a configuração do PostgreSQL e a aplicação das migrações, executar:

```powershell
python -m backend.scripts.bootstrap
```

O procedimento inicializa o catálogo turístico quando a tabela de conteúdos estiver vazia.

### 10.1. Catálogo inicial

| ID | Conteúdo | Categoria |
|---|---|---|
| 1 | Praias de Saquarema | Praias |
| 2 | Turismo Religioso | Atrativos |
| 3 | Gastronomia em Saquarema | Gastronomia |
| 4 | Área do Surfista | Surfe |
| 5 | Onde ficar em Saquarema | Hospedagem |
| 6 | Eventos em Saquarema | Eventos |

Os seis registros foram carregados e consultados com sucesso por meio da API.

Os arquivos complementares do frontend continuam responsáveis por parte das informações turísticas detalhadas.

### 10.2. Arquivos relacionados

| Arquivo | Finalidade |
|---|---|
| scripts/bootstrap.py | Verificação e inicialização do catálogo |
| scripts/seed.py | Validação e inserção dos registros iniciais |
| seed.json | Dados iniciais do catálogo |

A inicialização não deve ser utilizada para sobrescrever indiscriminadamente dados existentes.

## 11. Inicialização do servidor

Na raiz do código-fonte, executar:

```powershell
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

### 11.1. Endereços locais

| Recurso | Endereço |
|---|---|
| Portal | http://127.0.0.1:8000 |
| Conta do usuário | http://127.0.0.1:8000/account |
| Verificação da aplicação | http://127.0.0.1:8000/api/health |
| Verificação de disponibilidade | http://127.0.0.1:8000/api/ready |
| Catálogo | http://127.0.0.1:8000/api/contents |
| Swagger | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI | http://127.0.0.1:8000/openapi.json |

O portal, a página de conta e os principais endpoints operacionais foram utilizados durante a validação local.

O parâmetro `--reload` destina-se exclusivamente ao desenvolvimento.

## 12. API REST

A comunicação entre frontend e backend utiliza requisições HTTP e respostas estruturadas em JSON.

### 12.1. Infraestrutura e catálogo

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/health | Verificação da aplicação |
| GET | /api/ready | Verificação de disponibilidade |
| GET | /api/contents | Consulta do catálogo turístico |
| GET | /api/contents/{id} | Consulta de conteúdo específico |

### 12.2. Autenticação

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/auth/register | Consulta da configuração de cadastro |
| POST | /api/auth/register | Cadastro de usuário |
| POST | /api/auth/login | Autenticação |
| POST | /api/auth/logout | Encerramento da sessão |
| GET | /api/auth/session | Consulta da sessão ativa |

### 12.3. Identidade e permissões

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/me | Identificação do usuário |
| GET | /api/me/permissions | Consulta das permissões |

### 12.4. Perfil

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/me/profile | Consulta do próprio perfil |
| PATCH | /api/me/profile | Atualização dos dados pessoais |

### 12.5. Solicitação comercial

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/me/commercial-request | Consulta da solicitação |
| POST | /api/me/commercial-request | Criação da solicitação |
| GET | /api/merchant/access | Verificação do acesso comercial |

### 12.6. Códigos HTTP

| Código | Significado |
|---|---|
| 200 | Operação realizada com sucesso |
| 201 | Recurso criado |
| 400 | Requisição inválida, quando aplicável |
| 401 | Autenticação necessária ou inválida |
| 403 | Operação não autorizada |
| 404 | Recurso não encontrado |
| 405 | Método HTTP não permitido |
| 409 | Conflito de dados ou estado |
| 410 | Recurso desativado ou indisponível |
| 413 | Corpo da requisição acima do limite |
| 415 | Tipo de conteúdo não suportado |
| 422 | Falha de validação |
| 429 | Limite de requisições atingido |
| 503 | Serviço temporariamente indisponível |

A utilização de cada código depende do contrato específico do endpoint.

### 12.7. Restrições operacionais

Rotas anteriores incompatíveis com a arquitetura atual permanecem desativadas.

As operações administrativas e comerciais ainda não integradas não devem ser habilitadas sem a implementação e validação dos mecanismos correspondentes.

## 13. Cadastro de usuários

O cadastro permite a criação de contas pessoais no PostgreSQL.

### 13.1. Campos recebidos

| Campo | Finalidade |
|---|---|
| full_name | Nome completo |
| username | Nome de usuário |
| email | Endereço de e-mail |
| password | Senha |
| confirm_password | Confirmação da senha |
| accept_terms | Aceitação dos termos |
| terms_version | Versão dos termos apresentada ao usuário |

### 13.2. Regras de validação

- Nome completo entre 2 e 120 unidades UTF-16.
- Nome de usuário entre 3 e 32 caracteres.
- Nome de usuário composto por letras minúsculas, números e sublinhado, após normalização.
- Endereço de e-mail válido, limitado a 254 caracteres.
- Senha entre 15 e 128 unidades UTF-16.
- Confirmação correspondente à senha informada.
- Aceitação obrigatória dos termos aplicáveis.
- Validação da versão dos termos.
- Verificação de duplicidade de nome de usuário.
- Verificação de duplicidade de e-mail.
- Rejeição de dados incompatíveis com o contrato.

A versão dos termos é disponibilizada pela API de configuração do cadastro.

### 13.3. Persistência

As contas operacionais são armazenadas na tabela:

```text
rota_registered_users
```

Cada nova conta recebe:

- Identificador único.
- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Hash da senha.
- Papel inicial.
- Datas de criação e atualização.
- Registro de aceitação dos termos.

O papel inicial atribuído pelo cadastro é `tourist`.

O cadastro não concede permissões administrativas ou comerciais.

### 13.4. Resultado validado

O cadastro foi realizado pelo navegador, processado pelo FastAPI e persistido no PostgreSQL.

A operação retornou:

```text
HTTP 201 Created
```

A validação utilizou uma conta fictícia.

## 14. Autenticação e gerenciamento de sessões

### 14.1. Login

O endpoint de autenticação recebe:

```json
{
  "identifier": "usuario_exemplo",
  "password": "SENHA_FICTICIA_DE_EXEMPLO"
}
```

O identificador pode corresponder ao nome de usuário ou ao endereço de e-mail.

O backend realiza:

- Validação das credenciais.
- Verificação dos limites de tentativas.
- Verificação da senha protegida.
- Verificação do papel da conta.
- Criação da sessão.
- Retorno da resposta de autenticação.

### 14.2. Proteção de senhas

As senhas operacionais são protegidas utilizando Argon2id.

Parâmetros utilizados na implementação:

| Parâmetro | Valor |
|---|---|
| Algoritmo | Argon2id |
| Custo de tempo | 2 |
| Custo de memória | 19456 KiB |
| Paralelismo | 1 |
| Tamanho do hash | 32 bytes |
| Tamanho do salt | 16 bytes |

As senhas não devem ser armazenadas em texto simples.

Os hashes não devem ser incluídos nas respostas públicas da API.

### 14.3. Sessões

As sessões operacionais são armazenadas na tabela:

```text
rota_sessions
```

A estrutura contempla:

- Identificador protegido da sessão.
- Identificação do usuário.
- Data de criação.
- Data de expiração.
- Registro de revogação.

Os identificadores de sessão são protegidos mediante SHA-256 antes do armazenamento no banco.

### 14.4. Cookie de sessão

| Atributo | Configuração |
|---|---|
| Nome | __Host-rota_session |
| HttpOnly | Ativado |
| Secure | Ativado |
| SameSite | Lax |
| Path | / |
| Duração máxima | 604800 segundos |

A duração máxima corresponde a sete dias.

O modo local possui tratamento específico para demonstração em endereço de loopback.

A utilização pública exige configuração adequada de HTTPS.

### 14.5. Proteção contra CSRF

Operações autenticadas de escrita exigem os mecanismos de proteção definidos pelo backend.

A proteção contempla:

- Token CSRF vinculado à sessão.
- Cabeçalho X-CSRF-Token.
- Verificação da origem da requisição.
- Restrições a requisições incompatíveis com as condições de segurança.

### 14.6. Logout

O encerramento da sessão realiza a revogação da sessão correspondente e a remoção do cookie de autenticação.

O login, a persistência da sessão e o logout foram validados no navegador.

## 15. Limitação de tentativas

O backend possui mecanismos de limitação de tentativas de cadastro e autenticação.

### 15.1. Cadastro

| Limite | Quantidade por 15 minutos |
|---|---:|
| Global | 100 |
| Por endereço IP | 5 |

### 15.2. Autenticação

| Limite | Quantidade por 15 minutos |
|---|---:|
| Global | 300 |
| Por endereço IP | 20 |
| Por identificador | 10 |

Os mecanismos utilizam estruturas persistentes do banco de dados.

Tabelas relacionadas:

- rota_auth_limits
- rota_registration_limits

A limitação reduz a exposição a tentativas automatizadas de autenticação e criação abusiva de contas.

Não substitui mecanismos adicionais de proteção necessários em produção.

## 16. Autorização e controle de permissões

### 16.1. Papéis operacionais

| Papel | Identificador |
|---|---|
| Turista | tourist |
| Moderador | moderator |
| Administrador | admin |

O acesso comercial é tratado separadamente do papel principal da conta.

### 16.2. Permissões previstas

| Permissão | Condição |
|---|---|
| profile_read | Conta autenticada com papel válido |
| profile_update | Conta autenticada com papel válido |
| commercial_request | Conta autenticada com papel válido |
| commercial_access | Solicitação comercial aprovada |
| commercial_requests_review | Moderador ou administrador |
| establishments_review | Moderador ou administrador |
| roles_manage | Administrador |
| administrative_audit_read | Administrador |

A existência de uma permissão no modelo de autorização não representa a implementação integral da operação correspondente.

As funcionalidades administrativas e de moderação permanecem pendentes de integração operacional.

### 16.3. Princípios de autorização

- As permissões são verificadas no backend.
- O frontend não constitui a autoridade final de acesso.
- A autenticação não concede automaticamente privilégios administrativos.
- O cadastro público não permite escolher papéis privilegiados.
- A solicitação comercial não concede acesso imediato.
- As operações privadas devem respeitar a identidade da sessão.


### 16.4. Módulo de Moderação

O Módulo de Moderação integra a arquitetura planejada do Rota do Sol 2.0 e tem como finalidade garantir a qualidade, a integridade e a confiabilidade das informações comerciais disponibilizadas pela plataforma.

#### Responsabilidades do moderador

- Consultar solicitações de acesso comercial.
- Analisar solicitações encaminhadas pelos usuários.
- Aprovar ou rejeitar solicitações comerciais.
- Analisar estabelecimentos submetidos à moderação.
- Verificar informações e imagens comerciais.
- Registrar justificativas das decisões.
- Contribuir para a qualidade das informações publicadas.
- Impedir a publicação de conteúdos comerciais inadequados.

#### Estruturas existentes

A arquitetura atual contempla:

- Papel técnico `moderator`.
- Permissão `commercial_requests_review`.
- Permissão `establishments_review`.
- Estruturas de persistência de solicitações comerciais.
- Estruturas de persistência de estabelecimentos.
- Estruturas destinadas ao registro de decisões.
- Estruturas destinadas à auditoria administrativa.
- Estados de aprovação e rejeição.
- Prévia visual do painel de moderação desenvolvida anteriormente.

#### Estado de desenvolvimento

| Componente | Situação |
|---|---|
| Definição do papel Moderador | Implementado |
| Definição das permissões | Implementado |
| Estrutura do banco de dados | Implementada |
| Recebimento de solicitações comerciais | Implementado e validado |
| Planejamento da interface | Realizado |
| Prévia visual do painel | Desenvolvida anteriormente |
| Endpoints de moderação | Pendentes de integração |
| Aprovação de solicitações | Pendente |
| Rejeição de solicitações | Pendente |
| Moderação de estabelecimentos | Pendente |
| Registro operacional das decisões | Pendente |
| Integração completa com FastAPI | Pendente |
| Testes de ponta a ponta do moderador | Pendentes |

#### Considerações finais

O Módulo de Moderação encontra-se parcialmente desenvolvido, com fundamentos arquiteturais, estruturas de persistência e mecanismos de autorização definidos.

Sua conclusão depende da integração dos endpoints, da interface administrativa e da validação das operações de moderação na arquitetura Python/FastAPI/PostgreSQL.

A existência dessas estruturas demonstra a preparação do sistema para a evolução funcional, mas não representa a homologação completa do módulo.


## 17. Gerenciamento de perfil

O gerenciamento de perfil permite ao usuário autenticado consultar e atualizar seus próprios dados pessoais.

### 17.1. Consulta

```text
GET /api/me/profile
```

A resposta contempla os campos permitidos pelo contrato:

- id
- full_name
- username
- email
- role
- created_at
- updated_at

### 17.2. Atualização

```text
PATCH /api/me/profile
```

Exemplo ilustrativo:

```json
{
  "full_name": "Turista de Exemplo"
}
```

Campos autorizados para atualização:

- full_name
- username
- email

Não é permitido utilizar o endpoint para alterar:

- Identificador da conta.
- Papel do usuário.
- Hash da senha.
- Status comercial.
- Permissões administrativas.
- Campos internos do sistema.

### 17.3. Validação

O backend verifica:

- Existência de sessão válida.
- Proteção contra CSRF.
- Campos autorizados.
- Formato dos dados.
- Duplicidade de nome de usuário.
- Duplicidade de e-mail.
- Identidade da conta autenticada.

### 17.4. Resultado validado

A alteração do nome completo foi realizada pelo navegador e confirmada diretamente no PostgreSQL.

A atualização permaneceu disponível após o recarregamento da página.

Os demais campos possuem cobertura de testes automatizados.

## 18. Solicitação de acesso comercial

O usuário autenticado pode solicitar autorização comercial sem criar uma segunda conta.

### 18.1. Criação da solicitação

```text
POST /api/me/commercial-request
```

Corpo esperado:

```json
{}
```

A identidade do solicitante é obtida a partir da sessão autenticada.

O usuário não pode informar diretamente o papel, o status ou a identidade de outra conta.

### 18.2. Consulta da solicitação

```text
GET /api/me/commercial-request
```

A resposta informa a solicitação existente ou a ausência de solicitação.

### 18.3. Estados previstos

| Estado | Identificador |
|---|---|
| Pendente | pending |
| Aprovado | approved |
| Rejeitado | rejected |

### 18.4. Regras de negócio

- A solicitação exige autenticação.
- A identidade é determinada pelo backend.
- A solicitação inicial recebe o estado pendente.
- Solicitações duplicadas são rejeitadas.
- O usuário não pode aprovar a própria solicitação.
- O acesso comercial depende do estado aprovado.
- A criação da solicitação utiliza mecanismos de controle de concorrência.

### 18.5. Persistência

As informações da solicitação comercial são armazenadas na tabela `rota_registered_users`.

Entre os campos relacionados estão:

- merchant_request_id
- merchant_request_status
- merchant_request_created_at
- merchant_request_updated_at
- merchant_request_version
- merchant_request_reviewed_by
- merchant_request_reviewed_at
- merchant_request_review_note

Os campos de revisão administrativa fazem parte da estrutura prevista para evolução do sistema.

### 18.6. Resultado validado

A solicitação comercial foi enviada pelo navegador, processada pelo FastAPI e registrada no PostgreSQL.

A persistência do estado pendente foi confirmada mediante consulta SQL e recarregamento da página.

A aprovação e a rejeição por meio de um painel operacional permanecem pendentes.

## 19. Testes automatizados

Os testes automatizados são executados utilizando Pytest.

### 19.1. Execução completa

Na raiz do código-fonte:

```powershell
python -m pytest -q -rs --tb=short
```

### 19.2. Execução específica de perfil

```powershell
python -m pytest backend/tests/test_profile_operational.py -q --tb=short
```

### 19.3. Execução específica de autenticação

```powershell
python -m pytest backend/tests/test_auth_operational.py -q --tb=short
```

### 19.4. Isolamento dos testes

Os testes de integração utilizam o banco:

```text
rota_do_sol_test
```

As suítes operacionais utilizam esquemas temporários para preparação e isolamento dos dados de teste.

Os procedimentos de limpeza são realizados conforme as fixtures correspondentes.

Nenhuma operação destrutiva de teste deve ser executada no banco principal.

### 19.5. Resultado consolidado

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

### 19.6. Testes específicos de perfil

A suíte específica apresentou:

```text
46 passed, 2 warnings in 6.08s
```

Os 46 testes integram o resultado consolidado de 214 testes aprovados.

A cobertura inclui:

- Consulta de perfil.
- Atualização de dados pessoais.
- Normalização de dados.
- Validação de campos.
- Conflitos de identificação.
- Controle de acesso.
- Isolamento entre usuários.
- Proteção contra alterações indevidas.
- Proteção contra CSRF.
- Solicitação comercial.
- Prevenção de duplicidade.
- Controle de concorrência.
- Verificação de permissões.
- Verificação dos métodos HTTP.

### 19.7. Testes ignorados

Os 44 testes ignorados correspondem a:

- 42 testes relacionados a contratos históricos.
- 2 testes de comparação com a implementação anterior, dependentes de componentes adicionais do ambiente de qualidade.

Os testes ignorados não são contabilizados como aprovados.

### 19.8. Avisos técnicos

Os avisos identificados estão relacionados a:

- Depreciação da integração entre HTTPX e Starlette TestClient.
- Configuração de separação de caminhos do Alembic.

Esses avisos não impediram a aprovação dos testes executados.

Sua revisão permanece registrada como manutenção técnica futura.

### 19.9. Limitações da validação

Os resultados apresentados não constituem garantia de ausência de defeitos.

Também não representam:

- Cobertura integral do código.
- Auditoria independente de segurança.
- Homologação completa em produção.
- Validação de funcionalidades ainda não integradas.
- Aprovação de todos os requisitos acadêmicos.

## 20. Validação funcional de ponta a ponta

A integração entre frontend, backend e PostgreSQL foi validada no ambiente local.

| Operação | Resultado |
|---|---|
| Inicialização do FastAPI | Validada |
| Conexão com PostgreSQL | Validada |
| Execução das migrações | Validada |
| Inicialização do catálogo | Validada |
| Consulta dos conteúdos | Validada |
| Cadastro de usuário | Validada |
| Login | Validada |
| Persistência da sessão | Validada |
| Logout | Validada |
| Consulta de perfil | Validada |
| Alteração do nome completo | Validada |
| Persistência da alteração | Validada |
| Solicitação comercial | Validada |
| Persistência do estado pendente | Validada |

Os testes manuais utilizaram dados fictícios.

A persistência das alterações de perfil e da solicitação comercial foi confirmada diretamente no PostgreSQL.

## 21. Segurança

### 21.1. Mecanismos implementados

- Proteção de senhas com Argon2id.
- Proteção dos identificadores de sessão.
- Cookies com atributos de segurança.
- Proteção contra CSRF.
- Verificação da origem das requisições.
- Limitação de tentativas de cadastro.
- Limitação de tentativas de autenticação.
- Controle de permissões.
- Validação de dados.
- Restrições de integridade.
- Isolamento entre usuários.
- Separação entre bancos de desenvolvimento e testes.
- Restrição de funcionalidades não integradas.
- Proteção contra exposição indevida de informações.
- Controle de concorrência em operações comerciais.

### 21.2. Cabeçalhos de segurança

As respostas protegidas utilizam mecanismos como:

- Cache-Control.
- X-Content-Type-Options.
- Referrer-Policy.
- Vary, quando aplicável.

A aplicação utiliza configurações de não armazenamento em cache para respostas relacionadas a autenticação, perfil e outros recursos protegidos.

### 21.3. Proteção de credenciais

Não devem ser incluídos no repositório:

- Senhas reais.
- Arquivos .env privados.
- Tokens de sessão.
- Chaves privadas.
- Credenciais de produção.
- Backups confidenciais.
- Dados pessoais de usuários.

Os arquivos `.env.example` devem conter apenas configurações ilustrativas.

### 21.4. Requisitos de produção

Antes da disponibilização pública, devem ser avaliados:

- HTTPS.
- Configuração do domínio.
- Credenciais exclusivas de produção.
- Compatibilidade com PostgreSQL remoto.
- Configuração de origens permitidas.
- Segurança dos serviços hospedados.
- Monitoramento de falhas.
- Política de backups.
- Procedimentos de recuperação.
- Atualização das dependências.
- Revisão de segurança.
- Atendimento aos requisitos de privacidade.

O ambiente local não deve ser considerado uma configuração pronta para produção.

## 22. Privacidade e proteção de dados

O tratamento de dados pessoais deverá observar a Lei Geral de Proteção de Dados Pessoais, Lei nº 13.709/2018.

### 22.1. Requisitos aplicáveis

- Finalidade do tratamento.
- Adequação.
- Necessidade.
- Minimização da coleta.
- Transparência.
- Segurança.
- Direitos dos titulares.
- Identificação do controlador.
- Definição das bases legais.
- Política de retenção.
- Procedimentos de exclusão.
- Canal de atendimento.

### 22.2. Dados relacionados às contas

A implementação operacional contempla informações como:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Hash da senha.
- Informações de sessão.
- Registro de aceitação dos termos.
- Informações de solicitação comercial.

O acesso a essas informações deve respeitar as permissões e finalidades aplicáveis.

### 22.3. Habilitação pública

O cadastro e a autenticação permanecem desabilitados na configuração padrão.

A utilização para demonstração local deve ocorrer exclusivamente com dados fictícios.

A habilitação pública depende da resolução das pendências de privacidade e da revisão dos requisitos técnicos e operacionais.

### 22.4. Contato institucional

tur.rotadosol@gmail.com

## 23. Estado atual do backend

Última atualização: 04/12/2026.

### 23.1. Componentes concluídos e validados localmente

| Componente | Situação |
|---|---|
| Ambiente Python | Validado |
| PostgreSQL | Validado |
| Comunicação com banco | Validada |
| Banco principal | Configurado |
| Banco de testes | Configurado |
| Isolamento dos bancos | Validado |
| Migrações | Concluídas |
| Estrutura de persistência | 15 tabelas criadas |
| Servidor FastAPI | Operacional |
| API do catálogo | Operacional |
| Cadastro de usuários | Operacional |
| Autenticação | Operacional |
| Sessões | Operacionais |
| Consulta de perfil | Operacional |
| Atualização de perfil | Implementada |
| Solicitação comercial | Operacional |
| Consulta de permissões | Implementada |
| Testes automatizados | 214 aprovados |
| Integração com frontend | Validada nos fluxos principais |

### 23.2. Componentes pendentes

- Painel operacional do moderador.
- Painel operacional do administrador.
- Aprovação e rejeição de solicitações comerciais.
- Gerenciamento de estabelecimentos.
- Gerenciamento operacional de imagens comerciais.
- Moderação de estabelecimentos.
- Gerenciamento administrativo de papéis.
- Consulta administrativa de registros de auditoria.
- Migração de dados anteriores.
- Configuração de PostgreSQL remoto.
- Revisão final de segurança para produção.
- Hospedagem independente.
- Habilitação pública da autenticação.

As funcionalidades pendentes não devem ser apresentadas como concluídas.

## 24. Consolidação da versão 2.0

A expansão funcional do MVP foi encerrada para priorizar a consolidação técnica e a entrega acadêmica.

As atividades restantes concentram-se em:

1. Atualização da documentação.
2. Revisão dos arquivos destinados à publicação.
3. Padronização da identificação do projeto.
4. Publicação do código-fonte no GitHub.
5. Preparação da hospedagem independente.
6. Validação do ambiente hospedado.
7. Preparação da apresentação acadêmica.

A arquitetura operacional e as funcionalidades validadas deverão ser preservadas durante essas etapas.

## 25. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- Histórico do projeto (arquivado separadamente)
- [Documentação do frontend](../dist/README.md)
- [Guia de desenvolvimento local](../docs/DESENVOLVIMENTO_LOCAL.md)
- [Documentação de autenticação](../docs/AUTENTICACAO.md)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

Os documentos históricos devem ser interpretados considerando as diferenças entre as implementações anteriores e a arquitetura operacional da versão 2.0.

## 26. Informações acadêmicas

**Projeto:** Rota do Sol 2.0 — Plataforma Digital de Turismo.

**Componente:** Backend.

**Instituição:** Universidade de Vassouras.

**Disciplina:** Projeto de Extensão Integrador V (PEI V).

**Município atendido:** Saquarema — RJ.

**Ano:** 2026.

**Arquitetura:** Python, FastAPI e PostgreSQL.

**Versão do projeto:** 2.0.

**Situação:** Backend funcional validado em ambiente local, em preparação para publicação e entrega acadêmica.

---

Rota do Sol 2.0 — Tecnologia aplicada à valorização do turismo e ao desenvolvimento local.
