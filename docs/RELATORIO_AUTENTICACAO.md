
# Relatório Técnico de Implementação da Autenticação — Rota do Sol 2.0

## 1. Apresentação

Este relatório apresenta os resultados da implementação
do sistema de autenticação, gerenciamento de sessões,
perfil pessoal e solicitação de acesso comercial
do Rota do Sol 2.0.

O documento registra a arquitetura utilizada,
os componentes desenvolvidos, as regras operacionais,
os mecanismos de segurança, os testes executados
e as limitações identificadas.

A implementação foi validada em ambiente local,
com integração real entre frontend,
backend FastAPI e PostgreSQL.

## 2. Identificação do projeto

| Elemento | Identificação |
|---|---|
| Projeto | Rota do Sol 2.0 |
| Versão documental | 2.0.0 |
| Instituição | Universidade de Vassouras |
| Disciplina | Projeto de Extensão Integrador V |
| Ambiente validado | Desenvolvimento local |
| Backend | Python e FastAPI |
| Banco de dados | PostgreSQL |
| Data de consolidação | 04/12/2026 |

## 3. Diagnóstico inicial

As primeiras implementações do projeto
apresentavam limitações relacionadas
à autenticação, persistência de dados
e controle de acesso.

Entre as características identificadas
nas etapas anteriores estavam:

- Utilização de SQLite.
- Gerenciamento demonstrativo de conteúdos.
- Ausência inicial de contas operacionais.
- Mecanismos provisórios de autorização.
- Dependência planejada de provedores externos.
- Interfaces de autenticação exclusivamente visuais.
- Ausência de validação em PostgreSQL real.

Essas condições motivaram a evolução
da arquitetura e a implementação
de mecanismos próprios de autenticação.

## 4. Objetivo da implementação

Implementar um sistema funcional
de autenticação e gerenciamento de contas,
integrado ao portal turístico.

### 4.1. Objetivos específicos

- Permitir cadastro de usuários.
- Validar credenciais no backend.
- Proteger senhas armazenadas.
- Gerenciar sessões persistentes.
- Controlar permissões.
- Permitir consulta e atualização de perfil.
- Permitir solicitação de acesso comercial.
- Proteger operações autenticadas.
- Integrar frontend e backend.
- Validar a persistência no PostgreSQL.
- Desenvolver testes automatizados.
- Preservar a identidade visual existente.

## 5. Evolução arquitetural

A implementação anterior considerava
a utilização de Supabase Auth
como provedor externo de identidade.

A arquitetura consolidada do Rota do Sol 2.0
utiliza autenticação própria,
implementada no backend FastAPI.

| Componente | Arquitetura anterior | Arquitetura atual |
|---|---|---|
| Autenticação | Provedor externo planejado | FastAPI |
| Banco de dados | SQLite temporário | PostgreSQL |
| Credencial de sessão | JWT na integração planejada | Token opaco |
| Proteção de senha | Dependente do provedor ou mecanismo anterior | Argon2id |
| Sessões | Mecanismos anteriores | Persistência no PostgreSQL |
| Perfil | Estrutura anterior | Perfil operacional próprio |
| Acesso comercial | Implementações intermediárias | Solicitação integrada |
| Validação | Ambiente temporário | PostgreSQL real |

Os componentes anteriores permanecem
como registros históricos ou estruturas
preservadas para referência.

## 6. Tecnologias utilizadas

| Tecnologia | Responsabilidade |
|---|---|
| Python 3.12 | Linguagem do backend |
| FastAPI | API e disponibilização do frontend |
| PostgreSQL 17.9 | Persistência relacional |
| SQLAlchemy | Modelos e operações de banco |
| Psycopg | Comunicação com PostgreSQL |
| Alembic | Versionamento do esquema |
| Argon2 | Proteção de senhas |
| HTML | Estrutura das interfaces |
| CSS | Apresentação visual |
| JavaScript | Interações e comunicação HTTP |
| Pytest | Testes automatizados |
| Uvicorn | Execução da aplicação ASGI |

## 7. Arquitetura operacional

