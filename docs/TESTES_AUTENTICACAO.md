
# Testes, Validação e Evidências — Rota do Sol 2.0

## 1. Apresentação

Este documento apresenta a estratégia de testes,
os procedimentos de validação e os resultados
obtidos durante o desenvolvimento do Rota do Sol 2.0.

A avaliação contempla a integração entre frontend,
backend FastAPI e banco de dados PostgreSQL,
com ênfase nos mecanismos de autenticação,
autorização, sessões, perfil pessoal
e solicitação de acesso comercial.

Os resultados históricos são mantidos
separadamente dos resultados operacionais atuais.

## 2. Identificação

| Elemento | Identificação |
|---|---|
| Projeto | Rota do Sol 2.0 |
| Versão documental | 2.0.0 |
| Instituição | Universidade de Vassouras |
| Disciplina | Projeto de Extensão Integrador V |
| Ambiente | Desenvolvimento local |
| Data de consolidação | 04/12/2026 |

## 3. Objetivos dos testes

- Verificar o funcionamento da aplicação.
- Validar as regras de negócio.
- Verificar os contratos HTTP.
- Validar os mecanismos de autenticação.
- Verificar a proteção das credenciais.
- Validar o gerenciamento de sessões.
- Verificar o controle de permissões.
- Impedir alterações não autorizadas.
- Verificar o isolamento entre contas.
- Validar a persistência no PostgreSQL.
- Avaliar situações de concorrência.
- Identificar regressões.
- Preservar as funcionalidades públicas.
- Produzir evidências para a defesa acadêmica.

## 4. Ambiente de testes

| Componente | Tecnologia |
|---|---|
| Sistema operacional | Windows |
| Terminal | PowerShell |
| Editor | Visual Studio Code |
| Python | 3.12.10 |
| PostgreSQL | 17.9 |
| Framework de API | FastAPI |
| Persistência | SQLAlchemy |
| Driver | Psycopg |
| Migrações | Alembic |
| Framework de testes | Pytest |
| Cliente de testes HTTP | TestClient |
| Frontend | HTML, CSS e JavaScript |

As dependências são definidas
em backend/requirements.txt.

## 5. Separação dos ambientes

O projeto utiliza bancos distintos
para operação e testes.

| Ambiente | Banco | Usuário |
|---|---|---|
| Operacional | rota_do_sol | rota_app |
| Testes | rota_do_sol_test | rota_test |

Os usuários possuem credenciais
e permissões de conexão independentes.

A matriz de permissões foi verificada:

| Usuário | Banco operacional | Banco de testes |
|---|---|---|
| rota_app | Permitido | Negado |
| rota_test | Negado | Permitido |

Essa separação reduz o risco
de alterações indevidas nos dados operacionais.

## 6. Proteção do banco operacional

A configuração exige que o banco de testes
possua identificação terminada em:

    _test

O banco de testes não pode corresponder
ao banco operacional configurado.

A configuração utiliza:

    DATABASE_URL
    TEST_DATABASE_URL

Não substituir globalmente DATABASE_URL
pelo mesmo valor de TEST_DATABASE_URL
antes de executar a suíte.

As fixtures operacionais realizam
os ajustes necessários internamente.

Nunca executar testes destrutivos
em banco de produção.

## 7. Estratégia de isolamento

Os testes de integração utilizam
estruturas temporárias no PostgreSQL.

Entre os mecanismos utilizados estão:

- Criação de esquemas exclusivos.
- Preparação controlada dos dados.
- Identificadores temporários.
- Substituição de dependências.
- Controle das configurações de teste.
- Limpeza das estruturas utilizadas.

As fixtures possuem responsabilidades
específicas de preparação e encerramento.

Algumas utilizam esquemas criados
por meio dos modelos SQLAlchemy.

As fixtures operacionais também utilizam
migrações Alembic para preparação
dos esquemas correspondentes.

## 8. Categorias de testes

A estratégia contempla:

### 8.1. Testes unitários

Avaliam componentes e regras específicas,
incluindo validação e segurança.

### 8.2. Testes de integração

Avaliam a comunicação entre API,
serviços e persistência.

### 8.3. Testes de segurança funcional

Avaliam controles como autenticação,
autorização, CSRF, revogação
e isolamento entre usuários.

### 8.4. Testes de concorrência

Avaliam operações simultâneas
que podem produzir conflitos.

### 8.5. Testes de regressão

Verificam se alterações introduziram
falhas em comportamentos existentes.

### 8.6. Validação manual

Avalia os fluxos efetivamente utilizados
por meio do navegador.

### 8.7. Testes históricos

Preservam verificações relacionadas
às arquiteturas anteriores.

Não representam automaticamente
a cobertura da arquitetura operacional atual.

## 9. Organização dos arquivos de teste

Os testes Python estão organizados em:

    backend/tests/

A configuração principal utiliza:

    pytest.ini

