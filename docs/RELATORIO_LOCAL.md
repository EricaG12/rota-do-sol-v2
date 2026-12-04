
# Relatório de Desenvolvimento e Validação Local — Rota do Sol 2.0

## 1. Apresentação

Este relatório apresenta os procedimentos, resultados
e evidências relacionados à configuração, implementação
e validação local do Rota do Sol 2.0.

A versão atual estabelece uma arquitetura Full Stack
com comunicação real entre frontend, backend
e banco de dados PostgreSQL.

O documento registra as funcionalidades implementadas,
as verificações realizadas, as decisões técnicas
e as limitações existentes.

## 2. Identificação

| Elemento | Identificação |
|---|---|
| Projeto | Rota do Sol 2.0 |
| Versão documental | 2.0.0 |
| Instituição | Universidade de Vassouras |
| Disciplina | Projeto de Extensão Integrador V |
| Ambiente | Desenvolvimento local |
| Sistema operacional | Windows |
| Data de consolidação | 04/12/2026 |

## 3. Diretriz vigente

A arquitetura atual foi consolidada
e validada em ambiente local.

A continuidade do projeto prevê:

- Finalização da documentação.
- Revisão dos arquivos.
- Organização do código-fonte.
- Publicação em repositório GitHub autorizado.
- Preparação de hospedagem independente.
- Validação da aplicação publicada.
- Preparação da entrega acadêmica.

A publicação independente da versão 2.0
ainda não foi realizada.

As configurações locais de desenvolvimento
não devem ser utilizadas diretamente
como configurações de produção.

## 4. Diagnóstico da arquitetura anterior

O ambiente anterior apresentava
as seguintes características:

- SQLite utilizado temporariamente.
- Autenticação local baseada em scrypt.
- Sessões com duração de oito horas.
- Cookies com SameSite=Strict.
- Integração externa preparada.
- Migrações até a revisão 0003.
- Ausência de validação em PostgreSQL real.

A utilização temporária de SQLite
decorreu de limitações técnicas
do ambiente anterior.

Essas limitações motivaram a consolidação
de uma nova arquitetura operacional.

## 5. Objetivos da consolidação local

- Configurar PostgreSQL real.
- Separar os ambientes operacional e de testes.
- Aplicar as migrações do banco.
- Restabelecer o catálogo turístico.
- Integrar a autenticação ao frontend.
- Validar a persistência das sessões.
- Implementar o gerenciamento de perfil.
- Implementar a solicitação comercial.
- Executar testes automatizados.
- Preservar a identidade visual.
- Documentar os resultados.
- Preparar a futura publicação.

## 6. Ambiente tecnológico validado

| Componente | Versão ou tecnologia |
|---|---|
| Sistema operacional | Windows |
| Terminal | PowerShell |
| Editor | Visual Studio Code |
| Python | 3.12.10 |
| PostgreSQL | 17.9 |
| Git | 2.51.0.windows.1 |
| Backend | FastAPI |
| Servidor ASGI | Uvicorn |
| ORM | SQLAlchemy |
| Driver PostgreSQL | Psycopg |
| Migrações | Alembic |
| Testes | Pytest |
| Proteção de senhas | Argon2id |
| Frontend | HTML, CSS e JavaScript |

As versões das dependências Python
devem ser consultadas no arquivo
backend/requirements.txt.

## 7. Organização da arquitetura

A aplicação está organizada
em componentes de apresentação,
processamento e persistência.

    Frontend
        |
        | HTTP / JSON
        |
    FastAPI
        |
    Serviços e regras de negócio
        |
    SQLAlchemy / Psycopg
        |
    PostgreSQL

O frontend não possui acesso direto
ao banco de dados.

As operações são intermediadas
pelos serviços do backend.

## 8. Estrutura principal do projeto

    codigo/
    ├── backend/
    │   ├── app/
    │   ├── migrations/
    │   ├── scripts/
    │   ├── tests/
    │   └── requirements.txt
    ├── contracts/
    ├── dist/
    ├── docs/
    │   ├── [arquivo historico externo]
    │   ├── evidencias/
    │   └── modulos/
    ├── drizzle/
    ├── frontend-tests/
    ├── scripts/
    ├── sites-compat/
    ├── .env.example
    ├── .gitignore
    ├── alembic.ini
    ├── pytest.ini
    ├── render.yaml
    ├── CHANGELOG.md
    ├── DOCUMENTACAO_PENDENTE.md
    └── README.md

Parte dos componentes preservados
pertence a implementações anteriores.

