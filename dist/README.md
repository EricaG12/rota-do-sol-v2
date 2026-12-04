# Rota do Sol 2.0 — Frontend

## 1. Apresentação

O frontend do Rota do Sol 2.0 constitui a camada de apresentação da plataforma digital de turismo do município de Saquarema, no estado do Rio de Janeiro.

Desenvolvido utilizando HTML5, CSS3 e JavaScript, é responsável pela interação entre os usuários e os serviços disponibilizados pela plataforma.

Suas principais responsabilidades são:

- Apresentação das informações turísticas.
- Navegação entre conteúdos.
- Pesquisa e filtragem de informações.
- Apresentação de imagens e galerias.
- Cadastro e autenticação de usuários.
- Gerenciamento da interface de conta.
- Consulta e atualização de dados pessoais.
- Solicitação de acesso comercial.
- Comunicação com o backend.
- Apresentação de mensagens e resultados das operações.
- Personalização das preferências de navegação.

## 2. Evolução para o Rota do Sol 2.0

Em 04/12/2026, foi estabelecida oficialmente a identificação da segunda geração da plataforma: Rota do Sol 2.0.

A atualização representa uma evolução estrutural, tecnológica e funcional do projeto original.

A identidade visual, a finalidade turística e os principais componentes de apresentação foram preservados.

As principais evoluções do frontend incluem:

- Integração operacional com o backend FastAPI.
- Consulta do catálogo turístico integrado ao PostgreSQL.
- Atualização da interface de autenticação.
- Implementação do cadastro funcional.
- Implementação do login funcional.
- Integração com o gerenciamento de sessões.
- Implementação do encerramento de sessão.
- Implementação da consulta de perfil.
- Implementação da edição de dados pessoais.
- Implementação da solicitação de acesso comercial.
- Consulta do estado da solicitação comercial.
- Aprimoramento das mensagens de validação.
- Aprimoramento da organização da interface de conta.

A marca apresentada aos usuários permanece denominada Rota do Sol.

A identificação Rota do Sol 2.0 corresponde à segunda geração tecnológica e funcional do projeto.

O histórico das alterações encontra-se no arquivo [CHANGELOG.md](../CHANGELOG.md).

## 3. Tecnologias utilizadas

| Tecnologia | Finalidade                                      |
| ---------- | ----------------------------------------------- |
| HTML5      | Estruturação das páginas                        |
| CSS3       | Estilização e organização visual                |
| JavaScript | Interatividade e comportamento da interface     |
| Fetch API  | Comunicação HTTP com o backend                  |
| JSON       | Intercâmbio de informações                      |
| FastAPI    | Disponibilização da aplicação e dos serviços    |
| PostgreSQL | Persistência dos dados processados pelo backend |

O frontend operacional utiliza JavaScript nativo, sem depender de um framework de interface para os fluxos principais.

O navegador não estabelece conexão direta com o PostgreSQL.

## 4. Arquitetura do frontend

A camada de apresentação comunica-se com o backend por meio de requisições HTTP.

```text
+----------------------------------+
|            NAVEGADOR             |
+----------------------------------+
                 |
+----------------------------------+
|             FRONTEND             |
|       HTML, CSS e JavaScript     |
+----------------------------------+
                 |
                 | HTTP / JSON
                 |
+----------------------------------+
|              FASTAPI             |
|       Validacao e regras         |
|             de negocio           |
+----------------------------------+
                 |
                 | SQLAlchemy / Psycopg
                 |
+----------------------------------+
|            POSTGRESQL            |
+----------------------------------+
```

O frontend é responsável pela apresentação das informações e pelo envio das solicitações.

O backend é responsável pela validação definitiva dos dados, pela autenticação, pela autorização e pela aplicação das regras de negócio.

O PostgreSQL é responsável pela persistência dos dados operacionais.

## 5. Organização dos arquivos

A estrutura abaixo apresenta os principais arquivos e componentes do frontend.

