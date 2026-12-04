
# Defesa Técnica — Rota do Sol 2.0

## 1. Apresentação

Este documento reúne perguntas e respostas técnicas
destinadas à preparação dos integrantes do projeto
para a apresentação acadêmica do Rota do Sol 2.0.

As respostas consideram a arquitetura operacional,
as funcionalidades implementadas, os resultados
dos testes e as limitações atuais do projeto.

O objetivo é permitir que os integrantes compreendam
e expliquem as decisões técnicas adotadas,
sem apresentar funcionalidades pendentes
como concluídas.

## 2. Perguntas sobre o projeto

### 01. O que é o Rota do Sol?

É uma plataforma digital de turismo destinada
à divulgação de informações turísticas,
atrativos, praias, eventos, gastronomia
e hospedagens do município de Saquarema.

A plataforma também contempla funcionalidades
de cadastro, autenticação, perfil pessoal
e solicitação de acesso comercial.

### 02. Por que o projeto passou a ser chamado Rota do Sol 2.0?

Porque passou por uma evolução significativa
em sua arquitetura, incluindo a consolidação
do backend Python, integração com PostgreSQL,
autenticação própria, gerenciamento de sessões
e ampliação dos testes automatizados.

A identidade visual e os principais recursos
turísticos foram preservados.

### 03. O projeto é realmente Full Stack?

Sim.

Possui frontend, backend e banco de dados
integrados por meio de requisições HTTP.

As operações de cadastro, login, perfil
e solicitação comercial utilizam persistência
real no PostgreSQL.

### 04. Qual é a arquitetura utilizada?

O frontend utiliza HTML, CSS e JavaScript.

O backend utiliza Python e FastAPI.

A comunicação com o PostgreSQL é realizada
por SQLAlchemy e Psycopg.

O Alembic controla as migrações do banco.

## 3. Perguntas sobre tecnologias

### 05. Por que utilizar Python?

Python oferece legibilidade, organização modular,
disponibilidade de bibliotecas e facilidade
de integração com bancos de dados e ferramentas
de testes automatizados.

### 06. Por que utilizar FastAPI?

Porque permite desenvolver APIs organizadas,
com validação de dados, documentação OpenAPI
e integração com ferramentas de persistência
e testes.

### 07. O que é uma API?

É uma interface que permite a comunicação
entre diferentes componentes de software.

No projeto, a API recebe as solicitações
do frontend, executa as regras de negócio
e retorna os resultados.

### 08. O que é uma API REST?

É uma interface que segue princípios
arquiteturais de comunicação entre sistemas,
utilizando recursos identificados por URLs
e operações HTTP.

O projeto utiliza contratos HTTP organizados
por recursos e responsabilidades.

### 09. O que é JSON?

É um formato textual utilizado para representar
e transportar dados estruturados.

O frontend e o backend utilizam JSON
nas principais operações da API.

### 10. Por que utilizar HTML, CSS e JavaScript?

HTML estrutura as páginas.

CSS define a apresentação visual.

JavaScript controla as interações,
atualiza a interface e realiza requisições
ao backend.

## 4. Perguntas sobre integração

### 11. Como o frontend se comunica com o backend?

Por meio de requisições HTTP realizadas
com a função fetch do JavaScript.

O arquivo auth-client.js centraliza
as principais operações de autenticação
e gerenciamento de conta.

### 12. O que acontece quando o usuário envia um formulário?

O JavaScript captura os dados,
realiza a requisição HTTP e aguarda
a resposta do backend.

O FastAPI valida a solicitação,
executa as regras de negócio,
consulta ou altera o PostgreSQL
e retorna uma resposta.

A interface apresenta o resultado recebido.

### 13. O frontend acessa diretamente o PostgreSQL?

Não.

O frontend se comunica exclusivamente
com a API para realizar operações
que dependem do banco.

As credenciais do PostgreSQL permanecem
no ambiente do backend.

### 14. Por que frontend e backend utilizam a mesma origem?

Para simplificar a integração,
o gerenciamento dos cookies
e os controles de origem.

O FastAPI disponibiliza tanto a API
quanto os arquivos do frontend.

### 15. O que acontece se o backend estiver indisponível?

As operações que dependem da API
não poderão ser concluídas normalmente.

A interface de conta apresenta mensagens
de erro quando as requisições falham.

Alguns recursos turísticos estáticos
podem continuar disponíveis no navegador,
conforme o comportamento de cada módulo.