Sua presença não significa que estejam
ativos na arquitetura operacional atual.

## 9. Ambiente virtual Python

Foi utilizado um ambiente virtual
para isolamento das dependências.

O ambiente virtual encontra-se
no diretório superior à pasta codigo.

Estrutura local:

    Diretorio do projeto/
    ├── .venv/
    ├── backups/
    └── codigo/

A ativação a partir da pasta codigo
pode ser realizada com:

    ..\.venv\Scripts\Activate.ps1

A instalação das dependências utiliza:

    python -m pip install -r backend/requirements.txt

O ambiente virtual não deve ser incluído
no repositório Git.

Após a renomeação do diretório principal,
o ambiente virtual deverá ser recriado
e novamente validado.

## 10. Configuração do PostgreSQL

O PostgreSQL foi configurado
e validado no ambiente Windows.

### 10.1. Serviço

    postgresql-x64-17

O serviço foi identificado
em estado de execução.

### 10.2. Endereço local

    127.0.0.1

### 10.3. Porta

    5432

### 10.4. Cliente de administração

    C:\Program Files\PostgreSQL\17\bin\psql.exe

A conexão foi realizada utilizando
o cliente oficial do PostgreSQL.

## 11. Separação dos bancos de dados

Foram estabelecidos dois bancos distintos.

| Ambiente | Banco | Usuário |
|---|---|---|
| Operacional | rota_do_sol | rota_app |
| Testes | rota_do_sol_test | rota_test |

A separação reduz o risco
de interferência dos testes
nos dados operacionais.

As credenciais de cada ambiente
são independentes.

## 12. Controle de permissões do banco

Foram configuradas permissões
específicas para os usuários da aplicação.

A permissão genérica de conexão
dos dois bancos foi revogada de PUBLIC.

A matriz de acesso verificada foi:

| Usuário | rota_do_sol | rota_do_sol_test |
|---|---|---|
| rota_app | Permitido | Negado |
| rota_test | Negado | Permitido |

O usuário administrativo do PostgreSQL
não é utilizado como credencial
normal da aplicação.

A configuração de privilégios deverá
ser reavaliada antes da publicação.

## 13. Configuração das variáveis de ambiente

A aplicação utiliza um arquivo .env
para armazenar configurações locais.

Entre as variáveis utilizadas estão:

    AUTH_PROVIDER
    DATABASE_URL
    TEST_DATABASE_URL
    APP_URL
    PRIVACY_READY
    PRIVACY_CONTROLLER
    PRIVACY_CONTACT
    AUTH_ENABLED
    REGISTRATION_ENABLED
    SITES_DEV_PREVIEW

As credenciais reais não devem
ser incluídas neste relatório.

Os arquivos .env.example
devem apresentar somente exemplos
e instruções de configuração.

## 14. Configuração de desenvolvimento

Durante a validação local,
foram utilizadas as seguintes opções:

    AUTH_PROVIDER=local
    APP_URL=http://127.0.0.1:8000
    AUTH_ENABLED=development
    REGISTRATION_ENABLED=development
    SITES_DEV_PREVIEW=1
    PRIVACY_READY=0

Essa configuração permite
a avaliação controlada dos fluxos
de autenticação em loopback.

Não representa autorização
para disponibilização pública
do cadastro de usuários.

## 15. Validação das conexões

Foram realizadas conexões reais
por meio de SQLAlchemy e Psycopg.

### Banco operacional

Resultado registrado:

    ('rota_app', 'rota_do_sol')

### Banco de testes

Resultado registrado:

    ('rota_test', 'rota_do_sol_test')

Os resultados confirmaram
a identificação correta dos usuários
e dos bancos utilizados.

## 16. Aplicação das migrações

O versionamento do esquema
é realizado por Alembic.

| Revisão | Identificação |
|---|---|
| 0001 | accounts |
| 0002 | private_data |
| 0003 | local_accounts |
| 0004 | operational_schema |

Comando executado:

    python -m alembic upgrade head

A revisão final validada foi:

    0004_operational_schema

A execução ocorreu em PostgreSQL real,
superando a limitação registrada
nas etapas anteriores.

## 17. Estrutura do banco operacional

Após a aplicação das migrações,
foram identificadas 15 tabelas.