```text
dist/
├── assets/
├── index.html
├── app.js
├── account.html
├── account.js
├── account.css
├── auth-client.js
├── login-visual.css
├── beaches-data.js
├── beaches.css
├── events-data.js
├── events.css
├── events.js
├── food-data.js
├── food.css
├── food.js
├── stays-data.js
├── stays.css
├── stays.js
├── religious.css
├── religious.js
├── surf-photos.js
├── surf-photos.css
├── preferences-init.js
├── preferences.css
├── preferences.js
├── i18n-en.js
├── portal.js
├── portal-data.json
├── photos.json
├── privacy.html
├── terms.html
└── README.md
```

A estrutura apresentada não inclui individualmente todos os recursos gráficos e componentes auxiliares.

### 5.1. Arquivos principais

| Arquivo          | Responsabilidade                                      |
| ---------------- | ----------------------------------------------------- |
| index.html       | Página principal do portal                            |
| app.js           | Catálogo, pesquisa, filtros e interações              |
| account.html     | Estrutura da interface de conta                       |
| account.js       | Comportamento da interface de conta                   |
| auth-client.js   | Comunicação com os endpoints de autenticação e perfil |
| login-visual.css | Estilização da interface de autenticação              |
| account.css      | Estilos relacionados à interface de conta             |
| portal.js        | Funcionalidades complementares do portal              |
| portal-data.json | Dados complementares do portal                        |
| photos.json      | Informações relacionadas às imagens                   |
| privacy.html     | Política de privacidade                               |
| terms.html       | Termos de utilização                                  |
| assets/          | Imagens, logotipos e recursos gráficos                |

### 5.2. Componentes turísticos

| Componente      | Finalidade                               |
| --------------- | ---------------------------------------- |
| beaches-data.js | Informações relacionadas às praias       |
| events-data.js  | Informações relacionadas aos eventos     |
| events.js       | Apresentação e organização dos eventos   |
| food-data.js    | Informações gastronômicas                |
| food.js         | Interações da área gastronômica          |
| stays-data.js   | Informações de hospedagem                |
| stays.js        | Interações da área de hospedagem         |
| religious.js    | Apresentação do turismo religioso        |
| surf-photos.js  | Recursos relacionados à área do surfista |

### 5.3. Preferências e internacionalização

| Arquivo             | Finalidade                           |
| ------------------- | ------------------------------------ |
| preferences-init.js | Inicialização das preferências       |
| preferences.js      | Gerenciamento das preferências       |
| preferences.css     | Estilos relacionados às preferências |
| i18n-en.js          | Recursos de tradução para inglês     |

## 6. Identidade visual

A versão 2.0 preserva a identidade visual estabelecida durante o desenvolvimento do projeto original.

Os principais elementos incluem:

- Logotipo institucional.
- Paleta de cores.
- Identidade turística.
- Cartões de apresentação.
- Imagens representativas de Saquarema.
- Elementos de navegação.
- Organização das categorias turísticas.
- Temas claro e escuro.

A atualização tecnológica não implica a substituição da identidade visual da plataforma.

## 7. Portal turístico

A página principal disponibiliza informações organizadas em seis categorias.

| Categoria   | Conteúdo                                      |
| ----------- | --------------------------------------------- |
| Praias      | Praias de Saquarema                           |
| Atrativos   | Turismo religioso                             |
| Gastronomia | Restaurantes e estabelecimentos gastronômicos |
| Surfe       | Área do Surfista                              |
| Hospedagem  | Opções de hospedagem                          |
| Eventos     | Agenda e informações sobre eventos            |

### 7.1. Integração com o catálogo

O catálogo principal é consultado por meio do endpoint:

```text
GET /api/contents
```

Os registros são disponibilizados pelo FastAPI e consultados no PostgreSQL.

O carregamento dos seis registros iniciais foi validado no ambiente local.

Parte das informações turísticas detalhadas permanece organizada em arquivos JavaScript e JSON do frontend.

Portanto, a integração do catálogo principal com PostgreSQL não significa que todos os conteúdos turísticos estejam armazenados no banco relacional.