O sistema utiliza uma arquitetura
organizada em camadas.

### 7.1. Camada de apresentação

Responsável pela interação com o usuário.

Inclui:

- Formulários de cadastro.
- Formulários de login.
- Exibição de informações da conta.
- Edição de perfil.
- Solicitação comercial.
- Mensagens de retorno.
- Encerramento da sessão.

### 7.2. Camada de aplicação

Responsável pelo processamento
das requisições HTTP.

Inclui:

- Rotas.
- Validação de dados.
- Regras de negócio.
- Autenticação.
- Autorização.
- Gerenciamento de sessões.
- Tratamento de erros.

### 7.3. Camada de persistência

Responsável pelo armazenamento
e recuperação das informações.

Utiliza PostgreSQL,
SQLAlchemy e Psycopg.

### 7.4. Fluxo de comunicação

    Usuário
       |
    Frontend
       |
    HTTP / JSON
       |
    FastAPI
       |
    Serviços e regras de negócio
       |
    SQLAlchemy / Psycopg
       |
    PostgreSQL

O frontend não estabelece
conexões diretas com o banco de dados.

## 8. Componentes do backend

Os principais arquivos relacionados
à implementação operacional são:

| Arquivo | Responsabilidade |
|---|---|
| backend/app/main.py | Aplicação principal e integração das rotas |
| backend/app/config.py | Configuração do ambiente |
| backend/app/database.py | Conexões e sessões do banco |
| backend/app/auth_routes.py | Endpoints de autenticação |
| backend/app/auth_service.py | Regras de autenticação e sessões |
| backend/app/auth_security.py | Controles de segurança e permissões |
| backend/app/auth_validation.py | Validação dos dados de cadastro e perfil |
| backend/app/profile_routes.py | Endpoints de perfil e acesso comercial |
| backend/app/profile_service.py | Regras de perfil e solicitação comercial |
| backend/app/operational_models.py | Modelos operacionais do PostgreSQL |

Os módulos históricos de autenticação
não devem ser confundidos
com os serviços operacionais atuais.

## 9. Componentes do frontend

| Arquivo | Responsabilidade |
|---|---|
| dist/index.html | Portal turístico e acesso à conta |
| dist/account.html | Interface de cadastro, login e perfil |
| dist/account.js | Comportamento da área de conta |
| dist/auth-client.js | Comunicação com a API |
| dist/login-visual.css | Apresentação visual da conta |
| dist/terms.html | Termos de uso |
| dist/privacy.html | Política de privacidade |

A integração preservou a identidade visual
e os componentes turísticos existentes.

## 10. Configuração e infraestrutura

Os principais arquivos de configuração são:

- .env.example
- backend/.env.example
- .gitignore
- alembic.ini
- pytest.ini
- backend/requirements.txt

As credenciais reais permanecem
no arquivo privado .env.

Os arquivos de exemplo devem conter
somente valores demonstrativos.

## 11. Cadastro de usuários

O cadastro solicita:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Senha.
- Confirmação da senha.
- Aceite dos termos.

O backend realiza:

1. Validação da estrutura recebida.
2. Normalização dos campos.
3. Verificação dos requisitos da senha.
4. Verificação da confirmação.
5. Verificação da versão dos termos.
6. Controle de tentativas.
7. Verificação de unicidade.
8. Geração do hash da senha.
9. Persistência da conta.
10. Retorno do resultado.

Toda conta criada pelo cadastro
recebe inicialmente o papel:

    tourist

O cadastro não concede
privilégios administrativos.

## 12. Regras de validação

| Campo | Regra |
|---|---|
| Nome completo | 2 a 120 unidades UTF-16 |
| Nome de usuário | 3 a 32 caracteres |
| E-mail | Formato válido e limite de 254 caracteres |
| Senha | 15 a 128 unidades UTF-16 |
| Confirmação | Correspondência com a senha |
| Aceite dos termos | Obrigatório |
| Versão dos termos | Correspondência com a versão exigida |

O nome de usuário aceita letras minúsculas,
números e sublinhado.