| Tabela | Finalidade |
|---|---|
| alembic_version | Controle das migrações |
| contents | Catálogo turístico principal |
| local_accounts | Contas da implementação anterior |
| local_sessions | Sessões da implementação anterior |
| login_throttles | Limites da implementação anterior |
| profiles | Estrutura anterior de perfis |
| revoked_sessions | Estrutura anterior de revogação |
| rota_administrative_audit | Auditoria administrativa |
| rota_auth_limits | Limitação de autenticação |
| rota_establishment_events | Eventos de estabelecimentos |
| rota_establishment_images | Metadados de imagens |
| rota_establishments | Estrutura de estabelecimentos |
| rota_registered_users | Contas operacionais |
| rota_registration_limits | Limitação de cadastro |
| rota_sessions | Sessões operacionais |

As estruturas comerciais e administrativas
foram preparadas para continuidade.

Nem todas possuem serviços e interfaces
operacionais na versão atual.

## 18. Inicialização do catálogo turístico

Durante a primeira execução,
foi identificada a ausência
dos registros principais do catálogo.

A API estava operacional,
mas retornava uma coleção vazia.

Como o frontend consultava o backend,
os cards principais não eram exibidos.

### 18.1. Adequações realizadas

Foram revisados os arquivos:

    backend/app/schemas.py
    backend/seed.json
    backend/scripts/seed.py

As adequações contemplaram:

- Validação das categorias.
- Validação dos campos.
- Identificação dos conteúdos.
- Leitura explícita em UTF-8.
- Persistência dos registros.
- Controle da sequência de identificadores.
- Prevenção de carga inicial duplicada.

### 18.2. Inicialização

Comando executado:

    python -m backend.scripts.bootstrap

Resultado registrado:

    Catálogo carregado: 6 registros.

### 18.3. Resultado

Os seis cards principais voltaram
a ser exibidos no frontend,
utilizando registros persistidos
no PostgreSQL.

## 19. Catálogo operacional

| ID | Conteúdo | Categoria |
|---|---|---|
| 1 | Praias de Saquarema | Praias |
| 2 | Turismo Religioso | Atrativos |
| 3 | Gastronomia em Saquarema | Gastronomia |
| 4 | Área do Surfista | Surfe |
| 5 | Onde ficar em Saquarema | Hospedagem |
| 6 | Eventos em Saquarema | Eventos |

Os seis registros foram cadastrados
com estado published.

A consulta pública utiliza:

    GET /api/contents

O conteúdo turístico detalhado
continua organizado parcialmente
em arquivos JavaScript e JSON.

A persistência dos seis registros
não representa migração integral
de todos os dados turísticos.

## 20. Execução da aplicação

O servidor local foi iniciado com:

    python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

### Endereços disponíveis

| Recurso | Endereço |
|---|---|
| Portal | http://127.0.0.1:8000 |
| Área de conta | http://127.0.0.1:8000/account |
| Documentação da API | http://127.0.0.1:8000/docs |
| Verificação de saúde | http://127.0.0.1:8000/api/health |
| Verificação de prontidão | http://127.0.0.1:8000/api/health/ready |
| Catálogo público | http://127.0.0.1:8000/api/contents |

A aplicação disponibiliza
frontend e API na mesma origem.

## 21. Autenticação operacional

A versão atual utiliza
autenticação própria no FastAPI.

As funcionalidades implementadas incluem:

- Cadastro.
- Login por nome de usuário.
- Login por endereço de e-mail.
- Consulta de sessão.
- Consulta de identidade.
- Consulta de permissões.
- Logout.

A autenticação não depende
de serviços externos de identidade.

Os adaptadores anteriores
não constituem o fluxo operacional atual.

## 22. Proteção de credenciais

As senhas são protegidas
pelo algoritmo Argon2id.

| Parâmetro | Valor |
|---|---:|
| Custo de tempo | 2 |
| Custo de memória | 19.456 KiB |
| Paralelismo | 1 |
| Comprimento do hash | 32 bytes |
| Comprimento do salt | 16 bytes |

As senhas não são armazenadas
em texto simples.

A autenticação verifica
a correspondência entre a senha
apresentada e o hash armazenado.

## 23. Gerenciamento de sessões

A implementação utiliza
tokens opacos de sessão.

O PostgreSQL armazena
o hash SHA-256 do token.

A credencial é entregue
ao navegador por cookie.

| Propriedade | Configuração |
|---|---|
| Nome | __Host-rota_session |
| HttpOnly | Ativo |
| Secure | Ativo |
| SameSite | Lax |
| Path | / |
| Duração | 7 dias |

O logout revoga a sessão
e remove o cookie correspondente.

A configuração anterior
de oito horas e SameSite=Strict
não representa a implementação atual.

## 24. Controles de segurança

Foram implementados mecanismos
relacionados a:

- Validação de dados no servidor.
- Proteção de senhas.
- Validação de sessões.
- Expiração de sessões.
- Revogação de sessões.
- Verificação de origem.
- Proteção contra CSRF.
- Limitação de tentativas.
- Controle de permissões.
- Isolamento entre contas.
- Bloqueio de campos privilegiados.
- Restrição de métodos HTTP.
- Bloqueio de rotas descontinuadas.
- Controle de cache.
- Bloqueio de arquivos .bak.

Esses mecanismos contribuem
para a segurança da aplicação,
mas não constituem auditoria integral.

## 25. Integração da interface de conta

Os principais arquivos envolvidos são:

    dist/account.html
    dist/account.js
    dist/auth-client.js
    dist/login-visual.css

A interface foi adaptada
aos contratos HTTP operacionais.

Foram preservados:

- Logotipo.
- Identidade visual.
- Organização dos formulários.
- Ícone de autenticação Google.
- Navegação de retorno ao portal.
- Preferências de apresentação.

A autenticação Google permanece desabilitada.

## 26. Validação do cadastro

Foi utilizada uma conta fictícia
para avaliação do fluxo.

O cadastro foi realizado
pela interface do navegador.

A resposta HTTP observada foi:

    POST /api/auth/register
    201 Created

O cadastro resultou na criação
de uma conta operacional.

O papel inicial atribuído foi:

    tourist

Não foram utilizados dados pessoais
reais de visitantes externos
nessa validação.

## 27. Validação do login

A autenticação foi realizada
pela interface da área de conta.

Respostas HTTP observadas:

    POST /api/auth/login
    200 OK

    GET /api/auth/session
    200 OK

A interface apresentou
a identificação da conta autenticada.

Também foram verificadas:

- Persistência após recarregamento.
- Navegação entre conta e portal.
- Encerramento da sessão.

A validação ocorreu em navegador
e ambiente local controlado.

## 28. Implementação do perfil pessoal

Foram desenvolvidos os componentes:

    backend/app/profile_routes.py
    backend/app/profile_service.py

O perfil permite consultar
e atualizar os seguintes campos:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.

O backend impede alterações
em campos privilegiados.

A implementação utiliza validação,
controle de unicidade,
proteção CSRF e persistência transacional.

## 29. Validação do perfil pessoal

A alteração do nome completo
foi realizada pela interface.

Após a operação:

1. O backend processou a atualização.
2. A interface apresentou o novo nome.
3. A página foi recarregada.
4. O novo nome permaneceu disponível.
5. A informação foi consultada
   diretamente no PostgreSQL.

A persistência foi confirmada.

Os demais campos editáveis
foram avaliados pelos testes automatizados.

## 30. Solicitação de acesso comercial

A versão atual permite
que usuários autenticados
solicitem habilitação comercial.

A solicitação recebe inicialmente
o estado:

    pending

Os estados previstos são:

    pending
    approved
    rejected

A solicitação não altera
automaticamente o papel da conta.

Também não concede automaticamente
acesso ao gerenciamento comercial.

## 31. Validação da solicitação comercial

O fluxo foi executado
pela interface da área de conta.

Foram verificadas:

- Criação da solicitação.
- Exibição do estado.
- Persistência após recarregamento.
- Persistência no PostgreSQL.

O estado confirmado foi:

    pending

A conta permaneceu com o papel:

    tourist

Os fluxos de aprovação e rejeição
por moderadores não foram implementados
integralmente na arquitetura atual.

## 32. Evidência de persistência

A consulta abaixo permite verificar
dados básicos de contas de teste:

    SELECT
        full_name,
        username,
        role,
        merchant_request_status
    FROM rota_registered_users;

Durante a validação,
foram confirmados os seguintes dados fictícios:

| Campo | Resultado |
|---|---|
| Nome completo | Turista de Teste Atualizado |
| Nome de usuário | turista_teste |
| Papel | tourist |
| Solicitação comercial | pending |

As evidências acadêmicas não devem
apresentar senhas, hashes,
tokens ou credenciais do banco.

## 33. Papéis e permissões

A arquitetura distingue
os seguintes papéis autenticados:

    tourist
    moderator
    admin

O visitante corresponde
à condição de acesso anônimo.

A habilitação comercial
é independente do papel.

As permissões são determinadas
pelo backend a partir
da identidade autenticada.

## 34. Situação do módulo comercial

A solicitação de acesso comercial
está operacional.

O gerenciamento completo
de estabelecimentos permanece pendente.

Entre as funcionalidades futuras estão:

- Cadastro de estabelecimentos.
- Edição de informações.
- Gerenciamento de imagens.
- Envio para análise.
- Acompanhamento de revisão.
- Publicação de conteúdo aprovado.

As estruturas correspondentes
estão parcialmente preparadas
no banco de dados.

## 35. Situação do módulo de moderação

O projeto possui:

- Papel moderator.
- Permissões de revisão.
- Estruturas de persistência.
- Campos de análise comercial.
- Referências históricas de interface.

Permanecem pendentes:

- Painel operacional.
- Listagem de solicitações.
- Aprovação comercial.
- Rejeição comercial.
- Revisão de estabelecimentos.
- Integração completa.
- Validação ponta a ponta.

A aprovação visual anterior
não equivale à homologação funcional
da versão 2.0.

## 36. Situação do módulo administrativo

O projeto possui:

- Papel admin.
- Permissões administrativas.
- Estruturas de auditoria.
- Campos de controle de versões.
- Referências históricas de interface.

Permanecem pendentes:

- Painel operacional.
- Gerenciamento de papéis.
- Consulta de auditoria.
- Procedimento seguro de criação
  do primeiro administrador.
- Validação das operações privilegiadas.

A presença dessas estruturas
não representa conclusão do módulo.

## 37. Endpoints operacionais

### Autenticação

| Método | Endpoint |
|---|---|
| GET | /api/auth/register |
| POST | /api/auth/register |
| POST | /api/auth/login |
| POST | /api/auth/logout |
| GET | /api/auth/session |
| GET | /api/me |
| GET | /api/me/permissions |

### Perfil pessoal

| Método | Endpoint |
|---|---|
| GET | /api/me/profile |
| PATCH | /api/me/profile |

### Solicitação comercial

| Método | Endpoint |
|---|---|
| GET | /api/me/commercial-request |
| POST | /api/me/commercial-request |
| GET | /api/merchant/access |

### Recursos públicos

| Método | Endpoint |
|---|---|
| GET | /api/health |
| GET | /api/health/ready |
| GET | /api/contents |
| GET | /api/contents/{id} |

As operações administrativas antigas
de gerenciamento genérico
permanecem bloqueadas.

## 38. Validação do portal turístico

Foram verificadas manualmente
as funcionalidades principais
do portal local.

| Funcionalidade | Resultado |
|---|---|
| Card Praias | Verificado |
| Card Turismo Religioso | Verificado |
| Card Gastronomia | Verificado |
| Card Hospedagens | Verificado |
| Card Eventos | Verificado |
| Card Área do Surfista | Verificado |
| Carregamento das imagens | Verificado |
| Pesquisa textual | Verificada |
| Filtros por categoria | Verificados |
| Filtros por localização | Verificados |
| Agenda | Verificada |
| Roteiros | Verificados |
| Notícias | Verificadas |
| Galeria | Verificada |
| Planejamento turístico | Verificado |
| Idioma português | Verificado |
| Idioma inglês | Verificado |
| Tema claro e escuro | Verificados |
| Páginas legais | Abertura verificada |

A avaliação não representa
uma auditoria completa dos conteúdos,
fontes externas ou dispositivos.

## 39. Atualização dos eventos

O módulo de eventos utiliza
dados editoriais previamente cadastrados.

A classificação temporal considera
as datas disponíveis e o fuso horário:

    America/Sao_Paulo

A classificação dos eventos existentes
pode ser atualizada automaticamente
de acordo com a data.

A descoberta e inclusão de novos eventos
não ocorre automaticamente.

A atualização editorial permanece necessária.

## 40. Estratégia de testes

A validação automatizada utiliza Pytest.

Os testes operacionais de persistência
utilizam PostgreSQL real.

A estratégia contempla:

- Separação dos bancos.
- Esquemas temporários de teste.
- Preparação controlada de dados.
- Isolamento das verificações.
- Limpeza das estruturas temporárias.
- Validação de respostas HTTP.
- Validação de regras de negócio.
- Verificação de persistência.
- Testes de concorrência.
- Testes de segurança funcional.

## 41. Evolução das verificações

Os resultados registrados
durante a consolidação foram:

| Etapa | Aprovados | Ignorados |
|---|---:|---:|
| Validação inicial em PostgreSQL | 166 | 44 |
| Integração da autenticação | 168 | 44 |
| Perfil e solicitação comercial | 214 | 44 |
| Validação final da integração | 214 | 44 |

Esses resultados correspondem
a execuções distintas.

Não devem ser somados.

## 42. Resultado consolidado

