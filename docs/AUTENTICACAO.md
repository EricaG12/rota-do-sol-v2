
# Autenticação — Rota do Sol 2.0

## 1. Apresentação

O sistema de autenticação do Rota do Sol 2.0
é responsável pelo cadastro de usuários,
validação de credenciais, gerenciamento de sessões,
identificação de contas e controle de permissões.

A implementação utiliza uma arquitetura integrada
entre frontend, backend e banco de dados PostgreSQL.

As operações de autenticação foram implementadas
e validadas em ambiente local, utilizando persistência
real de dados.

## 2. Evolução tecnológica

A segunda geração do Rota do Sol consolidou
uma arquitetura própria de autenticação.

A implementação operacional atual não depende
de provedores externos de identidade.

| Componente | Tecnologia |
|---|---|
| Backend | Python |
| Framework | FastAPI |
| Banco de dados | PostgreSQL |
| ORM | SQLAlchemy |
| Migrações | Alembic |
| Driver PostgreSQL | Psycopg |
| Proteção de senhas | Argon2id |
| Gerenciamento de sessões | Cookies e persistência no banco |
| Proteção contra CSRF | Token de segurança |
| Frontend | HTML, CSS e JavaScript |
| Testes | Pytest |

Integrações externas anteriormente planejadas
não constituem dependências da autenticação atual.

## 3. Arquitetura da autenticação

O sistema utiliza comunicação de mesma origem
entre frontend e backend.

Fluxo simplificado:

    Usuário
       |
       v
    Interface de autenticação
       |
       v
    Cliente HTTP JavaScript
       |
       v
    API FastAPI
       |
       v
    Validação e segurança
       |
       v
    SQLAlchemy
       |
       v
    PostgreSQL

A validação definitiva das operações ocorre
no backend.

A interface não possui autoridade para conceder
permissões ou alterar privilégios administrativos.

## 4. Organização dos arquivos

### 4.1. Backend

    backend/app/
    |-- auth_routes.py
    |-- auth_service.py
    |-- auth_security.py
    |-- auth_validation.py
    |-- profile_routes.py
    |-- profile_service.py
    |-- operational_models.py
    |-- database.py
    |-- config.py
    |-- main.py

### 4.2. Frontend

    dist/
    |-- account.html
    |-- account.js
    |-- auth-client.js
    |-- login-visual.css
    |-- preferences-init.js
    |-- privacy.html
    |-- terms.html

### 4.3. Testes

    backend/tests/
    |-- test_auth_operational.py
    |-- test_auth_reset.py
    |-- test_profile_operational.py

## 5. Responsabilidades dos componentes

| Arquivo | Responsabilidade |
|---|---|
| auth_routes.py | Endpoints e controles de acesso |
| auth_service.py | Operações de autenticação e sessões |
| auth_security.py | Segurança, permissões e proteção de credenciais |
| auth_validation.py | Validação de cadastro e perfil |
| profile_routes.py | Endpoints de perfil e acesso comercial |
| profile_service.py | Operações de perfil e solicitação comercial |
| operational_models.py | Modelagem das entidades operacionais |
| database.py | Conexões e sessões do banco |
| config.py | Configurações do ambiente |
| account.html | Interface da conta |
| account.js | Comportamento da interface |
| auth-client.js | Comunicação com a API |
| login-visual.css | Identidade visual da autenticação |

## 6. Perfis de acesso

O sistema diferencia visitantes anônimos
de usuários autenticados.

| Perfil | Identificador | Situação |
|---|---|---|
| Visitante | Anônimo | Operacional |
| Turista | tourist | Operacional |
| Comerciante | Habilitação comercial | Parcialmente operacional |
| Moderador | moderator | Parcialmente implementado |
| Administrador | admin | Parcialmente implementado |

O acesso comercial não constitui um papel
independente no banco de dados.

Uma conta pode possuir habilitação comercial
mediante aprovação de sua solicitação,
independentemente da classificação de papel.

O cadastro público cria exclusivamente
contas com o papel tourist.

O usuário não pode atribuir a si próprio
privilégios administrativos.

## 7. Cadastro de usuários

O formulário de cadastro solicita:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Senha.
- Confirmação da senha.
- Aceite dos termos apresentados.

O backend valida os dados recebidos antes
de realizar a persistência.

### 7.1. Regras de validação