As fixtures compartilhadas incluem:

    backend/tests/conftest.py

Os testes diretamente relacionados
à autenticação operacional incluem:

    backend/tests/test_auth_operational.py
    backend/tests/test_auth_reset.py
    backend/tests/test_profile_operational.py

Também existem testes relacionados
ao esquema, às migrações
e às implementações anteriores.

## 10. Testes históricos preservados

Entre os arquivos históricos estão:

    backend/tests/test_auth.py
    backend/tests/test_api.py
    backend/tests/test_local_auth.py
    backend/tests/test_sites_presentation.py

Esses arquivos preservam verificações
de contratos e arquiteturas anteriores.

A execução histórica pode exigir
configurações específicas.

A opção de execução correspondente é:

    --run-historical

A execução desses testes deverá considerar
as dependências e os contratos
da etapa à qual pertencem.

## 11. Testes JavaScript

O projeto preserva verificações
relacionadas ao frontend.

Entre os arquivos históricos está:

    frontend-tests/auth-client.test.mjs

Também existem testes relacionados
à infraestrutura anterior.

A suíte JavaScript histórica
não foi reexecutada
na última consolidação da versão 2.0.

Não atribuir resultados atuais
a testes que não foram executados.

## 12. Preparação do ambiente

A partir da pasta codigo,
ativar o ambiente virtual:

    ..\.venv\Scripts\Activate.ps1

Instalar as dependências:

    python -m pip install -r backend/requirements.txt

Verificar a configuração do PostgreSQL
e das variáveis de ambiente.

Os bancos operacional e de testes
devem permanecer separados.

## 13. Verificação das conexões

Antes da execução dos testes,
foram verificadas as conexões
com os dois bancos.

### 13.1. Banco operacional

Resultado:

    ('rota_app', 'rota_do_sol')

### 13.2. Banco de testes

Resultado:

    ('rota_test', 'rota_do_sol_test')

Os resultados confirmaram
a identificação correta dos ambientes.

## 14. Validação das migrações

O esquema utiliza Alembic.

| Revisão | Identificação |
|---|---|
| 0001 | accounts |
| 0002 | private_data |
| 0003 | local_accounts |
| 0004 | operational_schema |

Comando executado:

    python -m alembic upgrade head

Revisão final validada:

    0004_operational_schema

A aplicação das migrações
foi realizada em PostgreSQL real.

Foram identificadas 15 tabelas
no banco operacional.

## 15. Execução da suíte principal

Comando utilizado:

    python -m pytest -q -rs --tb=short

Significado das opções:

| Opção | Finalidade |
|---|---|
| -q | Apresentação resumida |
| -rs | Exibição dos motivos de testes ignorados |
| --tb=short | Rastreamento resumido de falhas |

A execução utiliza a configuração
definida em pytest.ini.

## 16. Execução com interrupção na primeira falha

Durante o desenvolvimento,
também foi utilizada a opção:

    -x

Exemplo:

    python -m pytest -q -rs --tb=short -x

Essa opção interrompe a execução
quando ocorre a primeira falha.

É útil durante a investigação
de problemas específicos.

A última execução consolidada
foi realizada sem essa opção.

## 17. Coleta dos testes

Para identificar os testes disponíveis
sem executar seus cenários:

    python -m pytest --collect-only -q

A coleta permite verificar
a quantidade e a organização
dos casos disponíveis.

A coleta não representa
aprovação dos testes.

## 18. Evolução histórica dos resultados

| Etapa | Aprovados | Observação |
|---|---:|---|
| Primeira integração de autenticação | 26 | SQLite e provedor controlado por fixtures |
| Autenticação local anterior | 41 | SQLite temporário |
| Primeira validação PostgreSQL | 166 | Arquitetura operacional |
| Integração da autenticação | 168 | Contratos e interface atualizados |
| Perfil e acesso comercial | 214 | Novos testes de integração |
| Consolidação da versão 2.0 | 214 | Última execução registrada |

Os resultados pertencem
a execuções distintas.

Não devem ser somados.

O crescimento da quantidade de testes
não representa, isoladamente,
uma medida percentual de cobertura.

## 19. Resultado consolidado

Data:

    04/12/2026

Comando:

    python -m pytest -q -rs --tb=short

Resultado registrado:

    214 passed, 44 skipped, 5 warnings in 22.14s

### Indicadores

| Indicador | Resultado |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Tempo de execução | 22,14 segundos |

Todos os testes efetivamente executados
foram aprovados nessa execução.

## 20. Interpretação dos resultados

### 20.1. Testes aprovados

Representam cenários executados
cujas verificações foram satisfeitas.

### 20.2. Testes com falha

Representam cenários executados
que não satisfizeram as verificações.

A última execução não registrou falhas.

### 20.3. Testes ignorados

Representam cenários que não foram
executados naquela configuração.

Não devem ser contabilizados
como testes aprovados.

### 20.4. Avisos