### Data

04/12/2026.

### Comando

    python -m pytest -q -rs --tb=short

### Resultado

| Indicador | Quantidade |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Tempo de execução | 22,14 segundos |

Os testes executados
não apresentaram falhas.

Os testes ignorados
não constituem testes aprovados.

## 43. Testes de perfil e acesso comercial

Arquivo:

    backend/tests/test_profile_operational.py

Comando executado:

    python -m pytest backend/tests/test_profile_operational.py -q --tb=short -x

Resultado:

| Indicador | Quantidade |
|---|---:|
| Testes aprovados | 46 |
| Testes com falha | 0 |
| Avisos técnicos | 2 |
| Tempo de execução | 6,08 segundos |

Os 46 testes fazem parte
da suíte consolidada de 214 aprovados.

Entre os cenários avaliados estão:

- Consulta do perfil.
- Atualização de dados.
- Validação de campos.
- Conflitos de unicidade.
- Isolamento entre contas.
- Rejeição de campos privilegiados.
- Proteção CSRF.
- Criação de solicitação comercial.
- Prevenção de duplicidade.
- Concorrência.
- Bloqueios de privacidade.

## 44. Testes ignorados

A execução consolidada registrou
44 testes ignorados.

A distribuição corresponde a:

- 42 testes históricos.
- 2 testes dependentes de componentes
  adicionais da infraestrutura anterior.

Os testes históricos são preservados
para referência e avaliação específica.

Os dois testes adicionais dependem
de componentes do ambiente Worker,
incluindo Node e hash-wasm.

A suíte JavaScript histórica
não foi reexecutada
na última consolidação.

## 45. Avisos técnicos

A execução consolidada registrou
cinco avisos técnicos.

Entre os avisos observados
durante as verificações estão
referências relacionadas a:

- Integração Starlette e HTTPX.
- Configuração de separadores
  de caminhos do Alembic.

Os avisos não produziram falhas
na execução registrada.

A atualização das dependências
e a revisão desses avisos
permanecem atividades de manutenção.

## 46. Comparação com o relatório anterior

| Critério | Arquitetura anterior | Rota do Sol 2.0 |
|---|---|---|
| Banco | SQLite temporário | PostgreSQL real |
| Migração | 0003 | 0004 |
| Proteção de senhas | scrypt | Argon2id |
| Sessões | 8 horas | 7 dias |
| SameSite | Strict | Lax |
| Testes Pytest aprovados | 41 | 214 |
| Testes JavaScript | 1 aprovado naquela etapa | Não reexecutados na consolidação |
| Perfil | Implementação anterior | Perfil operacional integrado |
| Solicitação comercial | Não contemplada naquele relatório | Operacional |
| Validação PostgreSQL | Não realizada | Realizada |
| Publicação independente | Pendente | Pendente |

Os resultados pertencem
a etapas distintas do desenvolvimento.

A comparação não representa
equivalência direta de cobertura
entre as suítes de testes.

## 47. Principais arquivos desenvolvidos ou atualizados

### 47.1. Backend

    backend/app/auth_routes.py
    backend/app/auth_service.py
    backend/app/auth_security.py
    backend/app/auth_validation.py
    backend/app/profile_routes.py
    backend/app/profile_service.py
    backend/app/operational_models.py
    backend/app/main.py
    backend/app/config.py
    backend/app/database.py
    backend/app/schemas.py

### 47.2. Persistência e inicialização

    backend/seed.json
    backend/scripts/seed.py
    backend/scripts/bootstrap.py
    backend/migrations/env.py

### 47.3. Frontend

    dist/index.html
    dist/account.html
    dist/account.js
    dist/auth-client.js
    dist/login-visual.css

### 47.4. Testes

    backend/tests/test_auth_operational.py
    backend/tests/test_auth_reset.py
    backend/tests/test_profile_operational.py

### 47.5. Configuração

    .env.example
    backend/.env.example
    .gitignore
    alembic.ini
    pytest.ini

A relação apresenta os principais
componentes envolvidos na arquitetura atual.

Não constitui uma comparação Git
integral entre versões.

## 48. Documentação técnica

A consolidação da versão 2.0
inclui atualização dos documentos
de instalação, arquitetura,
segurança, testes e implementação.

Também foram estabelecidos
documentos específicos para:

- Evolução do projeto.
- Histórico de versões.
- Moderação.
- Defesa técnica.
- Privacidade.
- Relatórios de validação.

Os registros anteriores
foram organizados em:

    [arquivo historico externo]