### 7.2. Pesquisa

A interface permite pesquisar informações disponibilizadas pelo catálogo.

A pesquisa facilita a localização de conteúdos de interesse do visitante.

### 7.3. Filtros

A plataforma disponibiliza mecanismos de filtragem por:

- Categoria.
- Localização.

Os mecanismos de pesquisa e filtragem foram verificados manualmente durante a validação local.

### 7.4. Galerias de imagens

As galerias apresentam recursos visuais relacionados aos atrativos e às categorias turísticas.

Os recursos gráficos encontram-se organizados principalmente no diretório `assets/`.

### 7.5. Planejamento de viagem

O portal disponibiliza recursos complementares destinados ao planejamento da experiência turística.

Esses recursos integram a interface existente da plataforma.

## 8. Agenda de eventos

A plataforma apresenta informações relacionadas aos eventos turísticos e culturais do município.

O componente de eventos utiliza dados previamente cadastrados nos arquivos do frontend.

A organização temporal dos eventos considera as datas registradas e o fuso horário aplicável.

### 8.1. Atualização temporal

A classificação dos eventos pode ser atualizada automaticamente conforme a data de referência.

Essa classificação não deve ser confundida com a descoberta automática de novos eventos.

### 8.2. Limitações

A plataforma não possui, na versão operacional atual, um mecanismo validado de descoberta automática de novos eventos em fontes externas.

A inclusão de novos eventos depende da atualização dos dados correspondentes.

A automatização dessa atividade permanece registrada como possibilidade de evolução futura.

## 9. Internacionalização

A plataforma disponibiliza recursos de apresentação nos idiomas:

- Português.
- Inglês.

O usuário pode alternar entre os idiomas disponibilizados pela interface.

Os componentes de internacionalização permanecem preservados na versão 2.0.

A alternância entre os idiomas foi verificada manualmente no portal.

A validação não representa uma auditoria linguística integral de todas as páginas e conteúdos.

## 10. Temas e preferências

A plataforma disponibiliza dois temas visuais:

- Tema claro.
- Tema escuro.

Os componentes de preferências são responsáveis pela inicialização e pelo gerenciamento das configurações de apresentação.

A alternância entre os temas foi validada manualmente.

## 11. Responsividade

A interface foi desenvolvida com o objetivo de permitir a utilização em diferentes dimensões de tela.

Entre os aspectos considerados estão:

- Organização dos cartões.
- Adaptação dos elementos de navegação.
- Distribuição dos conteúdos.
- Apresentação dos formulários.
- Legibilidade das informações.
- Adequação dos elementos interativos.

A responsividade constitui uma característica do projeto.

A validação realizada não representa uma certificação integral de compatibilidade com todos os navegadores, dispositivos e resoluções existentes.

## 12. Interface de autenticação

A interface de autenticação está disponível no endereço:

```text
/account
```

Os principais arquivos utilizados são:

- account.html
- account.js
- auth-client.js
- login-visual.css

A página integra os fluxos de cadastro, login, consulta de conta, edição de perfil, solicitação comercial e encerramento de sessão.

### 12.1. Cadastro

O formulário de cadastro permite informar:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Senha.
- Confirmação de senha.
- Aceitação dos termos aplicáveis.

O frontend realiza verificações iniciais dos campos e encaminha os dados ao backend.

A validação definitiva é realizada pelo FastAPI.

### 12.2. Login

O formulário de autenticação permite informar:

- Nome de usuário ou endereço de e-mail.
- Senha.

As credenciais são encaminhadas ao endpoint operacional de autenticação.

O resultado é apresentado conforme a resposta do backend.

### 12.3. Autenticação externa

A interface preserva o elemento visual relacionado à autenticação pelo Google.

Entretanto, esse recurso permanece desabilitado.

A autenticação externa não integra o fluxo operacional validado do Rota do Sol 2.0.

### 12.4. Encerramento de sessão

O usuário autenticado pode encerrar sua sessão por meio da interface de conta.