| Campo | Regra |
|---|---|
| Nome completo | Entre 2 e 120 caracteres |
| Nome de usuário | Entre 3 e 32 caracteres |
| E-mail | Formato válido e limite de 254 caracteres |
| Senha | Entre 15 e 128 caracteres |
| Confirmação | Deve corresponder à senha |
| Aceite | Obrigatório |
| Versão dos termos | Deve corresponder à versão exigida pela API |

Os limites de comprimento são verificados
conforme os critérios implementados no backend,
incluindo a contagem de unidades UTF-16.

O nome de usuário aceita letras, números
e sublinhado, sendo normalizado para minúsculas.

O nome de usuário e o endereço de e-mail
possuem restrições de unicidade.

### 7.2. Fluxo de cadastro

1. O usuário acessa a página de conta.
2. Seleciona a opção de cadastro.
3. Preenche os dados obrigatórios.
4. Confirma o aceite dos termos.
5. O frontend envia a solicitação à API.
6. O backend valida os dados.
7. A senha é protegida por Argon2id.
8. O registro é persistido no PostgreSQL.
9. A API retorna a confirmação do cadastro.
10. O usuário pode realizar o login.

O cadastro não cria automaticamente
uma sessão autenticada.

## 8. Login

A autenticação permite utilizar:

- Nome de usuário e senha.
- Endereço de e-mail e senha.

O backend consulta a conta correspondente
e verifica a senha informada.

Em caso de sucesso, uma sessão autenticada
é criada e persistida no banco de dados.

Em caso de credenciais inválidas,
o sistema retorna uma mensagem genérica,
evitando indicar diretamente qual informação
está incorreta.

## 9. Proteção das senhas

As senhas são protegidas utilizando Argon2id.

A configuração operacional utiliza:

| Parâmetro | Valor |
|---|---:|
| Custo de tempo | 2 |
| Custo de memória | 19.456 KiB |
| Paralelismo | 1 |
| Comprimento do hash | 32 bytes |
| Comprimento do salt | 16 bytes |

As senhas não devem ser armazenadas
em texto simples.

O hash da senha não é disponibilizado
nas respostas públicas da API.

A validação das credenciais ocorre
exclusivamente no backend.

## 10. Gerenciamento de sessões

As sessões são representadas por tokens
aleatórios associados às contas autenticadas.

O banco de dados armazena o hash do token,
utilizando SHA-256, em vez do token original.

Cada sessão possui:

- Identificação da conta.
- Hash do token.
- Data de criação.
- Data de expiração.
- Data de revogação, quando aplicável.

O período configurado para a sessão
é de sete dias, equivalente a 604.800 segundos.

Sessões expiradas ou revogadas não devem
autorizar operações autenticadas.

## 11. Cookie de autenticação

O cookie operacional utiliza o identificador:

    __Host-rota_session

| Propriedade | Configuração |
|---|---|
| HttpOnly | Ativado |
| Secure | Ativado |
| SameSite | Lax |
| Path | / |
| Max-Age | 604800 segundos |

O atributo HttpOnly restringe o acesso direto
ao cookie por JavaScript.

O atributo Secure estabelece a proteção
de transporte esperada para a sessão.

A exceção de desenvolvimento local
é controlada pelo backend e não deve
ser utilizada como configuração pública.

A autenticação foi validada em navegador
no endereço local da aplicação.

## 12. Proteção contra CSRF

Operações autenticadas de alteração de estado
exigem controles adicionais de segurança.

A implementação contempla:

- Validação da sessão.
- Verificação da origem da requisição.
- Verificação de contexto cross-site.
- Validação do token CSRF.
- Verificação das permissões aplicáveis.

O cliente envia o token CSRF pelo cabeçalho:

    X-CSRF-Token

O token é obtido por meio da consulta
à sessão autenticada.

A ausência ou invalidade dos controles
de segurança impede a operação protegida.

## 13. Controle de tentativas

O sistema possui mecanismos de limitação
de tentativas de cadastro e login.

### 13.1. Cadastro

Janela de controle: 15 minutos.

| Limite | Quantidade |
|---|---:|
| Global | 100 |
| Por endereço IP | 5 |

### 13.2. Login

Janela de controle: 15 minutos.

| Limite | Quantidade |
|---|---:|
| Global | 300 |
| Por endereço IP | 20 |
| Por identificador | 10 |

Esses mecanismos reduzem a exposição
a tentativas automatizadas de autenticação.

Não representam proteção absoluta
contra todos os tipos de ataque.

## 14. Logout

O encerramento da sessão contempla:

1. Identificação da sessão autenticada.
2. Validação dos controles de segurança.
3. Revogação da sessão no banco.
4. Remoção do cookie de autenticação.
5. Retorno ao portal.

O logout não consiste apenas em alterar
a apresentação visual da interface.

A revogação possui efeito na autorização
real das operações protegidas.

## 15. Endpoints de autenticação

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/auth/register | Consultar disponibilidade do cadastro |
| POST | /api/auth/register | Criar conta |
| POST | /api/auth/login | Autenticar usuário |
| POST | /api/auth/logout | Encerrar sessão |
| GET | /api/auth/session | Consultar sessão |
| GET | /api/me | Consultar identidade |
| GET | /api/me/permissions | Consultar permissões |

## 16. Endpoints de perfil e acesso comercial

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/me/profile | Consultar perfil pessoal |
| PATCH | /api/me/profile | Atualizar perfil pessoal |
| GET | /api/me/commercial-request | Consultar solicitação comercial |
| POST | /api/me/commercial-request | Criar solicitação comercial |
| GET | /api/merchant/access | Verificar habilitação comercial |

Os endpoints protegidos exigem
uma sessão válida.

As operações de escrita exigem
os controles adicionais de segurança.

## 17. Códigos de resposta HTTP

| Código | Significado |
|---|---|
| 200 | Operação realizada |
| 201 | Registro criado |
| 401 | Autenticação ausente ou inválida |
| 403 | Operação não autorizada |
| 405 | Método HTTP não permitido |
| 409 | Conflito de dados ou solicitação existente |
| 410 | Recurso desativado |
| 413 | Corpo da requisição acima do limite |
| 415 | Formato de conteúdo não aceito |
| 422 | Dados inválidos |
| 429 | Limite de tentativas atingido |
| 503 | Serviço indisponível ou funcionalidade bloqueada |

A aplicação utiliza os códigos conforme
a natureza da operação e da validação realizada.

## 18. Gerenciamento do perfil pessoal

O usuário autenticado pode consultar
e atualizar seus próprios dados.

Campos disponíveis para edição:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.

O backend rejeita campos não autorizados,
incluindo tentativas de alteração de:

- Identificador da conta.
- Papel administrativo.
- Hash da senha.
- Estado da solicitação comercial.
- Permissões.

A atualização de nome de usuário e e-mail
respeita as restrições de unicidade.

A alteração do nome completo foi validada
manualmente pela interface e confirmada
diretamente no PostgreSQL.

Os demais campos foram contemplados
pelos testes automatizados.

A confirmação de titularidade do e-mail
por serviço externo ainda não foi implementada.

## 19. Solicitação de acesso comercial

O usuário autenticado pode solicitar
habilitação comercial utilizando a mesma conta.

Estados previstos:

| Estado | Significado |
|---|---|
| pending | Aguardando análise |
| approved | Solicitação aprovada |
| rejected | Solicitação rejeitada |

A criação da solicitação gera um registro
identificado e associado à conta.

O sistema impede a criação de solicitações
duplicadas para a mesma conta.

O envio da solicitação não concede
automaticamente privilégios comerciais.

A criação e persistência de uma solicitação
pendente foram validadas pela interface
e por consulta ao PostgreSQL.

O fluxo administrativo de aprovação
e rejeição ainda não foi concluído
na arquitetura atual.

## 20. Controle de permissões

O backend centraliza a determinação
das permissões das contas.

| Permissão | Finalidade |
|---|---|
| profile_read | Consultar perfil |
| profile_update | Atualizar perfil |
| commercial_request | Solicitar acesso comercial |
| commercial_access | Utilizar habilitação comercial aprovada |
| commercial_requests_review | Analisar solicitações comerciais |
| establishments_review | Analisar estabelecimentos |
| roles_manage | Gerenciar papéis |
| administrative_audit_read | Consultar auditoria administrativa |

A existência de uma permissão definida
não significa que todos os endpoints
correspondentes estejam implementados.

As permissões de moderação e administração
constituem parte da estrutura preparada
para continuidade do desenvolvimento.

## 21. Persistência no PostgreSQL

As principais tabelas operacionais
relacionadas à autenticação são:

| Tabela | Responsabilidade |
|---|---|
| rota_registered_users | Contas, credenciais protegidas e dados pessoais |
| rota_sessions | Sessões autenticadas |
| rota_auth_limits | Limites de autenticação |
| rota_registration_limits | Limites de cadastro |