## 5. Perguntas sobre banco de dados

### 16. Qual banco de dados o projeto utiliza?

PostgreSQL.

A versão utilizada na validação local
foi PostgreSQL 17.9.

### 17. Por que PostgreSQL em vez de SQLite?

SQLite foi utilizado temporariamente
em uma etapa anterior.

PostgreSQL foi escolhido para a arquitetura
definitiva por oferecer recursos adequados
de integridade referencial, concorrência,
transações e gerenciamento de permissões.

### 18. O PostgreSQL realmente está funcionando?

Sim.

Foram realizadas conexões reais,
criação de bancos, aplicação de migrações,
consultas SQL e operações persistentes
por meio da aplicação.

### 19. O que é SQLAlchemy?

É uma biblioteca Python utilizada
para comunicação com bancos de dados.

Permite organizar modelos, consultas,
conexões e transações.

### 20. O que é um ORM?

Object-Relational Mapping é uma técnica
que permite representar estruturas
de bancos relacionais por meio de objetos
e modelos de programação.

O SQLAlchemy oferece recursos de ORM
e construção de consultas SQL.

### 21. O que é Psycopg?

É o driver utilizado para estabelecer
a comunicação entre Python e PostgreSQL.

### 22. O que é Alembic?

É uma ferramenta de gerenciamento
de migrações de banco de dados.

Permite versionar alterações estruturais,
como criação de tabelas, índices
e restrições.

### 23. Qual é a migração atual?

A revisão validada é:

    0004_operational_schema

Ela corresponde à revisão mais recente
do esquema local utilizado pelo projeto.

### 24. Quantas tabelas existem no banco?

O ambiente validado possui 15 tabelas.

Elas incluem estruturas operacionais,
estruturas históricas preservadas,
controle de migrações e componentes
preparados para funcionalidades futuras.

### 25. Onde os usuários são armazenados?

Na tabela:

    rota_registered_users

Ela armazena informações de identificação,
credenciais protegidas, papel da conta,
aceite dos termos e solicitação comercial.

### 26. Onde as sessões são armazenadas?

Na tabela:

    rota_sessions

Ela armazena o hash do token de sessão,
a identificação do usuário,
a data de criação, expiração
e eventual revogação.

### 27. Todo o conteúdo turístico está no banco?

Não.

O catálogo principal possui seis registros
persistidos no PostgreSQL.

Parte dos conteúdos turísticos detalhados
permanece organizada em arquivos
JavaScript e JSON.

### 28. Como evitar registros duplicados?

Por meio de validações no backend,
restrições de unicidade no PostgreSQL
e tratamento de conflitos.

O nome de usuário e o e-mail,
por exemplo, possuem restrições
de unicidade.

### 29. Por que existem dois bancos de dados?

Para separar os dados operacionais
dos dados utilizados pelos testes.

Banco operacional:

    rota_do_sol

Banco de testes:

    rota_do_sol_test

Cada banco possui um usuário próprio
e permissões de conexão separadas.

Essa estrutura reduz o risco de alterações
indevidas nos dados operacionais.

## 6. Perguntas sobre autenticação

### 30. Qual é a diferença entre autenticação e autorização?

Autenticação verifica a identidade
do usuário.

Autorização determina quais operações
esse usuário pode realizar.

Um usuário autenticado não possui
automaticamente todas as permissões.

### 31. Quem valida a senha?

O backend FastAPI, por meio dos serviços
de autenticação e da biblioteca Argon2.

A senha informada é verificada
em relação ao hash armazenado
no PostgreSQL.

### 32. O sistema depende do Supabase Auth?

Não.

A autenticação operacional atual
é própria e utiliza FastAPI
e PostgreSQL.

Integrações externas anteriores
não constituem dependências
do fluxo atual.

### 33. Como funciona o cadastro?

O usuário informa nome completo,
nome de usuário, e-mail, senha,
confirmação e aceite dos termos.

O backend valida os dados,
verifica conflitos de unicidade,
protege a senha e cria a conta
no PostgreSQL.

### 34. Quais são os requisitos da senha?

O backend exige comprimento
entre 15 e 128 unidades UTF-16.

A confirmação deve corresponder
à senha informada.

O sistema não exige uma combinação
específica de letras, números e símbolos.

### 35. O usuário pode escolher ser administrador?

Não.

O cadastro cria exclusivamente
contas com o papel tourist.

Campos privilegiados não podem
ser definidos pelo usuário.