A operação solicita ao backend a revogação da sessão correspondente.

O fluxo de logout foi validado manualmente.

## 13. Integração com a API

O arquivo `auth-client.js` centraliza a comunicação do frontend com os endpoints operacionais de autenticação, sessão, perfil e solicitação comercial.

A comunicação utiliza a Fetch API e respostas JSON.

### 13.1. Endpoints utilizados

| Método | Endpoint                   | Finalidade                        |
| ------ | -------------------------- | --------------------------------- |
| GET    | /api/contents              | Consulta do catálogo              |
| GET    | /api/auth/register         | Configuração do cadastro          |
| POST   | /api/auth/register         | Cadastro de usuário               |
| POST   | /api/auth/login            | Autenticação                      |
| POST   | /api/auth/logout           | Encerramento de sessão            |
| GET    | /api/auth/session          | Consulta da sessão                |
| GET    | /api/me                    | Identificação do usuário          |
| GET    | /api/me/permissions        | Consulta de permissões            |
| GET    | /api/me/profile            | Consulta do perfil                |
| PATCH  | /api/me/profile            | Atualização do perfil             |
| GET    | /api/me/commercial-request | Consulta da solicitação comercial |
| POST   | /api/me/commercial-request | Criação da solicitação comercial  |
| GET    | /api/merchant/access       | Verificação do acesso comercial   |

A tabela apresenta os contratos utilizados ou disponibilizados pelos clientes operacionais do frontend.

Nem todos os contratos possuem uma interface de gerenciamento específica nesta versão.

### 13.2. Funções do cliente de autenticação

| Função                  | Finalidade                           |
| ----------------------- | ------------------------------------ |
| registrationConfig      | Consultar a configuração de cadastro |
| registerAccount         | Registrar uma conta                  |
| getSession              | Consultar a sessão ativa             |
| login                   | Autenticar o usuário                 |
| logout                  | Encerrar a sessão                    |
| getProfile              | Consultar a identidade da conta      |
| getPermissions          | Consultar permissões                 |
| getPersonalProfile      | Consultar dados pessoais             |
| updatePersonalProfile   | Atualizar dados pessoais             |
| getCommercialRequest    | Consultar a solicitação comercial    |
| createCommercialRequest | Criar solicitação comercial          |
| getCommercialAccess     | Verificar autorização comercial      |

### 13.3. Tratamento de respostas

O cliente HTTP realiza o processamento das respostas disponibilizadas pelo backend.

Entre suas responsabilidades estão:

- Interpretar respostas JSON.
- Identificar falhas HTTP.
- Apresentar mensagens de erro.
- Processar erros relacionados aos campos.
- Identificar sessões indisponíveis.
- Encaminhar os cabeçalhos de segurança necessários.

### 13.4. Comunicação pela mesma origem

O frontend operacional é disponibilizado pelo servidor FastAPI.

A comunicação utiliza endpoints relativos à origem da aplicação.

Essa organização permite que o navegador acesse a interface e os serviços operacionais pelo mesmo endereço.

O frontend não deve ser executado diretamente pelo protocolo `file://` como substituição ao servidor FastAPI.

## 14. Gerenciamento de sessões

A versão operacional utiliza autenticação baseada em sessões controladas pelo backend.

O identificador da sessão é disponibilizado por meio de um cookie protegido.

### 14.1. Características

- Cookie HttpOnly.
- Cookie Secure.
- Política SameSite.
- Expiração da sessão.
- Revogação controlada pelo backend.
- Consulta da sessão ativa.
- Proteção contra CSRF.

O frontend não precisa acessar diretamente o identificador protegido da sessão.

### 14.2. Consulta da sessão

A interface consulta o endpoint:

```text
GET /api/auth/session
```

A resposta permite identificar a existência de uma sessão ativa e obter as informações necessárias ao funcionamento da interface.

### 14.3. Proteção de operações autenticadas

O cliente operacional utiliza o token CSRF disponibilizado pelo backend nas operações protegidas de escrita.