Nome de usuário e e-mail possuem
restrições de unicidade.

A validação realizada pelo navegador
não substitui a validação do backend.

## 13. Proteção de senhas

A implementação utiliza Argon2id
para proteção das credenciais.

### 13.1. Configuração

| Parâmetro | Valor |
|---|---:|
| Custo de tempo | 2 |
| Custo de memória | 19.456 KiB |
| Paralelismo | 1 |
| Comprimento do hash | 32 bytes |
| Comprimento do salt | 16 bytes |

### 13.2. Diretrizes

- Não armazenar senhas em texto simples.
- Não retornar hashes pela API.
- Não registrar credenciais em logs.
- Não incluir senhas em documentos públicos.
- Não permitir recuperação da senha original.

Uma futura recuperação de conta
deverá utilizar redefinição de senha.

## 14. Implementação do login

O usuário pode autenticar-se utilizando
nome de usuário ou endereço de e-mail.

O fluxo operacional consiste em:

1. Recebimento das credenciais.
2. Validação da solicitação.
3. Verificação dos limites de tentativas.
4. Localização da conta.
5. Verificação do hash da senha.
6. Criação de uma sessão.
7. Persistência do hash do token.
8. Envio do cookie de autenticação.
9. Consulta da sessão pelo frontend.
10. Apresentação da área autenticada.

Credenciais inválidas resultam
em resposta HTTP 401.

A mensagem de erro é genérica
para reduzir a exposição de informações
sobre a existência das contas.

## 15. Gerenciamento de sessões

A autenticação utiliza tokens opacos
gerados aleatoriamente.

O token possui representação
hexadecimal de 64 caracteres.

O PostgreSQL armazena
seu hash SHA-256.

### 15.1. Cookie de autenticação

    __Host-rota_session

### 15.2. Configuração

| Atributo | Configuração |
|---|---|
| HttpOnly | Ativo |
| Secure | Ativo |
| SameSite | Lax |
| Path | / |
| Duração | 7 dias |
| Max-Age | 604800 segundos |

### 15.3. Validação da sessão

O backend verifica:

- Existência do token.
- Formato esperado.
- Correspondência do hash.
- Existência da conta.
- Prazo de validade.
- Estado de revogação.
- Papel válido.

A sessão operacional não depende
de JWT ou provedor externo.

## 16. Encerramento da sessão

O logout realiza:

- Validação da sessão.
- Verificação da origem.
- Validação do token CSRF.
- Revogação da sessão no PostgreSQL.
- Remoção do cookie de autenticação.

O token revogado não deve permitir
novas operações protegidas.

## 17. Proteção contra CSRF

As operações autenticadas de escrita
utilizam mecanismos destinados
à prevenção de requisições indevidas.

O backend verifica a origem,
o contexto da requisição
e o token CSRF correspondente.

O frontend envia o token pelo cabeçalho:

    X-CSRF-Token

O token CSRF não substitui
a credencial de sessão.

## 18. Limitação de tentativas

A implementação utiliza controles
persistentes no banco de dados.

### 18.1. Cadastro

Janela de 15 minutos:

| Controle | Limite |
|---|---:|
| Global | 100 |
| Por IP | 5 |

### 18.2. Login

Janela de 15 minutos:

| Controle | Limite |
|---|---:|
| Global | 300 |
| Por IP | 20 |
| Por identificador | 10 |

O limite atingido pode resultar
em resposta HTTP 429.

Esses mecanismos contribuem
para a prevenção de abusos,
sem eliminar integralmente os riscos.

## 19. Autorização e papéis

A arquitetura estabelece três papéis
armazenados no banco:

    tourist
    moderator
    admin

O visitante representa uma condição
de acesso anônimo.

A habilitação comercial é independente
do papel da conta.

O backend determina as permissões
a partir da identidade autenticada.

O navegador não pode atribuir
privilégios por conta própria.

## 20. Permissões operacionais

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

A existência de uma permissão
não representa necessariamente
a disponibilidade de todas as operações
associadas a ela.

Os módulos completos de moderação
e administração permanecem pendentes.