### 36. Como funciona o login?

O usuário informa seu nome de usuário
ou endereço de e-mail e sua senha.

O backend localiza a conta,
verifica a credencial e,
quando válida, cria uma sessão.

### 37. O cadastro realiza login automaticamente?

Não.

O cadastro cria a conta.

A autenticação ocorre posteriormente,
por meio da operação de login.

### 38. O que acontece se a senha estiver incorreta?

O backend rejeita a autenticação
e retorna uma resposta HTTP 401.

A mensagem é genérica para evitar
revelar diretamente qual credencial
está incorreta.

### 39. O sistema confirma a propriedade do e-mail?

Não.

O formato e a unicidade do e-mail
são verificados.

A confirmação de titularidade por envio
de mensagens ainda não foi implementada.

### 40. O login com Google funciona?

Não.

A opção visual foi preservada,
mas permanece desabilitada.

Nenhuma autenticação Google é simulada.

## 7. Perguntas sobre proteção de senhas

### 41. As senhas são armazenadas em texto simples?

Não.

O banco armazena hashes protegidos
pelo algoritmo Argon2id.

### 42. O que é um hash?

É o resultado de uma transformação
que produz uma representação dos dados.

No contexto das senhas, utiliza-se
um algoritmo especializado para dificultar
a recuperação da credencial original.

### 43. Qual é a diferença entre hash e criptografia?

A criptografia permite recuperar
o conteúdo original mediante
as condições e chaves apropriadas.

O hash é projetado para funcionar
como uma transformação unidirecional.

O sistema utiliza hash especializado
para proteção de senhas.

### 44. Por que utilizar Argon2id?

Porque é um algoritmo especializado
na proteção de senhas, projetado
para aumentar o custo computacional
de tentativas de descoberta de credenciais.

### 45. O que é salt?

É um valor aleatório associado
ao processamento da senha.

Ele contribui para impedir que senhas
iguais produzam necessariamente
o mesmo hash armazenado.

### 46. Qual é a configuração do Argon2id?

| Parâmetro | Valor |
|---|---:|
| Custo de tempo | 2 |
| Custo de memória | 19.456 KiB |
| Paralelismo | 1 |
| Comprimento do hash | 32 bytes |
| Comprimento do salt | 16 bytes |

### 47. É possível recuperar a senha original pelo banco?

O sistema não possui um mecanismo
para descriptografar ou recuperar
a senha original a partir do hash.

Uma futura funcionalidade de recuperação
deverá permitir redefinir a senha,
não revelar a credencial anterior.

Senhas fracas ainda podem estar sujeitas
a tentativas de descoberta.

## 8. Perguntas sobre sessões

### 48. O que é uma sessão?

É um mecanismo que permite reconhecer
um usuário autenticado em requisições
posteriores ao login.

### 49. Como a sessão funciona no projeto?

O backend gera um token aleatório,
armazena seu hash no PostgreSQL
e envia o token ao navegador
por meio de um cookie.

Nas requisições seguintes,
o navegador envia o cookie
e o backend verifica a sessão.

### 50. O token original fica armazenado no banco?

Não.

O banco armazena o hash SHA-256
do token de sessão.

### 51. Qual é o nome do cookie?

    __Host-rota_session

### 52. Quanto tempo dura uma sessão?

O período configurado é de sete dias,
equivalente a 604.800 segundos.

A sessão também pode ser revogada
antes desse prazo.

### 53. O que é um cookie HttpOnly?

É um cookie cujo acesso direto
por JavaScript é restringido
pelo navegador.

Esse atributo ajuda a proteger
a credencial de sessão.

### 54. O que significa o atributo Secure?

Indica que o cookie deve ser transmitido
por uma conexão segura, normalmente HTTPS.

A validação local utiliza condições
controladas de desenvolvimento
em endereço de loopback.

### 55. O que significa SameSite=Lax?

É uma configuração que restringe
o envio de cookies em determinados
contextos entre sites diferentes.

Contribui para reduzir a exposição
a requisições indevidas.

### 56. O projeto utiliza JWT?

O fluxo operacional atual não depende
de JWT para autenticação.

Utiliza tokens opacos de sessão
associados a registros persistidos
no PostgreSQL.

### 57. O que acontece quando a página é recarregada?

O navegador mantém o cookie,
enquanto válido.

O frontend consulta o backend
para identificar a sessão
e apresentar a conta autenticada.