A estrutura também contempla tabelas
relacionadas a estabelecimentos,
imagens, eventos e auditoria administrativa.

O esquema é controlado por migrações Alembic.

A revisão validada localmente é:

    0004_operational_schema

As tabelas de implementações anteriores
foram preservadas quando integrantes
do esquema de migração.

Não devem ser confundidas com as tabelas
utilizadas pelo fluxo operacional atual.

## 22. Configuração do ambiente

O arquivo .env concentra as configurações
locais da aplicação.

Exemplo sem credenciais reais:

    AUTH_PROVIDER=local

    DATABASE_URL=postgresql+psycopg://rota_app:SENHA_APP@127.0.0.1:5432/rota_do_sol

    TEST_DATABASE_URL=postgresql+psycopg://rota_test:SENHA_TEST@127.0.0.1:5432/rota_do_sol_test

    APP_URL=http://127.0.0.1:8000

    PRIVACY_READY=0
    PRIVACY_CONTROLLER=
    PRIVACY_CONTACT=tur.rotadosol@gmail.com

    AUTH_ENABLED=0
    REGISTRATION_ENABLED=0
    SITES_DEV_PREVIEW=0

As senhas utilizadas nas conexões
devem permanecer privadas.

Caracteres reservados presentes nas senhas
devem ser codificados adequadamente na URL.

O arquivo .env não deve ser versionado
nem publicado em repositórios.

## 23. Habilitação para desenvolvimento local

Para validações controladas em ambiente local,
a aplicação permite utilizar:

    AUTH_ENABLED=development
    REGISTRATION_ENABLED=development
    SITES_DEV_PREVIEW=1

Essa configuração é destinada exclusivamente
ao desenvolvimento em endereço de loopback.

Não representa autorização para disponibilizar
cadastro ou autenticação ao público.

A configuração pública exige revisão
das condições de segurança, infraestrutura
e privacidade.

## 24. Execução local

Com o ambiente virtual configurado
e as dependências instaladas, execute
na raiz do projeto:

    python -m alembic upgrade head

Para inicializar o catálogo turístico:

    python -m backend.scripts.bootstrap

Para iniciar a aplicação:

    python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

Endereços locais:

- Portal: http://127.0.0.1:8000
- Conta: http://127.0.0.1:8000/account
- Documentação da API: http://127.0.0.1:8000/docs
- Saúde da aplicação: http://127.0.0.1:8000/api/health

O frontend e a API devem ser executados
de maneira integrada.

Não utilize um servidor exclusivamente
estático para validar a autenticação.

## 25. Autenticação externa

A interface preserva a apresentação visual
da opção de autenticação com Google.

Entretanto, essa opção permanece desabilitada.

As seguintes funcionalidades não integram
o fluxo operacional atual:

- Google OAuth.
- Autenticação por provedores externos.
- Recuperação de senha por e-mail.
- Confirmação de endereço de e-mail.
- Autenticação multifator.

Essas funcionalidades poderão ser consideradas
em futuras etapas de desenvolvimento.

## 26. Privacidade e proteção de dados

O sistema contempla controles técnicos
relacionados à proteção dos dados pessoais.

Entre eles:

- Proteção das credenciais.
- Controle de sessões.
- Restrição de acesso aos dados pessoais.
- Validação de permissões.
- Minimização dos dados retornados.
- Proteção contra alterações não autorizadas.
- Registro do aceite dos termos.
- Bloqueios condicionados à configuração de privacidade.

O canal de contato definido para o projeto é:

    tur.rotadosol@gmail.com

A existência desses mecanismos não representa,
isoladamente, conformidade integral com a LGPD.

A disponibilização pública da autenticação
depende da validação das condições legais,
operacionais e técnicas aplicáveis.

## 27. Testes automatizados

Os testes utilizam PostgreSQL real
em ambiente dedicado.

Banco operacional:

    rota_do_sol

Banco de testes:

    rota_do_sol_test

A separação dos bancos reduz o risco
de alterações indevidas nos dados operacionais
durante a execução dos testes.

Comando de execução:

    python -m pytest -q -rs --tb=short

Resultado consolidado em 04/12/2026:

| Indicador | Resultado |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Tempo de execução | 22,14 segundos |

Esses resultados correspondem à suíte
geral do backend.

Os 46 testes específicos de perfil
e acesso comercial estão incluídos
nos 214 testes aprovados.

Os testes ignorados não são considerados
testes aprovados.