## 21. Gerenciamento do perfil pessoal

O usuário autenticado pode consultar
seus próprios dados pessoais.

Os campos editáveis são:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.

O backend impede alterações
em campos privilegiados.

### 21.1. Controles implementados

- Validação da sessão.
- Validação dos campos.
- Normalização dos dados.
- Verificação de unicidade.
- Proteção contra CSRF.
- Isolamento entre contas.
- Persistência transacional.
- Tratamento de conflitos.

### 21.2. Resultado

A alteração do nome completo
foi realizada pela interface,
confirmada após recarregamento
e verificada diretamente no PostgreSQL.

Os demais campos editáveis
foram contemplados pelos testes automatizados.

## 22. Solicitação de acesso comercial

A implementação permite que
o usuário autenticado solicite
habilitação comercial.

### 22.1. Estados

| Estado | Significado |
|---|---|
| pending | Aguardando análise |
| approved | Aprovada |
| rejected | Rejeitada |

### 22.2. Controles

- Sessão válida.
- Proteção CSRF.
- Rejeição de campos adicionais.
- Identificador único da solicitação.
- Controle transacional.
- Prevenção de duplicidade.
- Controle de concorrência.
- Consulta do estado.

### 22.3. Resultado

A criação da solicitação foi realizada
pela interface e confirmada no PostgreSQL.

O estado inicial persistido foi:

    pending

A criação da solicitação não concede
automaticamente acesso comercial.

A aprovação e rejeição operacional
por moderadores permanecem pendentes.

## 23. Módulo de moderação

O projeto possui estruturas
relacionadas à moderação.

Entre os componentes existentes estão:

- Papel moderator.
- Permissões de revisão.
- Campos de análise comercial.
- Estruturas de estabelecimentos.
- Estruturas de eventos administrativos.
- Referências históricas de interface.

Permanecem pendentes:

- Painel operacional do moderador.
- Listagem de solicitações para análise.
- Aprovação comercial.
- Rejeição comercial.
- Revisão de estabelecimentos.
- Integração completa com o frontend.
- Validação ponta a ponta.

A aprovação visual anterior
não representa homologação funcional
na arquitetura atual.

## 24. Módulo administrativo

O projeto possui estruturas
relacionadas à administração.

Entre os componentes existentes estão:

- Papel admin.
- Permissões administrativas.
- Estrutura de auditoria.
- Campos de controle de versões.
- Referências históricas de interface.

Permanecem pendentes:

- Painel administrativo operacional.
- Gerenciamento de papéis.
- Consulta operacional de auditoria.
- Procedimento seguro de criação
  do primeiro administrador.
- Integração completa das operações.
- Testes ponta a ponta do módulo.

Não existe administrador padrão
com credenciais predefinidas.

## 25. Endpoints de autenticação

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/auth/register | Consultar disponibilidade e versão dos termos |
| POST | /api/auth/register | Criar conta |
| POST | /api/auth/login | Autenticar usuário |
| POST | /api/auth/logout | Encerrar sessão |
| GET | /api/auth/session | Consultar sessão |
| GET | /api/me | Consultar identidade |
| GET | /api/me/permissions | Consultar permissões |

## 26. Endpoints de perfil

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/me/profile | Consultar perfil pessoal |
| PATCH | /api/me/profile | Atualizar campos permitidos |

## 27. Endpoints comerciais

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/me/commercial-request | Consultar solicitação |
| POST | /api/me/commercial-request | Criar solicitação |
| GET | /api/merchant/access | Verificar habilitação comercial |

Os endpoints de aprovação, rejeição
e gerenciamento de estabelecimentos
ainda não estão disponíveis
na arquitetura operacional atual.

## 28. Endpoints públicos complementares

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/health | Verificar disponibilidade da aplicação |
| GET | /api/health/ready | Verificar prontidão |
| GET | /api/contents | Consultar catálogo público |
| GET | /api/contents/{id} | Consultar conteúdo publicado |

As operações antigas de gerenciamento
genérico de conteúdos permanecem bloqueadas.