### 58. O que acontece quando a sessão expira?

O backend deixa de reconhecer
a sessão como válida.

O usuário precisa autenticar-se novamente
para acessar recursos protegidos.

### 59. O que acontece no logout?

O backend valida a operação,
revoga a sessão no PostgreSQL
e remove o cookie de autenticação.

A sessão revogada não deve autorizar
novas operações protegidas.

### 60. Fechar o navegador equivale a realizar logout?

Não necessariamente.

O cookie possui um período
de validade configurado.

O logout explícito revoga
a sessão no servidor.

## 9. Perguntas sobre segurança

### 61. O que é CSRF?

Cross-Site Request Forgery é uma técnica
de ataque que tenta induzir um navegador
autenticado a executar uma operação
não autorizada.

### 62. Como o projeto se protege contra CSRF?

Utiliza validação da sessão,
verificação de origem,
restrições de contexto cross-site
e token CSRF nas operações
autenticadas de escrita.

### 63. Como o token CSRF é enviado?

Por meio do cabeçalho HTTP:

    X-CSRF-Token

O frontend obtém esse token
ao consultar a sessão autenticada.

### 64. O que é limitação de tentativas?

É um mecanismo que restringe
a quantidade de solicitações
permitidas em determinado período.

Ajuda a reduzir tentativas automatizadas
de autenticação e cadastro.

### 65. Quais são os limites de cadastro?

A janela de controle é de 15 minutos.

- Limite global: 100.
- Limite por IP: 5.

### 66. Quais são os limites de login?

A janela de controle é de 15 minutos.

- Limite global: 300.
- Limite por IP: 20.
- Limite por identificador: 10.

### 67. Por que não confiar no papel enviado pelo navegador?

Porque informações enviadas pelo cliente
podem ser manipuladas.

O backend consulta o papel real
e as permissões associadas
à conta autenticada.

### 68. O sistema está protegido contra SQL Injection?

As operações atuais utilizam consultas
estruturadas e parâmetros por SQLAlchemy,
reduzindo a exposição a esse tipo de ataque.

Entretanto, isso não representa garantia
de ausência de vulnerabilidades
em todo o sistema.

### 69. O que é HTTPS?

É a comunicação HTTP protegida
por TLS.

Contribui para preservar a confidencialidade
e a integridade das informações
durante a transmissão.

A publicação deverá utilizar HTTPS.

### 70. O sistema é completamente seguro?

Não existe garantia absoluta de segurança.

O projeto possui mecanismos implementados
e testes relacionados à proteção
das operações atuais.

Uma auditoria completa de segurança
e a validação em produção
ainda permanecem pendentes.

## 10. Perguntas sobre usuários e permissões

### 71. Quais são os atores do sistema?

- Visitante.
- Turista.
- Comerciante.
- Moderador.
- Administrador.

### 72. Quais são os papéis armazenados no banco?

    tourist
    moderator
    admin

Visitante é uma condição anônima.

Comerciante representa uma habilitação
independente do papel da conta.

### 73. Qual é a diferença entre visitante e turista?

O visitante utiliza os recursos públicos
sem autenticação.

O turista possui uma conta
e pode acessar funcionalidades
autenticadas disponíveis.

### 74. Como o usuário se torna comerciante?

O usuário autenticado solicita
habilitação comercial.

A solicitação deve ser analisada
por um responsável autorizado.

O envio da solicitação não concede
automaticamente acesso comercial.

### 75. O que o moderador faz?

O papel foi previsto para análise
de solicitações comerciais
e moderação de estabelecimentos.

A estrutura de autorização existe,
mas o painel e as operações completas
ainda não foram concluídos
na arquitetura atual.

### 76. O que o administrador faz?

O papel foi previsto para gerenciamento
de privilégios, acompanhamento
de operações administrativas
e consulta de auditoria.

O módulo administrativo completo
permanece pendente.

### 77. Existe um administrador padrão?

Não existe uma conta administrativa
padrão com credenciais predefinidas.

A criação do primeiro administrador
operacional deverá utilizar
um procedimento autorizado e seguro.

## 11. Perguntas sobre perfil pessoal

### 78. Quais dados o usuário pode editar?

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.

### 79. O usuário pode alterar seu próprio papel?

Não.

O backend rejeita campos privilegiados
nas operações de atualização do perfil.

### 80. Como sabemos que a atualização foi realmente salva?

A alteração do nome completo
foi realizada pela interface,
confirmada após recarregar a página
e verificada diretamente no PostgreSQL.