Representam informações técnicas
emitidas durante a execução.

Não equivalem automaticamente
a falhas ou vulnerabilidades.

Devem ser avaliados
durante a manutenção do projeto.

## 21. Distribuição dos testes

| Classificação | Quantidade | Percentual dos coletados |
|---|---:|---:|
| Aprovados | 214 | 82,95% |
| Ignorados | 44 | 17,05% |
| Com falha | 0 | 0% |
| Total | 258 | 100% |

A taxa de aprovação
entre os testes efetivamente executados
foi de 100%.

Isso não representa cobertura
de 100% do código-fonte.

Não foi estabelecido neste relatório
um percentual de cobertura de código.

## 22. Testes ignorados

A execução consolidada registrou:

- 42 testes históricos.
- 2 testes relacionados à comparação
  com componentes da infraestrutura anterior.

Os dois testes adicionais dependem
de componentes como Node e hash-wasm.

Esses cenários permanecem preservados
para avaliação específica.

Sua ausência na execução consolidada
deve ser informada durante a defesa.

## 23. Avisos técnicos

Foram registrados cinco avisos
na última execução consolidada.

Entre os avisos observados
durante as verificações estão referências a:

- Integração entre Starlette e HTTPX.
- Configuração de caminhos do Alembic.

Os avisos não impediram
a aprovação dos testes executados.

A revisão das dependências
permanece atividade de manutenção.

## 24. Cobertura funcional do cadastro

Os testes relacionados ao cadastro
contemplam cenários como:

- Cadastro válido.
- Campos obrigatórios.
- Nome completo inválido.
- Nome de usuário inválido.
- E-mail inválido.
- Senha fora dos limites.
- Confirmação incompatível.
- Ausência de aceite dos termos.
- Versão incorreta dos termos.
- Nome de usuário duplicado.
- E-mail duplicado.
- Normalização dos campos.
- Atribuição do papel inicial.
- Limitação de tentativas.
- Bloqueios de disponibilidade.

O papel inicial esperado é:

    tourist

O cadastro não deve conceder
privilégios administrativos.

## 25. Cobertura funcional do login

Os testes de autenticação contemplam:

- Credenciais válidas.
- Credenciais inválidas.
- Identificação por nome de usuário.
- Identificação por endereço de e-mail.
- Verificação de senha.
- Geração de sessão.
- Proteção contra tentativas excessivas.
- Tratamento de falhas.
- Respostas sem exposição
  desnecessária de informações.

O login operacional não depende
de Supabase Auth ou Google OAuth.

## 26. Cobertura de proteção de senhas

A arquitetura utiliza Argon2id.

Os mecanismos de proteção
devem garantir que:

- A senha não seja armazenada
  em texto simples.
- O hash seja utilizado
  para verificação da credencial.
- A senha incorreta seja rejeitada.
- Informações internas de credenciais
  não sejam retornadas pela API.

A configuração operacional utiliza:

| Parâmetro | Valor |
|---|---:|
| Custo de tempo | 2 |
| Custo de memória | 19.456 KiB |
| Paralelismo | 1 |
| Comprimento do hash | 32 bytes |
| Comprimento do salt | 16 bytes |

## 27. Cobertura de sessões

Os cenários relacionados às sessões
incluem verificações de:

- Criação de sessão.
- Consulta de sessão.
- Sessão ausente.
- Token inválido.
- Token expirado.
- Sessão revogada.
- Identificação do usuário.
- Persistência no banco.
- Encerramento da sessão.

A arquitetura utiliza
tokens opacos de autenticação.

O PostgreSQL armazena
o hash SHA-256 do token.

## 28. Configuração do cookie

O cookie operacional utiliza:

    __Host-rota_session

| Propriedade | Configuração |
|---|---|
| HttpOnly | Ativo |
| Secure | Ativo |
| SameSite | Lax |
| Path | / |
| Duração | 7 dias |

As verificações automatizadas
avaliam os contratos operacionais
relacionados à sessão.

A validação manual também confirmou
o funcionamento da sessão
no navegador utilizado localmente.

## 29. Cobertura do logout

Os cenários de encerramento
da sessão incluem:

- Logout autenticado.
- Revogação da sessão.
- Remoção do cookie.
- Rejeição de sessão revogada.
- Validação de origem.
- Validação de CSRF.

O encerramento da sessão
deve impedir a reutilização
da credencial revogada.

## 30. Cobertura de autorização

Os papéis operacionais são:

    tourist
    moderator
    admin

Os testes contemplam
a determinação de permissões
com base na identidade autenticada.

A habilitação comercial
é independente do papel.

A existência de testes de permissões
não representa a conclusão
dos módulos administrativos.

## 31. Cobertura de proteção CSRF

Entre os cenários avaliados estão:

- Token CSRF válido.
- Token CSRF ausente.
- Token CSRF inválido.
- Origem não autorizada.
- Requisição identificada como cross-site.
- Ausência de alterações indevidas
  após rejeição da operação.