## 29. Códigos de resposta HTTP

| Código | Significado |
|---|---|
| 200 | Operação concluída |
| 201 | Registro criado |
| 401 | Autenticação ausente ou inválida |
| 403 | Operação não autorizada |
| 404 | Recurso não encontrado |
| 405 | Método não permitido |
| 409 | Conflito |
| 410 | Recurso desativado |
| 413 | Corpo da requisição acima do limite |
| 415 | Formato de conteúdo não aceito |
| 422 | Dados inválidos |
| 429 | Limite de tentativas atingido |
| 503 | Serviço indisponível ou funcionalidade bloqueada |

A utilização dos códigos depende
do contrato de cada endpoint.

## 30. Banco de dados

A arquitetura utiliza PostgreSQL 17.9
no ambiente local validado.

### 30.1. Separação dos ambientes

| Ambiente | Banco | Usuário |
|---|---|---|
| Operacional | rota_do_sol | rota_app |
| Testes | rota_do_sol_test | rota_test |

As permissões de conexão
foram verificadas separadamente.

### 30.2. Tabelas existentes

O banco operacional possui 15 tabelas:

1. alembic_version
2. contents
3. local_accounts
4. local_sessions
5. login_throttles
6. profiles
7. revoked_sessions
8. rota_administrative_audit
9. rota_auth_limits
10. rota_establishment_events
11. rota_establishment_images
12. rota_establishments
13. rota_registered_users
14. rota_registration_limits
15. rota_sessions

Parte das tabelas pertence
a implementações anteriores.

A presença de uma tabela não significa
que todas as funcionalidades relacionadas
estejam atualmente operacionais.

## 31. Tabelas operacionais de autenticação

### 31.1. rota_registered_users

Responsável pelo armazenamento de:

- Identificação da conta.
- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Hash da senha.
- Papel.
- Versão do papel.
- Datas de criação e atualização.
- Aceite dos termos.
- Solicitação comercial.
- Campos destinados à revisão comercial.

### 31.2. rota_sessions

Responsável pelo armazenamento de:

- Hash do token.
- Identificador da conta.
- Data de criação.
- Data de expiração.
- Data de revogação.

### 31.3. rota_auth_limits

Responsável pelos registros
de limitação de autenticação.

### 31.4. rota_registration_limits

Responsável pelos registros
de limitação de cadastro.

## 32. Migrações do banco

O esquema utiliza Alembic.

| Revisão | Identificação |
|---|---|
| 0001 | accounts |
| 0002 | private_data |
| 0003 | local_accounts |
| 0004 | operational_schema |

A revisão operacional validada é:

    0004_operational_schema

As migrações foram executadas
em PostgreSQL real.

O comando utilizado foi:

    python -m alembic upgrade head

A revisão pode ser consultada com:

    python -m alembic current

## 33. Integração com o frontend

A interface foi adaptada
aos contratos HTTP atuais.

Entre as operações integradas estão:

- Consulta da disponibilidade do cadastro.
- Envio de dados de cadastro.
- Login.
- Consulta da sessão.
- Consulta da identidade.
- Consulta de perfil.
- Atualização de perfil.
- Criação de solicitação comercial.
- Consulta do estado comercial.
- Logout.

O cliente JavaScript utiliza
requisições de mesma origem.

A credencial de sessão é gerenciada
por cookie do navegador.

O token CSRF permanece em memória
durante sua utilização pelo cliente.

## 34. Preservação da identidade visual

A integração funcional preservou:

- Logotipo.
- Identidade cromática.
- Organização da área de conta.
- Referências visuais do login.
- Ícone do Google.
- Tema claro e escuro.
- Navegação de retorno ao portal.

A opção Google permanece desabilitada.

Foram realizados ajustes de apresentação
nos controles de retorno e logout.

## 35. Proteção de recursos descontinuados

A aplicação mantém bloqueios
para recursos privados antigos
que não pertencem ao fluxo atual.

Entre as medidas implementadas estão:

- Bloqueio de rotas antigas.
- Bloqueio de operações administrativas
  genéricas descontinuadas.