Os demais campos editáveis foram
contemplados pelos testes automatizados.

### 81. O que acontece se o usuário escolher um e-mail existente?

O backend identifica o conflito
de unicidade e retorna HTTP 409.

A alteração conflitante não deve
ser persistida.

## 12. Perguntas sobre acesso comercial

### 82. Quais são os estados de uma solicitação comercial?

    pending
    approved
    rejected

Eles representam, respectivamente,
aguardando análise, aprovada e rejeitada.

### 83. Onde a solicitação comercial é armazenada?

Na tabela rota_registered_users,
por meio dos campos relacionados
à habilitação comercial.

### 84. É possível criar duas solicitações para a mesma conta?

O fluxo atual impede a criação
de uma nova solicitação quando
já existe uma associada à conta.

O backend retorna HTTP 409
em caso de duplicidade.

### 85. Como o sistema evita solicitações simultâneas duplicadas?

Utiliza controle transacional
e bloqueio do registro da conta
durante a operação de criação.

O comportamento foi contemplado
pelos testes de concorrência.

### 86. O fluxo comercial está completamente pronto?

Não.

A criação e a consulta da solicitação
estão operacionais e foram validadas.

A aprovação, rejeição, gerenciamento
de estabelecimentos e moderação completa
permanecem pendentes.

## 13. Perguntas sobre endpoints

### 87. O que é um endpoint?

É um endereço da API associado
a uma operação ou recurso.

### 88. Quais são os principais endpoints de autenticação?

| Método | Endpoint |
|---|---|
| GET | /api/auth/register |
| POST | /api/auth/register |
| POST | /api/auth/login |
| POST | /api/auth/logout |
| GET | /api/auth/session |
| GET | /api/me |
| GET | /api/me/permissions |

### 89. Quais são os endpoints de perfil?

| Método | Endpoint |
|---|---|
| GET | /api/me/profile |
| PATCH | /api/me/profile |

### 90. Quais são os endpoints comerciais disponíveis?

| Método | Endpoint |
|---|---|
| GET | /api/me/commercial-request |
| POST | /api/me/commercial-request |
| GET | /api/merchant/access |

### 91. Qual é a diferença entre GET, POST e PATCH?

GET é utilizado para consultar recursos.

POST é utilizado, entre outras finalidades,
para criar registros ou iniciar operações.

PATCH é utilizado para realizar
alterações parciais em recursos.

### 92. O que significam os principais códigos HTTP?

| Código | Significado |
|---|---|
| 200 | Sucesso |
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

### 93. O que é Swagger?

É um conjunto de ferramentas relacionado
à documentação e exploração de APIs.

O FastAPI disponibiliza uma interface
Swagger UI baseada na especificação OpenAPI.

No ambiente local, pode ser acessada em:

    http://127.0.0.1:8000/docs

## 14. Perguntas sobre testes

### 94. O que é Pytest?

É uma ferramenta Python utilizada
para escrever e executar testes automatizados.

### 95. Quantos testes foram executados?

Na última execução consolidada,
em 04/12/2026, foram coletados 258 testes.

| Resultado | Quantidade |
|---|---:|
| Aprovados | 214 |
| Com falha | 0 |
| Ignorados | 44 |
| Avisos técnicos | 5 |

O tempo registrado foi de 22,14 segundos.

### 96. Os testes foram realizados em PostgreSQL real?

Os testes operacionais que dependem
de persistência utilizaram PostgreSQL real,
em banco dedicado.

O ambiente também contém testes
de validação e outros componentes
que não exigem acesso ao banco.

### 97. Por que existem 44 testes ignorados?

Parte corresponde a testes históricos
de implementações anteriores.

Outros dependem de componentes
adicionais da infraestrutura anterior.

Testes ignorados não são considerados
testes aprovados.

### 98. O que significa ter zero falhas?

Significa que os testes efetivamente
executados naquela suíte não apresentaram
falhas.

Não significa que todas as funcionalidades
possíveis foram testadas ou que o sistema
está livre de defeitos.

### 99. Quais testes foram realizados?

Entre os cenários contemplados:

- Cadastro.
- Validação de dados.
- Login.
- Sessões.
- Expiração.
- Revogação.
- Logout.
- Permissões.
- Proteção CSRF.
- Perfil pessoal.
- Solicitação comercial.
- Duplicidade.
- Concorrência.
- Isolamento entre contas.
- Bloqueios de privacidade.