O cabeçalho utilizado é:

    X-CSRF-Token

O token CSRF não substitui
a autenticação da conta.

## 32. Cobertura de limitação de tentativas

A implementação utiliza controles
persistentes no PostgreSQL.

### Cadastro

Janela de 15 minutos:

| Controle | Limite |
|---|---:|
| Global | 100 |
| Por IP | 5 |

### Login

Janela de 15 minutos:

| Controle | Limite |
|---|---:|
| Global | 300 |
| Por IP | 20 |
| Por identificador | 10 |

Os testes avaliam os mecanismos
de limitação previstos
na implementação operacional.

## 33. Testes de perfil pessoal

Arquivo:

    backend/tests/test_profile_operational.py

A implementação permite consultar
e atualizar os dados pessoais
da própria conta.

Os campos editáveis são:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.

Os testes verificam:

- Consulta do perfil.
- Atualização completa.
- Atualização parcial.
- Normalização.
- Persistência.
- Validação de campos.
- Conflitos de unicidade.
- Rejeição de campos privilegiados.
- Isolamento entre contas.
- Controle de sessão.
- Proteção CSRF.
- Restrições de métodos HTTP.

## 34. Proteção de campos privilegiados

A atualização de perfil
não deve permitir alterações
em campos como:

- Identificador interno.
- Papel.
- Permissões.
- Hash da senha.
- Estado comercial.
- Informações internas de segurança.

Os testes verificam a rejeição
de campos não autorizados.

Também são avaliadas
solicitações vazias ou inválidas.

## 35. Isolamento entre usuários

Os testes de isolamento verificam
que uma conta autenticada
não pode utilizar os endpoints pessoais
para acessar ou modificar
informações de outra conta.

A identidade utilizada pelo serviço
deve ser determinada
pela sessão autenticada.

Identificadores enviados pelo navegador
não devem substituir essa identidade.

## 36. Testes de solicitação comercial

Os testes contemplam:

- Consulta sem solicitação existente.
- Criação de solicitação válida.
- Persistência do estado inicial.
- Consulta de solicitação existente.
- Rejeição de solicitação duplicada.
- Rejeição de campos adicionais.
- Rejeição de estruturas inválidas.
- Acesso sem autenticação.
- Proteção CSRF.
- Controle de concorrência.
- Verificação de habilitação comercial.
- Bloqueios de privacidade.

O estado inicial esperado é:

    pending

A solicitação não altera
automaticamente o papel da conta.

## 37. Testes de estados comerciais

Os estados previstos são:

    pending
    approved
    rejected

Os estados aprovado e rejeitado
foram avaliados em cenários controlados,
mediante preparação direta
dos dados de teste.

Esses testes verificam
o comportamento das permissões
e da consulta de acesso comercial.

Não representam aprovação ou rejeição
realizada por um moderador
através de painel operacional.

## 38. Testes de concorrência

A criação de solicitações comerciais
foi avaliada em cenário concorrente.

Duas operações simultâneas
não devem criar solicitações duplicadas
para a mesma conta.

O cenário contempla:

- Uma solicitação criada.
- Uma resposta HTTP 201.
- Uma resposta HTTP 409.
- Preservação de um único pedido.

A proteção utiliza mecanismos
transacionais do PostgreSQL.

## 39. Resultado específico de perfil e acesso comercial

Comando executado:

    python -m pytest backend/tests/test_profile_operational.py -q --tb=short -x

Resultado registrado:

    46 passed, 2 warnings in 6.08s

| Indicador | Resultado |
|---|---:|
| Testes aprovados | 46 |
| Testes com falha | 0 |
| Avisos | 2 |
| Tempo | 6,08 segundos |

Os 46 testes estão incluídos
nos 214 aprovados
da execução consolidada.

Não devem ser somados novamente.

## 40. Testes de disponibilidade e privacidade

A arquitetura possui controles
para habilitação de funcionalidades.

Entre as variáveis utilizadas estão:

    AUTH_ENABLED
    REGISTRATION_ENABLED
    PRIVACY_READY
    PRIVACY_CONTROLLER
    PRIVACY_CONTACT
    SITES_DEV_PREVIEW

Os testes verificam comportamentos
relacionados à disponibilidade
da autenticação e do cadastro.

Também são avaliadas respostas
de bloqueio quando as condições
necessárias não são satisfeitas.

A existência desses controles
não representa aprovação jurídica
dos documentos legais.

## 41. Testes de rotas descontinuadas

O arquivo:

    backend/tests/test_auth_reset.py

contém verificações relacionadas
ao bloqueio de recursos antigos
e à integração da interface atual.

Entre os cenários contemplados estão:

- Bloqueio de rotas privadas antigas.
- Restrição de métodos HTTP.
- Disponibilidade da verificação de saúde.
- Autenticação desabilitada por configuração.
- Bloqueio de cadastro indisponível.
- Disponibilidade do cliente JavaScript.
- Presença dos componentes da área de conta.
- Controle de cache.