- Restrição de métodos HTTP.
- Bloqueio de acesso a arquivos .bak.
- Controle de cache nas respostas sensíveis.
- Restrição de interpretação de conteúdo.
- Política de referência no-referrer.

Esses mecanismos deverão ser reavaliados
durante a preparação da publicação.

## 36. Privacidade e termos de uso

O cadastro exige aceite
da versão dos termos configurada
no backend.

Versão operacional:

    2026-11-11-minuta-v2

O aceite e sua data
são persistidos no PostgreSQL.

A plataforma disponibiliza:

    /terms.html
    /privacy.html

Canal de contato:

    tur.rotadosol@gmail.com

A existência das páginas legais
e dos controles técnicos
não representa aprovação jurídica definitiva.

## 37. Controle de disponibilidade

A arquitetura utiliza variáveis
para controlar a disponibilidade
das funcionalidades autenticadas.

Entre elas estão:

    AUTH_ENABLED
    REGISTRATION_ENABLED
    PRIVACY_READY
    PRIVACY_CONTROLLER
    PRIVACY_CONTACT
    SITES_DEV_PREVIEW

A validação local utiliza:

    AUTH_ENABLED=development
    REGISTRATION_ENABLED=development
    SITES_DEV_PREVIEW=1

Esse modo é destinado exclusivamente
ao ambiente controlado de desenvolvimento.

A habilitação pública depende
das condições de segurança
e privacidade estabelecidas.

## 38. Estratégia de testes

A implementação foi avaliada
por meio de:

- Testes automatizados.
- Testes de integração.
- Verificações de banco de dados.
- Testes de validação.
- Testes de segurança funcional.
- Testes de concorrência.
- Validação manual em navegador.

Os testes operacionais de persistência
utilizam PostgreSQL real.

O banco de testes é separado
do banco operacional.

## 39. Evolução dos resultados

| Etapa | Aprovados | Ignorados |
|---|---:|---:|
| Validação inicial | 166 | 44 |
| Integração da autenticação | 168 | 44 |
| Implementação de perfil e acesso comercial | 214 | 44 |
| Consolidação após integração da interface | 214 | 44 |

Os resultados representam
execuções distintas da suíte.

Não devem ser somados.

## 40. Resultado consolidado

### Data

04/12/2026.

### Comando executado

    python -m pytest -q -rs --tb=short

### Resultado registrado

| Indicador | Quantidade |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Tempo de execução | 22,14 segundos |

Os testes efetivamente executados
não apresentaram falhas.

Os testes ignorados não constituem
testes aprovados.

## 41. Testes específicos de perfil e acesso comercial

O arquivo:

    backend/tests/test_profile_operational.py

contempla testes relacionados
ao perfil pessoal e à solicitação comercial.

Resultado específico:

| Indicador | Resultado |
|---|---:|
| Testes aprovados | 46 |
| Testes com falha | 0 |
| Avisos técnicos | 2 |
| Tempo de execução | 6,08 segundos |

Os 46 testes estão incluídos
nos 214 testes aprovados
da execução consolidada.

## 42. Cenários contemplados

Entre os cenários testados estão:

- Cadastro válido.
- Cadastro inválido.
- Conflitos de nome de usuário.
- Conflitos de e-mail.
- Login válido.
- Login inválido.
- Consulta de sessão.
- Expiração de sessão.
- Revogação de sessão.
- Logout.
- Controle de permissões.
- Proteção CSRF.
- Verificação de origem.
- Limitação de tentativas.
- Consulta do próprio perfil.
- Atualização de perfil.
- Rejeição de campos privilegiados.
- Isolamento entre contas.
- Criação de solicitação comercial.
- Prevenção de duplicidade.
- Concorrência.
- Métodos HTTP não permitidos.
- Bloqueios relacionados à privacidade.

Os estados comerciais aprovado
e rejeitado também foram avaliados
em cenários controlados de banco.

Isso não comprova a existência
de um fluxo operacional de moderação.

## 43. Testes ignorados e avisos