O token é encaminhado pelo cabeçalho:

```text
X-CSRF-Token
```

A validação definitiva da sessão e das permissões ocorre no backend.

### 14.4. Arquitetura anterior

A versão operacional atual não utiliza SQLite como banco principal.

Também não depende do SDK Supabase ou de tokens Bearer para o fluxo de autenticação validado.

Componentes anteriores podem permanecer preservados para referência técnica.

## 15. Área do turista

A área do turista permite o acesso às funcionalidades pessoais disponibilizadas para usuários autenticados.

### 15.1. Informações da conta

A interface apresenta informações relacionadas à identidade do usuário autenticado.

O papel inicial atribuído às contas cadastradas é `tourist`.

### 15.2. Gerenciamento de dados pessoais

O usuário pode consultar e atualizar:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.

A interface encaminha exclusivamente os campos permitidos pelo contrato operacional.

As validações e verificações de duplicidade são realizadas pelo backend.

### 15.3. Persistência

A alteração do nome completo foi validada de ponta a ponta:

1. Acesso à conta pelo navegador.
2. Alteração do nome.
3. Envio da solicitação ao FastAPI.
4. Processamento pelo backend.
5. Atualização no PostgreSQL.
6. Recarregamento da página.
7. Confirmação da persistência.

Os demais campos possuem cobertura de testes automatizados no backend.

## 16. Solicitação de acesso comercial

A interface de conta disponibiliza uma seção destinada à solicitação de acesso comercial.

O objetivo é permitir que um usuário registrado solicite autorização para utilizar funcionalidades comerciais previstas na plataforma.

### 16.1. Fluxo operacional

1. O usuário realiza a autenticação.
2. Acessa a área da conta.
3. Consulta a seção de acesso comercial.
4. Solicita a autorização comercial.
5. Confirma a operação.
6. O frontend encaminha a solicitação ao backend.
7. O backend registra a solicitação no PostgreSQL.
8. A interface apresenta o estado correspondente.

### 16.2. Estados previstos

| Estado   | Descrição                      |
| -------- | ------------------------------ |
| pending  | Solicitação aguardando análise |
| approved | Solicitação aprovada           |
| rejected | Solicitação rejeitada          |

### 16.3. Validação realizada

O envio da solicitação comercial foi validado pelo navegador.

O estado pendente permaneceu disponível após o recarregamento da página.

A persistência foi confirmada diretamente no PostgreSQL.

### 16.4. Limitações

A criação de uma solicitação não concede acesso comercial automaticamente.

A aprovação e a rejeição por meio de uma interface de moderação permanecem pendentes.

Os estados aprovado e rejeitado possuem tratamento previsto na interface e cobertura controlada no backend, mas não foram validados por um fluxo completo de moderação.

## 17. Módulo do Comerciante

O Módulo do Comerciante integra o planejamento funcional do Rota do Sol 2.0.

Sua finalidade é permitir que estabelecimentos locais sejam representados e divulgados na plataforma mediante autorização comercial.

### 17.1. Funcionalidades previstas

- Consulta da autorização comercial.
- Cadastro de estabelecimentos.
- Atualização de informações comerciais.
- Gerenciamento de imagens.
- Consulta do estado de publicação.
- Envio de estabelecimentos para moderação.
- Acompanhamento das decisões de moderação.

### 17.2. Estado de desenvolvimento

| Componente                               | Situação                |
| ---------------------------------------- | ----------------------- |
| Solicitação de acesso comercial          | Implementada e validada |
| Consulta do estado da solicitação        | Implementada e validada |
| Estrutura de autorização comercial       | Implementada            |
| Estrutura de persistência comercial      | Implementada            |
| Interface completa do comerciante        | Pendente de integração  |
| Cadastro operacional de estabelecimentos | Pendente de integração  |
| Gerenciamento operacional de imagens     | Pendente de integração  |
| Envio de estabelecimentos para moderação | Pendente de integração  |