As rotas antigas desativadas
não devem ser apresentadas
como funcionalidades operacionais.

## 42. Contratos HTTP avaliados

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

### Recursos públicos complementares

| Método | Endpoint |
|---|---|
| GET | /api/health |
| GET | /api/health/ready |
| GET | /api/contents |
| GET | /api/contents/{id} |

## 43. Códigos HTTP relevantes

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
| 413 | Corpo acima do limite |
| 415 | Formato de conteúdo não aceito |
| 422 | Dados inválidos |
| 429 | Limite de tentativas atingido |
| 503 | Serviço indisponível ou bloqueado |

A aplicação de cada código depende
do contrato do endpoint correspondente.

A tabela representa os códigos
relevantes da arquitetura,
não uma contagem de testes por código.

## 44. Validação manual do portal

A interface pública foi avaliada
em navegador durante a execução local.

| ID | Funcionalidade | Resultado |
|---|---|---|
| PT-001 | Card Praias | Verificado |
| PT-002 | Card Turismo Religioso | Verificado |
| PT-003 | Card Gastronomia | Verificado |
| PT-004 | Card Hospedagens | Verificado |
| PT-005 | Card Eventos | Verificado |
| PT-006 | Card Área do Surfista | Verificado |
| PT-007 | Carregamento das imagens | Verificado |
| PT-008 | Pesquisa textual | Verificado |
| PT-009 | Filtro por categoria | Verificado |
| PT-010 | Filtro por localização | Verificado |
| PT-011 | Agenda | Verificada |
| PT-012 | Roteiros | Verificados |
| PT-013 | Notícias | Verificadas |
| PT-014 | Galeria | Verificada |
| PT-015 | Planejamento turístico | Verificado |
| PT-016 | Português e inglês | Verificados |
| PT-017 | Tema claro e escuro | Verificados |
| PT-018 | Política de privacidade | Abertura verificada |
| PT-019 | Termos de uso | Abertura verificada |

Total de verificações registradas:

    19

Essas verificações são manuais.

Não integram a contagem
dos 214 testes automatizados.

A abertura das páginas legais
não representa revisão jurídica
integral de seus conteúdos.

## 45. Validação manual da autenticação

| ID | Cenário | Resultado |
|---|---|---|
| VM-001 | Abrir a área de conta | Validado |
| VM-002 | Cadastrar conta fictícia | Validado |
| VM-003 | Realizar login | Validado |
| VM-004 | Exibir identificação da conta | Validado |
| VM-005 | Recarregar mantendo a sessão | Validado |
| VM-006 | Navegar entre conta e portal | Validado |
| VM-007 | Realizar logout | Validado |
| VM-008 | Atualizar nome completo | Validado |
| VM-009 | Recarregar mantendo o novo nome | Validado |
| VM-010 | Criar solicitação comercial | Validado |
| VM-011 | Consultar estado pendente | Validado |
| VM-012 | Recarregar mantendo a solicitação | Validado |
| VM-013 | Confirmar dados no PostgreSQL | Validado |

Os identificadores deste roteiro
foram organizados retrospectivamente
para documentação das verificações.

Não representam novos testes
executados nesta atualização documental.

## 46. Evidência de cadastro

Foi utilizada uma conta fictícia
em ambiente de desenvolvimento.

Resposta HTTP observada:

    POST /api/auth/register
    201 Created

A operação resultou na criação
da conta de teste.

Papel inicial:

    tourist

O cadastro foi realizado
pela interface do navegador.

## 47. Evidência de login

Respostas HTTP observadas:

    POST /api/auth/login
    200 OK

    GET /api/auth/session
    200 OK

A interface apresentou
a identificação da conta autenticada.

A persistência da sessão
foi verificada após recarregamento.

## 48. Evidência de atualização do perfil

O nome completo da conta fictícia
foi alterado pela interface.

Valor registrado:

    Turista de Teste Atualizado

Após recarregar a página,
o novo nome permaneceu disponível.

A informação também foi confirmada
por consulta direta ao PostgreSQL.

## 49. Evidência de solicitação comercial

A solicitação foi criada
pela interface da área de conta.

Estado registrado:

    pending

Após recarregar a página,
o estado permaneceu disponível.

A persistência também foi confirmada
diretamente no PostgreSQL.

A conta manteve o papel:

    tourist

## 50. Evidência de persistência

Consulta de verificação:

    SELECT
        full_name,
        username,
        role,
        merchant_request_status
    FROM rota_registered_users
    WHERE username = 'turista_teste';

Resultado registrado:

| Campo | Valor |
|---|---|
| Nome completo | Turista de Teste Atualizado |
| Nome de usuário | turista_teste |
| Papel | tourist |
| Solicitação comercial | pending |