Os 44 testes ignorados incluem
verificações de implementações históricas
e testes dependentes de componentes
adicionais da infraestrutura anterior.

Os cinco avisos técnicos
não representaram falhas
na execução consolidada.

A suíte JavaScript histórica
não foi reexecutada
na última consolidação.

Os resultados não representam
uma auditoria completa de segurança
ou validação em produção.

## 44. Validação manual integrada

Foram realizadas operações reais
por meio da interface.

| Funcionalidade | Resultado |
|---|---|
| Abertura da área de conta | Validada |
| Cadastro | Validado |
| Login | Validado |
| Identificação do usuário | Validada |
| Persistência após recarregamento | Validada |
| Logout | Validado |
| Atualização do nome completo | Validada |
| Solicitação comercial | Validada |
| Consulta do estado comercial | Validada |
| Persistência no PostgreSQL | Validada |

As verificações utilizaram
contas fictícias de desenvolvimento.

## 45. Evidência de persistência

A persistência foi confirmada
por consulta direta ao PostgreSQL.

A consulta abaixo permite verificar
informações não relacionadas às credenciais:

    SELECT
        full_name,
        username,
        role,
        merchant_request_status
    FROM rota_registered_users;

Durante a validação foi confirmada
a atualização do nome completo
de uma conta de teste.

Também foi confirmado
o estado pending
da solicitação comercial.

Não devem ser apresentados
hashes, tokens ou senhas
nas evidências acadêmicas.

## 46. Evidências de comunicação HTTP

Durante a validação manual
foram observadas respostas
compatíveis com os fluxos implementados.

| Operação | Resultado HTTP observado |
|---|---|
| Consulta da configuração de cadastro | 200 |
| Cadastro | 201 |
| Login | 200 |
| Consulta de sessão | 200 |

Essas respostas foram acompanhadas
da verificação do comportamento
da interface e da persistência.

Uma resposta HTTP de sucesso,
isoladamente, não substitui
a validação da operação completa.

## 47. Execução local

Com o ambiente virtual ativo,
as dependências instaladas
e o PostgreSQL configurado,
executar:

    python -m alembic upgrade head

    python -m backend.scripts.bootstrap

    python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

### Endereços locais

| Recurso | Endereço |
|---|---|
| Portal | http://127.0.0.1:8000 |
| Área de conta | http://127.0.0.1:8000/account |
| Documentação da API | http://127.0.0.1:8000/docs |

A configuração atual restringe
a execução ao ambiente local.

## 48. Documentação da API

O FastAPI disponibiliza
documentação baseada em OpenAPI.

A interface Swagger UI permite:

- Consultar endpoints.
- Identificar métodos HTTP.
- Examinar contratos disponíveis.
- Verificar respostas documentadas.
- Realizar solicitações de desenvolvimento.

A utilização da documentação
deve respeitar os controles
de autenticação e autorização.

## 49. Comparação dos resultados

| Critério | Relatório anterior | Relatório atual |
|---|---|---|
| PostgreSQL real | Não validado | Validado localmente |
| Autenticação própria | Não consolidada | Operacional |
| Proteção de senhas | Dependente da arquitetura anterior | Argon2id |
| Sessões | Integração anterior | Persistentes |
| Cadastro | Dependente de etapas anteriores | Validado |
| Login | Dependente de configuração anterior | Validado |
| Perfil pessoal | Estrutura anterior | Integrado |
| Solicitação comercial | Não contemplada integralmente | Validada |
| Testes | 26 aprovados naquela etapa | 214 aprovados |
| Validação em navegador | Pendente naquela etapa | Fluxos principais validados |
| Publicação independente | Pendente | Pendente |

Os resultados anteriores
pertencem a uma etapa distinta
do desenvolvimento.

## 50. Funcionalidades pendentes

Permanecem registradas:

- Confirmação de endereço de e-mail.
- Recuperação de senha.
- Alteração autenticada de senha.
- Google OAuth.
- Autenticação multifator.
- Exclusão de conta pela interface.
- Gerenciamento comercial completo.
- Aprovação e rejeição comercial.
- Moderação operacional.
- Administração operacional.
- Atendimento integral aos titulares.
- Política definitiva de retenção.
- Auditoria de segurança.
- Auditoria de acessibilidade.
- Validação em produção.