### 100. Quantos testes específicos de perfil e acesso comercial existem?

Foram executados 46 testes específicos
dessas funcionalidades.

Eles estão incluídos nos 214 testes
aprovados da suíte consolidada.

### 101. O que é uma fixture?

É um recurso utilizado para preparar
e fornecer condições necessárias
à execução dos testes.

No projeto, fixtures auxiliam
na configuração de bancos,
sessões, clientes HTTP
e ambientes isolados.

### 102. Como executar os testes?

Com o ambiente virtual ativo,
as dependências instaladas
e o PostgreSQL configurado:

    python -m pytest -q -rs --tb=short

### 103. Qual é a diferença entre teste automatizado e manual?

O teste automatizado executa verificações
programadas e reproduzíveis.

O teste manual envolve a interação
direta com a aplicação para verificar
seu comportamento.

O projeto utilizou as duas abordagens.

### 104. A suíte JavaScript também foi executada?

Existem resultados históricos
de testes JavaScript.

Entretanto, essa suíte não foi reexecutada
na última consolidação do Rota do Sol 2.0.

## 15. Perguntas sobre privacidade

### 105. O que é LGPD?

É a Lei Geral de Proteção de Dados Pessoais,
Lei nº 13.709/2018.

Estabelece regras relacionadas
ao tratamento de dados pessoais.

### 106. Quais dados pessoais são coletados?

No cadastro operacional são coletados
nome completo, nome de usuário,
e-mail e credencial de autenticação.

Também são registrados dados necessários
ao gerenciamento da conta,
sessões e aceite dos termos.

### 107. Como o projeto protege os dados pessoais?

Por meio de mecanismos como:

- Proteção de credenciais.
- Controle de acesso.
- Gerenciamento de sessões.
- Minimização das respostas.
- Restrições de alteração.
- Proteção contra CSRF.
- Bloqueios de disponibilidade
  relacionados à privacidade.

### 108. O projeto está completamente adequado à LGPD?

Não é possível declarar conformidade
integral apenas pela existência
de controles técnicos.

A revisão jurídica e operacional,
incluindo bases legais, retenção
e atendimento aos direitos dos titulares,
permanece necessária.

### 109. Qual é o canal de contato do projeto?

    tur.rotadosol@gmail.com

### 110. Por que a autenticação pública possui bloqueios?

Para impedir a disponibilização
das funcionalidades autenticadas
sem as condições de segurança
e privacidade previstas.

O ambiente local possui uma configuração
específica para testes controlados.

## 16. Perguntas sobre hospedagem

### 111. O sistema já está publicado?

Existe uma implementação anterior
da plataforma em infraestrutura distinta.

A arquitetura atual FastAPI/PostgreSQL
foi validada localmente.

A publicação independente
do Rota do Sol 2.0 permanece pendente.

### 112. O sistema funciona sem internet?

O backend local, o PostgreSQL
e os recursos locais do frontend
podem funcionar sem conexão externa,
desde que estejam devidamente instalados.

Recursos que dependem de serviços,
imagens ou links externos podem
ficar indisponíveis.

### 113. O que é necessário para publicar o projeto?

- Hospedagem compatível com Python.
- PostgreSQL configurado.
- Variáveis de ambiente seguras.
- Comunicação HTTPS.
- Revisão dos controles de origem.
- Configuração do domínio.
- Validação da aplicação publicada.
- Atendimento às condições de privacidade.

### 114. O projeto pode ser publicado imediatamente?

Não com a configuração local atual
sem as adaptações necessárias.

O backend restringe a origem
e as conexões PostgreSQL
ao ambiente de desenvolvimento local.

Essas restrições precisam ser revistas
de maneira controlada para produção.

### 115. Qual é a finalidade do GitHub?

Armazenar e organizar o código-fonte,
acompanhar versões, facilitar colaboração
e disponibilizar a documentação.

O GitHub não substitui automaticamente
a hospedagem do backend e do PostgreSQL.

### 116. As senhas do banco devem ficar no GitHub?

Não.

As credenciais devem permanecer
em configurações privadas.

O arquivo .env.example contém
somente valores demonstrativos.

O arquivo .env real não deve
ser publicado.

## 17. Perguntas sobre os módulos turísticos

### 117. Quais são os principais módulos turísticos?

- Praias.
- Área do Surfista.
- Eventos.
- Turismo religioso.
- Gastronomia.
- Hospedagens.