Os dados pertencem
a uma conta fictícia de desenvolvimento.

Não incluir nas evidências
hashes, senhas ou tokens.

## 51. Roteiro de reprodução manual

### 51.1. Preparação

- Iniciar PostgreSQL.
- Ativar o ambiente virtual.
- Verificar as variáveis de ambiente.
- Aplicar as migrações necessárias.
- Inicializar o catálogo, quando necessário.
- Iniciar o servidor FastAPI.

Comando do servidor:

    python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

### 51.2. Acesso ao portal

    http://127.0.0.1:8000

Verificar os seis cards principais.

### 51.3. Acesso à conta

    http://127.0.0.1:8000/account

### 51.4. Cadastro

Criar uma conta fictícia
com identificadores ainda não utilizados.

Preencher os campos obrigatórios
e aceitar os termos apresentados.

### 51.5. Login

Autenticar-se com as credenciais
da conta criada.

### 51.6. Sessão

Recarregar a página
e verificar a identificação da conta.

### 51.7. Perfil

Alterar o nome completo,
salvar e recarregar.

### 51.8. Solicitação comercial

Criar uma solicitação,
confirmar o estado pendente
e recarregar a página.

### 51.9. Persistência

Consultar os dados correspondentes
no PostgreSQL.

### 51.10. Logout

Encerrar a sessão
pela área de conta.

## 52. Verificações manuais complementares

Os seguintes cenários devem ser
avaliados separadamente
quando necessário:

| ID | Cenário | Situação |
|---|---|---|
| VC-001 | Alteração de nome de usuário pela interface | Testado automaticamente |
| VC-002 | Alteração de e-mail pela interface | Testado automaticamente |
| VC-003 | Conflitos de unicidade pela interface | Testados automaticamente |
| VC-004 | Reutilização de sessão revogada | Testada automaticamente |
| VC-005 | Concorrência comercial | Testada automaticamente |
| VC-006 | Reinício completo do backend com conta persistida | Sem evidência manual específica consolidada |
| VC-007 | Falha de conexão com PostgreSQL | Validação manual específica pendente |
| VC-008 | Diferentes navegadores | Pendente |
| VC-009 | Aparelhos físicos móveis | Pendente |
| VC-010 | Auditoria de acessibilidade | Pendente |
| VC-011 | Testes de carga | Pendente |
| VC-012 | Auditoria integral de segurança | Pendente |

A classificação distingue
testes automatizados
de verificações manuais.

## 53. Testes do módulo comercial

A solicitação de acesso comercial
foi implementada e validada.

O gerenciamento completo
de estabelecimentos permanece pendente.

| Cenário | Situação |
|---|---|
| Criar solicitação comercial | Validado |
| Consultar solicitação | Validado |
| Impedir duplicidade | Testado |
| Verificar acesso comercial | Testado |
| Criar estabelecimento | Pendente |
| Editar estabelecimento | Pendente |
| Enviar fotografias | Pendente |
| Remover fotografias | Pendente |
| Submeter estabelecimento | Pendente |
| Consultar revisão comercial completa | Pendente |

Os cenários pendentes não representam
falhas da suíte consolidada.

Correspondem a funcionalidades
não concluídas na arquitetura atual.

## 54. Testes do módulo de moderação

O papel moderator
e as permissões correspondentes
estão previstos na arquitetura.

| Cenário | Situação |
|---|---|
| Determinação das permissões | Testada |
| Proteção contra alteração indevida de papel | Testada |
| Painel operacional | Pendente |
| Listagem de solicitações | Pendente |
| Aprovação comercial | Pendente |
| Rejeição comercial | Pendente |
| Revisão de estabelecimentos | Pendente |
| Registro operacional das decisões | Pendente |
| Validação ponta a ponta | Pendente |

A aprovação visual das interfaces anteriores
não equivale à homologação funcional
do módulo na versão 2.0.

## 55. Testes do módulo administrativo

| Cenário | Situação |
|---|---|
| Determinação das permissões administrativas | Testada |
| Proteção de campos privilegiados | Testada |
| Painel administrativo operacional | Pendente |
| Gerenciamento de papéis | Pendente |
| Proteção operacional do último administrador | Pendente de validação na arquitetura atual |
| Consulta de auditoria | Pendente |
| Revogação associada à alteração de privilégios | Pendente de integração operacional |
| Validação ponta a ponta | Pendente |

As estruturas existentes
não representam a conclusão
dos fluxos administrativos.

## 56. Testes de funcionalidades externas

| Funcionalidade | Situação |
|---|---|
| Google OAuth | Não operacional |
| Confirmação de e-mail | Pendente |
| Envio SMTP | Pendente |
| Recuperação de senha | Pendente |
| Redefinição de senha | Pendente |
| Autenticação multifator | Pendente |

Os testes históricos relacionados
a provedores externos
não constituem homologação
dessas funcionalidades na versão atual.