A documentação formal acadêmica
deverá ser revisada separadamente
para incorporar as funcionalidades
efetivamente implementadas.

## 49. Segurança do versionamento

O arquivo .gitignore foi revisado
para excluir configurações sensíveis
e arquivos temporários.

Entre os elementos que não devem
ser publicados estão:

- Arquivos .env reais.
- Ambientes virtuais.
- Senhas.
- Tokens.
- Chaves privadas.
- Bancos locais.
- Backups sensíveis.
- Arquivos temporários.
- Dependências instaladas.
- Logs com informações privadas.

Os valores de senha presentes
nas URLs dos bancos
dos arquivos .env.example
foram verificados como demonstrativos.

Essa verificação não substitui
uma inspeção completa de segredos
antes do primeiro envio ao GitHub.

## 50. Padronização do projeto

Foi definida a identificação:

    Rota do Sol 2.0

A organização planejada estabelece:

| Elemento | Identificação |
|---|---|
| Marca pública | Rota do Sol |
| Projeto | Rota do Sol 2.0 |
| Diretório planejado | Rota_do_Sol_V2 |
| Repositório planejado | rota-do-sol-v2 |
| Banco operacional | rota_do_sol |
| Banco de testes | rota_do_sol_test |

A renomeação física do diretório
ainda não foi realizada.

Os nomes dos bancos existentes
serão preservados.

## 51. Preparação do GitHub

A versão local atual foi organizada
para futura publicação do código-fonte.

As próximas verificações incluem:

- Confirmar a estrutura Git existente.
- Identificar o repositório autorizado.
- Verificar arquivos ignorados.
- Inspecionar possíveis credenciais.
- Revisar arquivos de grande tamanho.
- Conferir a documentação.
- Preservar o histórico disponível.
- Preparar os commits.
- Publicar o código.

Não foi realizado push
da versão 2.0 nesta etapa.

A existência de registros históricos
de Git não comprova a presença
do histórico completo na cópia atual.

## 52. Preparação da hospedagem independente

A arquitetura deverá ser adaptada
para execução fora do ambiente local.

Entre os requisitos estão:

- Hospedagem compatível com FastAPI.
- PostgreSQL acessível pela aplicação.
- Variáveis de ambiente protegidas.
- Configuração de domínio.
- Comunicação HTTPS.
- Revisão da validação de origem.
- Revisão das regras de conexão.
- Revisão do processo de inicialização.
- Execução das migrações.
- Validação dos recursos estáticos.
- Verificação das funcionalidades publicadas.

O arquivo render.yaml existente
deverá ser auditado antes de sua utilização.

A existência desse arquivo
não comprova que a aplicação
esteja pronta para publicação.

## 53. Restrições atuais de configuração

A configuração operacional atual
possui restrições explícitas
ao ambiente local.

Entre elas estão:

- Endereços de banco limitados a loopback.
- Restrições relacionadas ao APP_URL.
- Modo de autenticação de desenvolvimento.
- Verificação de origem das requisições.
- Condições de segurança e privacidade.

Essas restrições deverão ser adaptadas
de maneira controlada
para hospedagem independente.

Não devem ser simplesmente removidas
sem mecanismos equivalentes de segurança.

## 54. Privacidade e LGPD

A arquitetura contempla mecanismos
de proteção de informações pessoais.

Entre eles estão:

- Minimização dos campos de cadastro.
- Proteção de credenciais.
- Controle de sessões.
- Controle de permissões.
- Registro de aceite dos termos.
- Consulta e atualização de perfil.
- Bloqueios de disponibilidade.

Canal de contato:

    tur.rotadosol@gmail.com

A identificação jurídica do controlador,
as bases legais definitivas,
os prazos de retenção
e os procedimentos completos
de atendimento aos titulares
permanecem sujeitos à revisão.

A implementação técnica
não representa conformidade
jurídica integral.

## 55. Funcionalidades externas pendentes

Permanecem pendentes:

- Google OAuth.
- Confirmação de e-mail.
- Serviço SMTP.
- Recuperação de senha.
- Redefinição de senha.
- Autenticação multifator.

A utilização de uma conta local
não comprova a titularidade
do endereço de e-mail informado.

Esses recursos não devem
ser apresentados como operacionais.

## 56. Limitações da validação

A validação realizada
concentrou-se no ambiente local.

Não foram concluídas:

- Auditoria integral de segurança.
- Auditoria jurídica.
- Auditoria completa de acessibilidade.
- Testes de carga em produção.
- Testes completos em aparelhos físicos.
- Avaliação de todos os navegadores.
- Homologação de hospedagem independente.
- Migração integral dos dados históricos.
- Validação completa dos módulos privilegiados.
- Reexecução da suíte JavaScript histórica.