### 118. Os eventos são atualizados automaticamente?

A classificação temporal dos eventos
cadastrados utiliza as datas disponíveis.

Entretanto, a descoberta e inclusão
automática de novos eventos
não foi implementada.

A atualização do conteúdo depende
de manutenção editorial.

### 119. O projeto possui suporte a idiomas?

O portal possui recursos
de apresentação em português e inglês.

Isso não significa que todos os componentes
e mensagens tenham sido integralmente
traduzidos ou auditados.

### 120. O projeto possui tema escuro?

Sim.

O portal disponibiliza preferências
de tema claro e escuro.

### 121. O projeto funciona em celulares?

O frontend possui recursos
de adaptação a diferentes tamanhos
de tela.

Uma auditoria completa em diferentes
dispositivos e navegadores
permanece pendente.

## 18. Perguntas sobre organização do código

### 122. Onde ficam as rotas de autenticação?

    backend/app/auth_routes.py

### 123. Onde ficam as regras de autenticação?

    backend/app/auth_service.py

### 124. Onde ficam os controles de segurança?

    backend/app/auth_security.py

### 125. Onde ficam as validações de cadastro?

    backend/app/auth_validation.py

### 126. Onde ficam as operações de perfil?

    backend/app/profile_routes.py

    backend/app/profile_service.py

### 127. Onde ficam os modelos operacionais do banco?

    backend/app/operational_models.py

### 128. Onde fica a configuração do ambiente?

    backend/app/config.py

### 129. Onde fica a conexão com o PostgreSQL?

    backend/app/database.py

### 130. Qual é o arquivo principal do backend?

    backend/app/main.py

### 131. Qual é o arquivo principal do frontend?

    dist/index.html

### 132. Onde fica a interface de autenticação?

    dist/account.html

### 133. Onde fica a comunicação JavaScript com a API?

    dist/auth-client.js

### 134. Onde fica o comportamento da página de conta?

    dist/account.js

### 135. Onde ficam os testes?

    backend/tests/

Também existem testes JavaScript
no diretório:

    frontend-tests/

## 19. Perguntas práticas durante a defesa

### 136. Como demonstrar que o banco está funcionando?

Acessar o PostgreSQL e executar
uma consulta aos registros de teste.

Exemplo:

    SELECT
        full_name,
        username,
        role,
        merchant_request_status
    FROM rota_registered_users;

A consulta deve utilizar contas fictícias
e não apresentar informações sensíveis.

### 137. Como demonstrar que o cadastro é real?

Criar uma conta fictícia pela interface
e consultar seu registro no PostgreSQL.

A demonstração deve confirmar
que o registro foi persistido.

### 138. Como demonstrar que o login é real?

Autenticar uma conta previamente cadastrada,
consultar a página de perfil
e verificar a existência da sessão.

Também é possível demonstrar
a rejeição de credenciais incorretas.

### 139. Como demonstrar que a sessão persiste?

Realizar login, recarregar a página
e acessar novamente a área de conta.

Enquanto a sessão estiver válida,
o usuário deverá permanecer autenticado.

### 140. Como demonstrar que o logout funciona?

Encerrar a sessão pela interface
e tentar acessar novamente
um recurso autenticado.

O backend deverá impedir o acesso
sem uma sessão válida.

### 141. Como demonstrar a atualização do perfil?

Alterar o nome completo pela interface,
salvar, recarregar a página
e consultar o registro no PostgreSQL.

### 142. Como demonstrar o acesso comercial?

Utilizar uma conta fictícia
sem solicitação existente.

Enviar uma solicitação pela interface
e verificar seu estado pending.

Consultar o registro no PostgreSQL
para confirmar a persistência.

### 143. Como demonstrar os testes automatizados?

Executar:

    python -m pytest -q -rs --tb=short

Apresentar o resultado efetivamente
obtido durante a execução.

Não substituir um resultado novo
por números de execuções anteriores.

### 144. Como demonstrar a documentação da API?

Com o servidor em execução,
acessar:

    http://127.0.0.1:8000/docs

Apresentar os endpoints,
métodos HTTP e contratos disponíveis.

## 20. Roteiro de demonstração acadêmica

Tempo sugerido: 10 minutos.