## 57. Testes de privacidade

Os controles técnicos avaliados
incluem mecanismos relacionados a:

- Autenticação.
- Proteção de credenciais.
- Sessões.
- Controle de permissões.
- Isolamento entre usuários.
- Consulta de dados pessoais.
- Atualização de perfil.
- Registro de aceite dos termos.
- Bloqueios de disponibilidade.

Permanecem pendentes:

- Avaliação jurídica integral.
- Procedimento completo de atendimento
  aos direitos dos titulares.
- Política definitiva de retenção.
- Exclusão de conta pela interface.
- Plano de resposta a incidentes.
- Revisão integral dos fornecedores externos.

Os testes técnicos não constituem
certificação de conformidade com a LGPD.

## 58. Testes de publicação

A versão 2.0 ainda não foi homologada
em hospedagem independente.

Após a publicação,
deverão ser avaliados:

- Disponibilidade do domínio.
- Certificado HTTPS.
- Carregamento do frontend.
- Disponibilidade da API.
- Conexão com PostgreSQL.
- Aplicação das migrações.
- Configuração das variáveis.
- Proteção dos cookies.
- Verificação de origem.
- Bloqueios de privacidade.
- Recursos estáticos.
- Persistência dos dados.
- Comportamento após reinício.
- Tratamento de indisponibilidade.

A habilitação pública da autenticação
depende de autorização
e das condições de segurança e privacidade.

## 59. Registro de evidências

As evidências devem ser produzidas
somente após execução real
dos procedimentos correspondentes.

Cada evidência deverá registrar,
quando aplicável:

- Identificador do teste.
- Data e horário.
- Versão da aplicação.
- Commit, quando disponível.
- Ambiente utilizado.
- Procedimento executado.
- Resultado esperado.
- Resultado observado.
- Situação final.
- Captura de tela ou registro técnico.
- Limitações identificadas.

Não atribuir identificadores Git
a versões que ainda não possuem
commit confirmado.

## 60. Modelo de registro individual

| Campo | Preenchimento |
|---|---|
| Identificador | A definir |
| Data | Data da execução |
| Funcionalidade | Recurso avaliado |
| Ambiente | Local ou publicado |
| Versão | Versão efetivamente utilizada |
| Pré-condições | Configuração necessária |
| Procedimento | Ações executadas |
| Resultado esperado | Comportamento previsto |
| Resultado observado | Comportamento verificado |
| Situação | Aprovado, reprovado ou não executado |
| Evidência | Registro correspondente |
| Observações | Limitações ou ocorrências |

O modelo deve ser preenchido
com informações reais.

## 61. Proteção das evidências

Não devem ser publicados:

- Senhas.
- Tokens de autenticação.
- Cookies de sessão.
- Tokens CSRF.
- Hashes de credenciais.
- Chaves privadas.
- Credenciais do PostgreSQL.
- Arquivos .env reais.
- Dados pessoais desnecessários.
- Exportações integrais de contas.

Capturas de tela devem ocultar
informações sensíveis.

As demonstrações acadêmicas
devem utilizar contas fictícias.

## 62. Critérios de aceitação local

Os critérios de validação
dos fluxos principais incluem:

- Aplicação disponível localmente.
- Catálogo público carregado.
- Cadastro funcional.
- Login funcional.
- Sessão persistente.
- Logout funcional.
- Perfil pessoal disponível.
- Atualização de perfil persistida.
- Solicitação comercial persistida.
- Separação do banco de testes.
- Migrações aplicadas.
- Ausência de falhas
  na última execução consolidada.

Esses critérios foram atendidos
nos cenários locais registrados.

Não representam aceitação integral
de todos os requisitos do projeto.

## 63. Rastreabilidade acadêmica

Os testes deverão ser relacionados
aos artefatos oficiais do projeto:

- Requisitos funcionais.
- Requisitos não funcionais.
- Casos de uso.
- Regras de negócio.
- Processos operacionais.
- Critérios de aceitação.

A documentação acadêmica contempla
casos de uso identificados entre:

    UC-001 e UC-042

E regras de negócio identificadas entre:

    RN-001 e RN-030

A correspondência individual
entre testes e identificadores oficiais
deverá ser estabelecida
mediante revisão dos documentos aprovados.

Não atribuir identificadores
sem verificar sua correspondência real.

## 64. Testes e feedback de usuários

Os testes técnicos não substituem
a avaliação do produto
por usuários reais.

A entrega acadêmica deverá contemplar
a coleta de feedback prevista
no Exercício 4.

Entre os aspectos que podem
ser avaliados estão:

- Facilidade de navegação.
- Clareza das informações.
- Utilidade dos conteúdos.
- Organização das categorias.
- Experiência visual.
- Facilidade de utilização.
- Sugestões de melhoria.

Os resultados deverão ser registrados
de acordo com as avaliações reais.

Os refinamentos correspondentes
deverão ser documentados
no Exercício 5.