Os resultados devem ser apresentados
de acordo com os cenários
efetivamente avaliados.

## 57. Situação consolidada

| Componente | Situação |
|---|---|
| Ambiente Python | Configurado |
| PostgreSQL | Validado |
| Banco operacional | Configurado |
| Banco de testes | Configurado |
| Migrações | Aplicadas |
| Catálogo principal | Operacional |
| Portal turístico | Operacional localmente |
| Cadastro | Validado |
| Login | Validado |
| Sessões | Validadas |
| Logout | Validado |
| Perfil pessoal | Operacional |
| Solicitação comercial | Operacional |
| Aprovação comercial | Pendente |
| Painel comercial | Parcial |
| Moderação | Parcial |
| Administração | Parcial |
| Testes automatizados | Executados |
| Documentação técnica | Em consolidação |
| GitHub da versão 2.0 | Pendente |
| Hospedagem independente | Pendente |
| Homologação em produção | Pendente |

## 58. Procedimento de reprodução local

A partir da pasta codigo,
com PostgreSQL configurado
e arquivo .env preparado:

### Ativar o ambiente virtual

    ..\.venv\Scripts\Activate.ps1

### Instalar as dependências

    python -m pip install -r backend/requirements.txt

### Aplicar as migrações

    python -m alembic upgrade head

### Inicializar o catálogo

    python -m backend.scripts.bootstrap

### Executar os testes

    python -m pytest -q -rs --tb=short

### Iniciar a aplicação

    python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

### Acessar o portal

    http://127.0.0.1:8000

O procedimento completo
de configuração inicial
está disponível no documento
DESENVOLVIMENTO_LOCAL.md.

## 59. Continuidade acadêmica

Após a consolidação técnica,
a entrega acadêmica deverá contemplar
as atividades previstas na disciplina.

| Atividade | Objetivo |
|---|---|
| Exercício 4 | Coletar feedback de usuários reais |
| Exercício 5 | Documentar os refinamentos |
| Exercício 6 | Apresentar o MVP aprimorado |
| Exercício 7 | Preparar slides e apresentação |

Os resultados de feedback
devem corresponder a avaliações reais.

Não devem ser produzidas
evidências fictícias de utilização.

## 60. Preservação do relatório anterior

O relatório original de adaptação
para desenvolvimento local
foi destinado à preservação em:

    [arquivo historico externo]

Esse documento registra:

- Autenticação local anterior.
- Utilização de scrypt.
- Sessões de oito horas.
- SQLite temporário.
- Migrações até 0003.
- 41 testes Pytest aprovados.
- 1 teste JavaScript aprovado.
- Limitações técnicas anteriores.
- Relação histórica de arquivos.

Essas informações permanecem
válidas como registros históricos.

Não representam a configuração
operacional do Rota do Sol 2.0.

## 61. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Desenvolvimento local](DESENVOLVIMENTO_LOCAL.md)
- [Decisões arquiteturais](DECISOES_ARQUITETURAIS.md)
- [Autenticação](AUTENTICACAO.md)
- [Relatório de autenticação](RELATORIO_AUTENTICACAO.md)
- [Testes de autenticação](TESTES_AUTENTICACAO.md)
- [Interações e privacidade](INTERACOES_E_PRIVACIDADE.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Histórico de implementação](HISTORICO_IMPLEMENTACAO.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- [Defesa técnica](DEFESA_AUTENTICACAO.md)
- [Publicação](PUBLICACAO.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- Relatório local original (arquivado separadamente)
- Índice histórico (arquivado separadamente)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 62. Conclusão verificável

O Rota do Sol 2.0 possui
uma arquitetura Full Stack
validada em ambiente local.

A integração entre frontend,
FastAPI e PostgreSQL
foi demonstrada por operações reais.

Foram confirmados os fluxos
de cadastro, login, sessões,
logout, atualização de perfil
e solicitação comercial.

O catálogo principal foi restabelecido
com persistência em PostgreSQL.

A última execução consolidada
registrou 214 testes aprovados,
zero falhas e 44 testes ignorados.

Os resultados superam
as limitações técnicas registradas
nas primeiras implementações.

A conclusão dos módulos privilegiados,
a publicação independente
e a homologação em produção
permanecem pendentes.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Relatório técnico de desenvolvimento
e validação local.

**Última atualização:** 04/12/2026.