A existência de estruturas comerciais não representa a conclusão integral do módulo.

## 18. Módulo do Moderador

O Módulo do Moderador constitui uma área planejada para o controle da qualidade e da confiabilidade das informações comerciais disponibilizadas pela plataforma.

Durante o desenvolvimento anterior, foi elaborada uma prévia visual do painel de moderação.

A proposta visual foi aprovada como referência para a continuidade do projeto.

### 18.1. Responsabilidades previstas

- Consultar solicitações comerciais.
- Analisar solicitações pendentes.
- Aprovar ou rejeitar solicitações.
- Consultar estabelecimentos submetidos à moderação.
- Analisar informações comerciais.
- Verificar imagens.
- Registrar justificativas das decisões.
- Acompanhar os estados dos conteúdos analisados.

### 18.2. Componentes existentes

A arquitetura contempla:

- Papel técnico `moderator`.
- Permissões específicas de moderação.
- Estruturas de persistência.
- Estados de aprovação e rejeição.
- Estruturas destinadas ao registro de decisões.
- Prévia visual do painel.

### 18.3. Estado de desenvolvimento

| Componente                             | Situação                   |
| -------------------------------------- | -------------------------- |
| Planejamento funcional                 | Realizado                  |
| Planejamento visual                    | Realizado                  |
| Prévia visual                          | Desenvolvida anteriormente |
| Definição do papel Moderador           | Implementada               |
| Definição das permissões               | Implementada               |
| Estrutura de persistência              | Implementada               |
| Recebimento de solicitações comerciais | Validado                   |
| Integração operacional do painel       | Pendente                   |
| Aprovação de solicitações              | Pendente                   |
| Rejeição de solicitações               | Pendente                   |
| Moderação de estabelecimentos          | Pendente                   |
| Testes de ponta a ponta                | Pendentes                  |

### 18.4. Considerações

O Módulo do Moderador encontra-se parcialmente desenvolvido.

A conclusão depende da integração entre a interface, os endpoints de moderação e as estruturas de persistência da arquitetura FastAPI/PostgreSQL.

A aprovação visual da interface não representa homologação funcional.

## 19. Módulo do Administrador

O Módulo do Administrador integra o planejamento de gerenciamento institucional da plataforma.

Uma prévia visual do painel administrativo foi desenvolvida anteriormente e aprovada como referência visual.

### 19.1. Responsabilidades previstas

- Gerenciamento de usuários.
- Gerenciamento de papéis.
- Controle de permissões.
- Acompanhamento de operações administrativas.
- Consulta de registros de auditoria.
- Supervisão das atividades de moderação.

### 19.2. Estado de desenvolvimento

| Componente                           | Situação                   |
| ------------------------------------ | -------------------------- |
| Planejamento funcional               | Realizado                  |
| Planejamento visual                  | Realizado                  |
| Prévia visual                        | Desenvolvida anteriormente |
| Definição do papel Administrador     | Implementada               |
| Definição das permissões             | Implementada               |
| Estruturas de auditoria              | Implementadas no esquema   |
| Interface administrativa operacional | Pendente                   |
| Gerenciamento de usuários e papéis   | Pendente de integração     |
| Consulta operacional de auditoria    | Pendente                   |
| Testes de ponta a ponta              | Pendentes                  |

O módulo não deve ser apresentado como completamente funcional na arquitetura atual.

## 20. Segurança do frontend

A interface utiliza mecanismos destinados a reduzir a exposição a operações indevidas.

### 20.1. Diretrizes implementadas

- Comunicação com endpoints operacionais.
- Utilização de sessões controladas pelo backend.
- Encaminhamento de tokens CSRF.
- Validação inicial dos campos.
- Tratamento de respostas de erro.
- Restrição de funcionalidades indisponíveis.
- Consulta do estado da autenticação.
- Controle visual dos elementos disponíveis.

### 20.2. Responsabilidade do backend

A ocultação ou desabilitação de um botão não constitui, isoladamente, um mecanismo de autorização.