## 65. Limitações da avaliação

A última execução consolidada
não comprova:

- Cobertura integral do código.
- Ausência absoluta de vulnerabilidades.
- Funcionamento em todos os navegadores.
- Funcionamento em todos os dispositivos.
- Desempenho sob carga elevada.
- Conformidade jurídica integral.
- Conclusão dos módulos privilegiados.
- Funcionamento de provedores externos.
- Homologação em produção.
- Aprovação de todos os requisitos acadêmicos.

Os resultados devem ser interpretados
dentro do escopo efetivamente avaliado.

## 66. Comparação com a arquitetura anterior

| Critério | Relatório original | Rota do Sol 2.0 |
|---|---|---|
| Banco de testes | SQLite temporário | PostgreSQL real nos testes operacionais |
| Autenticação | JWT e provedor controlado | Autenticação própria |
| Provedor externo | Preparado | Não necessário ao fluxo atual |
| Testes aprovados | 26 | 214 |
| PostgreSQL real | Não executado | Validado |
| Migrações | Validação temporária | Aplicadas em PostgreSQL |
| Validação manual | Pendente | Principais fluxos validados |
| Perfil pessoal | Arquitetura anterior | Integrado |
| Solicitação comercial | Não contemplada naquele relatório | Validada |
| Publicação independente | Pendente | Pendente |

A comparação representa
a evolução das implementações.

As suítes possuem escopos distintos.

## 67. Preservação dos registros históricos

O documento original foi destinado
à preservação em:

    [arquivo historico externo]

O registro contém:

- Resultado histórico de 26 testes.
- Validação criptográfica JWT.
- Utilização de chaves RSA de teste.
- Fixtures de provedor externo.
- Limitações do PostgreSQL.
- Migrações em SQLite.
- Roteiro manual anterior.
- Pendências de autenticação externa.

Esses resultados permanecem válidos
como registros da etapa original.

Não devem ser apresentados
como resultados atuais da versão 2.0.

## 68. Procedimento para a defesa técnica

Durante a apresentação acadêmica,
poderão ser demonstrados:

1. Estrutura do projeto.
2. Banco PostgreSQL.
3. Migrações Alembic.
4. Portal turístico.
5. Cadastro de conta fictícia.
6. Login.
7. Persistência da sessão.
8. Atualização de perfil.
9. Solicitação comercial.
10. Consulta dos dados persistidos.
11. Execução da suíte de testes.
12. Resultados e limitações.

A demonstração deverá priorizar
as funcionalidades efetivamente concluídas.

Não apresentar os painéis
de moderação e administração
como módulos operacionais completos.

## 69. Situação consolidada

| Área | Situação |
|---|---|
| Ambiente local | Validado |
| PostgreSQL | Validado |
| Separação dos bancos | Validada |
| Migrações | Aplicadas |
| Catálogo público | Validado localmente |
| Cadastro | Validado |
| Login | Validado |
| Sessões | Validadas |
| Logout | Validado |
| Perfil pessoal | Validado nos cenários registrados |
| Solicitação comercial | Validada |
| Segurança funcional | Testada |
| Concorrência comercial | Testada |
| Testes Python | Executados |
| Testes JavaScript históricos | Não reexecutados |
| Moderação completa | Pendente |
| Administração completa | Pendente |
| Auditoria integral | Pendente |
| Feedback formal de usuários | Pendente |
| Homologação em produção | Pendente |

## 70. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Autenticação](AUTENTICACAO.md)
- [Desenvolvimento local](DESENVOLVIMENTO_LOCAL.md)
- [Decisões arquiteturais](DECISOES_ARQUITETURAIS.md)
- [Relatório de autenticação](RELATORIO_AUTENTICACAO.md)
- [Relatório local](RELATORIO_LOCAL.md)
- [Interações e privacidade](INTERACOES_E_PRIVACIDADE.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Histórico de implementação](HISTORICO_IMPLEMENTACAO.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- [Defesa técnica](DEFESA_AUTENTICACAO.md)
- [Publicação](PUBLICACAO.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- Registro original de testes (arquivado separadamente)
- Índice histórico (arquivado separadamente)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 71. Conclusão verificável

O Rota do Sol 2.0 foi submetido
a testes automatizados
e verificações manuais
em ambiente local.

A última execução consolidada registrou:

    214 passed, 44 skipped, 5 warnings in 22.14s

Não foram registradas falhas
entre os testes executados.

A integração entre frontend,
FastAPI e PostgreSQL
foi demonstrada por operações reais
de cadastro, login, sessões,
logout, atualização de perfil
e solicitação comercial.

Os resultados demonstram
o funcionamento dos cenários
efetivamente avaliados.

Os testes ignorados,
as funcionalidades pendentes
e as limitações de homologação
permanecem explicitamente documentados.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Documentação técnica de testes,
validação e evidências.

**Última atualização:** 04/12/2026.