Essas funcionalidades não devem
ser apresentadas como concluídas.

## 51. Dependências para publicação

A publicação independente exige:

- Hospedagem compatível com FastAPI.
- PostgreSQL remoto ou infraestrutura equivalente.
- Configuração segura das variáveis de ambiente.
- Revisão das restrições de conexão.
- Revisão das regras de origem.
- Comunicação HTTPS.
- Proteção das credenciais.
- Configuração de domínio.
- Revisão das condições legais.
- Validação da aplicação publicada.

A configuração atual do backend
restringe conexões e origens
ao ambiente local.

A simples transferência dos arquivos
não garante funcionamento em produção.

## 52. Preparação para versionamento

A publicação do código-fonte
deverá preservar:

- Organização dos arquivos.
- Documentação técnica.
- Histórico de desenvolvimento disponível.
- Migrações.
- Contratos HTTP.
- Testes automatizados.
- Registros de decisões.
- Pendências identificadas.

Deverá ser realizada revisão
dos arquivos sensíveis
antes do envio ao repositório.

Não devem ser publicados:

- Arquivos .env reais.
- Senhas.
- Tokens.
- Chaves privadas.
- Backups sensíveis.
- Dados pessoais de usuários.

A publicação do novo repositório
da versão 2.0 permanece pendente.

## 53. Preparação acadêmica

A implementação fornece evidências
para apresentação técnica
do produto mínimo viável.

Durante a defesa,
os integrantes deverão demonstrar:

- Arquitetura utilizada.
- Comunicação frontend e backend.
- Cadastro real.
- Login real.
- Persistência da sessão.
- Atualização de perfil.
- Solicitação comercial.
- Persistência no PostgreSQL.
- Testes automatizados.
- Limitações existentes.

A rastreabilidade formal
entre requisitos acadêmicos,
casos de uso, regras de negócio
e funcionalidades implementadas
deverá ser revisada separadamente.

## 54. Preservação do relatório anterior

O relatório original foi destinado
à preservação histórica em:

    [arquivo historico externo]

O documento registra:

- Diagnóstico inicial.
- Arquivos criados naquela etapa.
- Arquivos modificados.
- Integração externa planejada.
- Testes realizados em SQLite.
- Limitações do ambiente.
- Referência histórica de Git.
- Dependências e pendências.

Essas informações devem permanecer
associadas à etapa original.

Não devem ser utilizadas
como descrição operacional
do Rota do Sol 2.0.

## 55. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Autenticação](AUTENTICACAO.md)
- [Desenvolvimento local](DESENVOLVIMENTO_LOCAL.md)
- [Decisões arquiteturais](DECISOES_ARQUITETURAIS.md)
- [Defesa técnica](DEFESA_AUTENTICACAO.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Histórico de implementação](HISTORICO_IMPLEMENTACAO.md)
- [Interações e privacidade](INTERACOES_E_PRIVACIDADE.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- [Testes de autenticação](TESTES_AUTENTICACAO.md)
- [Relatório local](RELATORIO_LOCAL.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- Relatório original (arquivado separadamente)
- Índice histórico (arquivado separadamente)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 56. Conclusão verificável

A implementação de autenticação
do Rota do Sol 2.0 estabelece
uma integração funcional entre
frontend, backend FastAPI e PostgreSQL.

Foram implementados e validados
os principais fluxos de cadastro,
login, sessões, logout,
perfil pessoal e solicitação comercial.

A persistência foi confirmada
em PostgreSQL real.

A última execução consolidada
registrou 214 testes aprovados,
zero falhas e 44 testes ignorados.

Os resultados demonstram
o funcionamento dos cenários
efetivamente avaliados
em ambiente local.

A publicação independente,
a conclusão dos módulos privilegiados
e a homologação em produção
permanecem pendentes.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Relatório técnico de implementação.

**Última atualização:** 04/12/2026.