Todas as operações protegidas devem ser verificadas pelo backend.

O frontend não deve determinar de maneira independente:

- Papéis administrativos.
- Permissões privilegiadas.
- Aprovação comercial.
- Identidade de outros usuários.
- Autorização de operações privadas.

### 20.3. Proteção de informações

O frontend não deve conter:

- Credenciais do PostgreSQL.
- Senhas de usuários.
- Chaves privadas.
- Segredos de produção.
- Identificadores privados de sessão.
- Informações confidenciais desnecessárias.

Os dados pessoais devem ser apresentados exclusivamente conforme as permissões e finalidades aplicáveis.

## 21. Privacidade e termos de utilização

A plataforma disponibiliza páginas destinadas à apresentação das informações de privacidade e das condições de utilização.

| Arquivo      | Finalidade              |
| ------------ | ----------------------- |
| privacy.html | Política de privacidade |
| terms.html   | Termos de utilização    |

O formulário de cadastro contempla o registro de aceitação dos termos aplicáveis.

A versão dos termos utilizada no cadastro é disponibilizada pelo backend.

A existência dessas páginas não representa, isoladamente, conformidade integral com a Lei Geral de Proteção de Dados Pessoais.

### 21.1. Contato institucional

tur.rotadosol@gmail.com

### 21.2. Habilitação pública

A autenticação e o cadastro permanecem desabilitados na configuração padrão.

A habilitação pública depende da conclusão das exigências técnicas, operacionais e de privacidade.

## 22. Execução local

O frontend operacional deve ser executado por meio do servidor FastAPI.

Na raiz do código-fonte, com o ambiente virtual ativado e o PostgreSQL configurado, executar:

```powershell
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

### 22.1. Endereços

| Recurso                 | Endereço                           |
| ----------------------- | ---------------------------------- |
| Portal                  | http://127.0.0.1:8000              |
| Área da conta           | http://127.0.0.1:8000/account      |
| Política de privacidade | http://127.0.0.1:8000/privacy.html |
| Termos de utilização    | http://127.0.0.1:8000/terms.html   |
| Catálogo                | http://127.0.0.1:8000/api/contents |

### 22.2. Demonstração da autenticação

Para demonstrações exclusivamente locais, utilizando dados fictícios, devem ser configuradas as variáveis correspondentes no arquivo `.env`.

```env
AUTH_ENABLED=development
REGISTRATION_ENABLED=development
SITES_DEV_PREVIEW=1
```

Essa configuração não deve ser utilizada como mecanismo de habilitação pública.

As instruções completas de configuração encontram-se no [README principal](../README.md).

## 23. Testes e validação funcional

### 23.1. Validação do portal

| Funcionalidade                   | Resultado |
| -------------------------------- | --------- |
| Carregamento do portal           | Validado  |
| Apresentação das seis categorias | Validado  |
| Carregamento de imagens          | Validado  |
| Pesquisa                         | Validado  |
| Filtros por categoria            | Validado  |
| Filtros por localização          | Validado  |
| Agenda de eventos                | Validado  |
| Informações de rotas             | Validado  |
| Notícias                         | Validado  |
| Galerias                         | Validado  |
| Planejamento de viagem           | Validado  |
| Alternância de idiomas           | Validado  |
| Alternância de temas             | Validado  |
| Política de privacidade          | Validado  |
| Termos de utilização             | Validado  |

Os resultados correspondem à verificação funcional manual realizada no ambiente local.

### 23.2. Validação da área de conta

| Funcionalidade                  | Resultado |
| ------------------------------- | --------- |
| Acesso à página de conta        | Validado  |
| Cadastro de usuário             | Validado  |
| Login                           | Validado  |
| Persistência da sessão          | Validado  |
| Navegação de retorno ao portal  | Validado  |
| Logout                          | Validado  |
| Consulta de dados pessoais      | Validado  |
| Alteração do nome completo      | Validado  |
| Persistência da alteração       | Validado  |
| Solicitação de acesso comercial | Validado  |
| Consulta do estado pendente     | Validado  |

Os testes manuais utilizaram dados fictícios.

### 23.3. Testes automatizados

O projeto preserva testes JavaScript no diretório `frontend-tests/`.

A compatibilidade desses testes com os contratos atualizados da versão 2.0 deverá ser revisada.

A suíte automatizada Python apresentou o seguinte resultado consolidado em 04/12/2026:

```text
214 passed, 44 skipped, 5 warnings in 22.14s
```

| Indicador        | Resultado |
| ---------------- | --------: |
| Testes coletados |       258 |
| Testes aprovados |       214 |
| Testes com falha |         0 |
| Testes ignorados |        44 |
| Avisos           |         5 |

Esses resultados referem-se à suíte Python e não devem ser apresentados como 214 testes automatizados de interface.

### 23.4. Limitações da validação

A validação realizada não representa:

- Cobertura integral de todos os navegadores.
- Certificação completa de acessibilidade.
- Auditoria independente de segurança.
- Homologação integral dos módulos administrativos.
- Validação completa em ambiente de produção.

## 24. Estado atual do frontend

Última atualização: 04/12/2026.

| Componente                       | Situação                  |
| -------------------------------- | ------------------------- |
| Identidade visual                | Preservada                |
| Portal turístico                 | Funcional                 |
| Catálogo integrado ao backend    | Validado                  |
| Pesquisa e filtros               | Validados                 |
| Galerias de imagens              | Validadas                 |
| Agenda de eventos                | Funcional                 |
| Português e inglês               | Validados manualmente     |
| Temas claro e escuro             | Validados manualmente     |
| Interface de cadastro            | Funcional                 |
| Interface de login               | Funcional                 |
| Gerenciamento de sessão          | Validado localmente       |
| Interface de perfil              | Funcional                 |
| Atualização do nome              | Validada de ponta a ponta |
| Solicitação comercial            | Validada de ponta a ponta |
| Módulo do Comerciante            | Parcialmente desenvolvido |
| Módulo do Moderador              | Parcialmente desenvolvido |
| Módulo do Administrador          | Parcialmente desenvolvido |
| Autenticação externa             | Desabilitada              |
| Descoberta automática de eventos | Não implementada          |
| Hospedagem independente          | Pendente                  |
| Habilitação pública de contas    | Pendente                  |

## 25. Consolidação do MVP

A expansão funcional do MVP foi encerrada para priorizar a consolidação técnica e a entrega acadêmica do Rota do Sol 2.0.

As atividades restantes incluem:

- Atualização da documentação.
- Preservação da identidade visual.
- Revisão dos arquivos destinados à publicação.
- Validação final do ambiente local.
- Publicação do código-fonte no GitHub.
- Preparação da hospedagem independente.
- Validação do ambiente hospedado.
- Coleta de feedback de usuários reais.
- Preparação da apresentação acadêmica.

Os módulos parcialmente desenvolvidos permanecem registrados como possibilidades de continuidade e evolução do projeto.

## 26. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Documentação do backend](../backend/README.md)
- Histórico do projeto (arquivado separadamente)
- [Documentação de autenticação](../docs/AUTENTICACAO.md)
- [Guia de desenvolvimento local](../docs/DESENVOLVIMENTO_LOCAL.md)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 27. Informações acadêmicas

**Projeto:** Rota do Sol 2.0 — Plataforma Digital de Turismo.

**Componente:** Frontend.

**Instituição:** Universidade de Vassouras.

**Disciplina:** Projeto de Extensão Integrador V (PEI V).

**Município atendido:** Saquarema — RJ.

**Ano:** 2026.

**Versão:** 2.0.

**Tecnologias:** HTML5, CSS3 e JavaScript.

**Integração operacional:** Python, FastAPI e PostgreSQL.

**Situação:** Frontend funcional integrado ao backend e validado nos principais fluxos em ambiente local.

---

Rota do Sol 2.0 — Tecnologia aplicada à valorização do turismo e ao desenvolvimento local.