| Tempo | Demonstração |
|---|---|
| 1 minuto | Apresentação do problema e objetivo |
| 1 minuto | Arquitetura e tecnologias |
| 2 minutos | Portal e módulos turísticos |
| 2 minutos | Cadastro, login e sessão |
| 1 minuto | Atualização de perfil |
| 1 minuto | Solicitação comercial |
| 1 minuto | PostgreSQL e resultados dos testes |
| 1 minuto | Limitações e conclusão |

O roteiro poderá ser adaptado
conforme as orientações do professor.

Recomenda-se preparar previamente
contas fictícias e o ambiente local,
evitando configurações demoradas
durante a apresentação.

## 21. Perguntas críticas sobre o projeto

### 145. Qual foi a principal evolução técnica?

A consolidação da arquitetura
Full Stack com FastAPI e PostgreSQL,
integrando autenticação própria,
sessões, perfil pessoal
e solicitação comercial.

### 146. Qual foi uma dificuldade técnica relevante?

A transição entre arquiteturas
e a necessidade de preservar
os componentes turísticos existentes
enquanto eram adaptados
os serviços de autenticação
e persistência.

### 147. Qual é a principal vantagem da versão 2.0?

A existência de uma base operacional
integrada, com persistência real,
organização modular
e validação automatizada.

### 148. Quais funcionalidades ainda não foram concluídas?

- Gerenciamento comercial completo.
- Aprovação e rejeição comercial.
- Moderação operacional.
- Administração operacional.
- Recuperação de senha.
- Confirmação de e-mail.
- Google OAuth.
- Autenticação multifator.
- Descoberta automática de eventos.
- Publicação independente.

### 149. O projeto pode ser considerado um MVP?

A versão atual constitui um produto
mínimo viável técnico em ambiente local,
com funcionalidades turísticas
e operações autenticadas integradas.

A avaliação por usuários reais
e a validação dos requisitos acadêmicos
devem complementar essa classificação.

### 150. O que ainda impede declarar o sistema pronto para produção?

A necessidade de concluir
as configurações de hospedagem,
revisar os controles de segurança,
validar a comunicação HTTPS,
atender às condições legais
e testar a aplicação publicada.

A aprovação dos testes locais
não substitui essas etapas.

## 22. Resumo técnico para memorização

| Pergunta | Resposta resumida |
|---|---|
| Linguagem do backend | Python |
| Framework | FastAPI |
| Banco | PostgreSQL |
| ORM | SQLAlchemy |
| Driver | Psycopg |
| Migrações | Alembic |
| Proteção de senhas | Argon2id |
| Hash de sessão | SHA-256 |
| Sessão | Token opaco e cookie |
| Duração da sessão | 7 dias |
| Proteção de escrita | CSRF e origem |
| Frontend | HTML, CSS e JavaScript |
| Comunicação | HTTP e JSON |
| Testes | Pytest |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Tabelas | 15 |
| Migração atual | 0004 |
| Banco operacional | rota_do_sol |
| Banco de testes | rota_do_sol_test |
| Cadastro | tourist |
| Habilitação comercial | Independente do papel |
| Moderação | Parcial |
| Administração | Parcial |
| Publicação da versão 2.0 | Pendente |

## 23. Orientações para a defesa

Os integrantes devem compreender
as respostas apresentadas neste documento.

Durante a apresentação:

- Explicar as tecnologias utilizadas.
- Demonstrar o funcionamento real.
- Identificar os principais arquivos.
- Compreender o fluxo das requisições.
- Explicar a persistência dos dados.
- Diferenciar autenticação de autorização.
- Apresentar resultados verificáveis.
- Reconhecer as limitações existentes.
- Não apresentar funcionalidades
  pendentes como concluídas.
- Não divulgar credenciais ou dados sensíveis.

A demonstração prática deve complementar
as explicações técnicas.

## 24. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Autenticação](AUTENTICACAO.md)
- [Desenvolvimento local](DESENVOLVIMENTO_LOCAL.md)
- [Decisões arquiteturais](DECISOES_ARQUITETURAIS.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 25. Considerações finais

A defesa técnica do Rota do Sol 2.0
deve evidenciar a compreensão
da arquitetura, das tecnologias,
das regras de negócio
e dos mecanismos implementados.

O projeto possui integração real
entre frontend, backend e PostgreSQL,
com funcionalidades operacionais
validadas em ambiente local.

As limitações e funcionalidades pendentes
devem ser apresentadas com transparência,
demonstrando conhecimento sobre
o estágio atual do desenvolvimento.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Guia de preparação para defesa técnica.

**Última atualização:** 04/12/2026.