## 28. Cobertura funcional dos testes

Os testes operacionais contemplam,
entre outros cenários:

- Cadastro válido.
- Validação dos campos.
- Credenciais inválidas.
- Autenticação válida.
- Criação de sessões.
- Expiração de sessões.
- Revogação de sessões.
- Logout.
- Restrições de acesso.
- Proteção contra CSRF.
- Consulta de perfil.
- Atualização de perfil.
- Restrições de unicidade.
- Solicitação comercial.
- Prevenção de solicitações duplicadas.
- Solicitações concorrentes.
- Isolamento entre contas.
- Bloqueios de privacidade.
- Métodos HTTP não autorizados.

A aprovação da suíte não constitui
uma auditoria completa de segurança.

## 29. Validação manual integrada

Foram realizadas verificações manuais
em navegador, utilizando a aplicação
conectada ao PostgreSQL local.

| Funcionalidade | Resultado |
|---|---|
| Abertura da página de conta | Validada |
| Cadastro de usuário | Validado |
| Login | Validado |
| Identificação da conta | Validada |
| Persistência da sessão | Validada |
| Navegação autenticada | Validada |
| Logout | Validado |
| Atualização do nome completo | Validada |
| Solicitação comercial | Validada |
| Persistência da solicitação | Validada |
| Consulta dos registros no PostgreSQL | Validada |

As verificações utilizaram contas fictícias
destinadas ao desenvolvimento.

## 30. Módulo de Moderação

A arquitetura contempla o papel moderator
e as permissões relacionadas à análise
de solicitações comerciais e estabelecimentos.

A estrutura de banco de dados e autorização
foi preparada para essas operações.

Entretanto, permanecem pendentes:

- Painel operacional de moderação.
- Fila de solicitações comerciais.
- Aprovação e rejeição pela interface.
- Moderação de estabelecimentos.
- Validação integrada das decisões.
- Homologação funcional do módulo.

Consulte a documentação específica:

[Modulo de Moderação](MODULO_MODERACAO.md).

## 31. Módulo de Administração

A arquitetura contempla o papel admin
e permissões relacionadas ao gerenciamento
de papéis e auditoria administrativa.

A conclusão do módulo depende da implementação
e validação das operações administrativas
na arquitetura atual.

Não existe autorização para promoção
administrativa por meio do cadastro público.

A criação do primeiro administrador operacional
deverá utilizar um procedimento seguro,
documentado e devidamente autorizado.

## 32. Limitações e pendências

Permanecem pendentes:

- Conclusão do gerenciamento comercial.
- Conclusão do módulo de moderação.
- Conclusão do módulo de administração.
- Recuperação de senha.
- Confirmação de e-mail.
- Autenticação externa.
- Revisão das configurações de produção.
- Revisão jurídica e operacional.
- Publicação em hospedagem independente.
- Validação de segurança no ambiente publicado.

A configuração atual restringe as conexões
do PostgreSQL e a origem da aplicação
ao ambiente local.

A migração para hospedagem externa exige
adequação controlada dessas configurações.

## 33. Situação consolidada

| Componente | Situação |
|---|---|
| Cadastro local | Operacional |
| Login local | Operacional |
| Sessões persistentes | Operacional |
| Logout | Operacional |
| Proteção de senhas | Implementada |
| Proteção CSRF | Implementada |
| Controle de tentativas | Implementado |
| Perfil pessoal | Operacional |
| Solicitação comercial | Operacional |
| Aprovação comercial | Pendente |
| Gerenciamento comercial | Parcial |
| Moderação | Parcial |
| Administração | Parcial |
| Google OAuth | Desabilitado |
| Recuperação de senha | Pendente |
| Confirmação de e-mail | Pendente |
| PostgreSQL local | Validado |
| Testes automatizados | Executados |
| Publicação independente | Pendente |

## 34. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- Documentação histórica (arquivado separadamente)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 35. Considerações finais

A autenticação do Rota do Sol 2.0 representa
uma evolução da arquitetura do projeto,
estabelecendo comunicação integrada
entre interface, backend e banco de dados.

Os mecanismos de cadastro, login,
sessões, perfil e solicitação comercial
foram implementados e validados localmente.

A arquitetura estabelece uma base
para continuidade dos módulos comerciais,
de moderação e administração.

A disponibilização pública deverá respeitar
as condições de segurança, privacidade
e infraestrutura necessárias.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Documentação técnica.

**Última atualização:** 04/12/2026.
