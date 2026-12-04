
# Interações, Segurança e Privacidade — Rota do Sol 2.0

## 1. Apresentação

Este documento apresenta as diretrizes de interação,
segurança, privacidade e tratamento de dados pessoais
adotadas no Rota do Sol 2.0.

A plataforma utiliza uma arquitetura integrada
composta por frontend HTML, CSS e JavaScript,
backend Python com FastAPI e banco PostgreSQL.

As informações apresentadas distinguem
os mecanismos efetivamente implementados
das funcionalidades planejadas
e das obrigações ainda pendentes.

## 2. Objetivos

- Proporcionar uma experiência de utilização intuitiva.
- Preservar a identidade visual aprovada.
- Facilitar a navegação entre funcionalidades.
- Reduzir interações desnecessárias.
- Proteger as informações dos usuários.
- Restringir operações não autorizadas.
- Garantir transparência no tratamento de dados.
- Orientar a adequação à legislação aplicável.
- Documentar limitações e responsabilidades.

## 3. Princípios de interação

A interface deve observar os seguintes princípios:

- Clareza.
- Consistência visual.
- Facilidade de navegação.
- Objetividade.
- Acessibilidade.
- Segurança.
- Transparência.
- Minimização de dados.
- Prevenção de erros.
- Retorno compreensível das operações.

As alterações devem preservar os componentes
visuais anteriormente aprovados,
salvo quando houver necessidade técnica
ou autorização para modificações.

## 4. Evolução das interações

### 4.1. Etapa visual anterior

Em 11/11/2026, a implementação contemplava
interfaces demonstrativas de login e cadastro.

Os campos permitiam interação,
mas não realizavam autenticação real
ou persistência de credenciais.

Os botões de envio permaneciam desativados.

Essa etapa foi utilizada para avaliação
da aparência, navegação e organização
dos formulários.

### 4.2. Rota do Sol 2.0

A arquitetura atual estabelece comunicação
real entre frontend, backend e PostgreSQL.

As funcionalidades disponíveis incluem:

- Cadastro.
- Login.
- Consulta de sessão.
- Identificação do usuário.
- Logout.
- Consulta de perfil.
- Atualização de dados pessoais.
- Solicitação de acesso comercial.
- Consulta do estado da solicitação.

Essas funcionalidades foram integradas
ao ambiente local de desenvolvimento.

## 5. Interações do visitante

O visitante pode utilizar os recursos públicos
sem necessidade de criar uma conta.

Entre os recursos disponíveis estão:

- Consulta de conteúdos turísticos.
- Pesquisa.
- Filtros por categoria.
- Filtros por localização.
- Consulta de praias.
- Consulta de eventos.
- Turismo religioso.
- Gastronomia.
- Hospedagens.
- Área do Surfista.
- Notícias.
- Roteiros turísticos.
- Galeria de imagens.
- Planejamento turístico.
- Alternância de idioma.
- Alternância de tema.
- Consulta das páginas legais.

A autenticação não deve ser exigida
para recursos que não necessitam
da identificação do visitante.

## 6. Navegação e identidade visual

A interface preserva os elementos
de identidade visual da plataforma.

Entre os componentes estão:

- Logotipo institucional do projeto.
- Cabeçalho de navegação.
- Cards turísticos.
- Controles de pesquisa.
- Filtros.
- Preferências de idioma.
- Tema claro e escuro.
- Área de conta.

O acesso à página de conta ocorre
por meio do controle Entrar / Sair.

O encerramento da sessão é realizado
dentro da área de conta.

## 7. Interações de cadastro

O cadastro operacional solicita:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Senha.
- Confirmação da senha.
- Aceite dos termos apresentados.

A interface disponibiliza referências
aos documentos de termos de uso
e política de privacidade.

O backend realiza validação independente
dos dados recebidos.

A validação visual do formulário
não substitui a validação no servidor.

## 8. Validação dos dados de cadastro

| Campo | Regra operacional |
|---|---|
| Nome completo | Entre 2 e 120 unidades UTF-16 |
| Nome de usuário | Entre 3 e 32 caracteres |
| E-mail | Formato válido e limite de 254 caracteres |
| Senha | Entre 15 e 128 unidades UTF-16 |
| Confirmação | Correspondência com a senha |
| Aceite | Obrigatório para o cadastro |
| Versão dos termos | Correspondência com a versão exigida |

O nome de usuário é normalizado
para letras minúsculas.

São permitidos caracteres compatíveis
com as regras de validação estabelecidas,
incluindo letras de a a z,
números e sublinhado.

O nome de usuário e o endereço de e-mail
possuem restrições de unicidade.

A titularidade do endereço de e-mail
ainda não é confirmada por serviço externo.

## 9. Interações de login

O usuário pode autenticar-se utilizando:

- Nome de usuário e senha.
- Endereço de e-mail e senha.

O backend verifica as credenciais
e estabelece uma sessão quando válidas.

Em caso de falha, a interface apresenta
a mensagem retornada pela API.

As mensagens de credenciais inválidas
não devem revelar diretamente
qual informação está incorreta.

## 10. Autenticação externa

A opção visual de autenticação
com Google foi preservada.

Entretanto, permanece desabilitada.

A arquitetura operacional atual
não depende de Google OAuth
ou Supabase Auth.

Não são realizadas autenticações simuladas
por provedores externos.

A implementação dessas integrações
permanece como possibilidade futura.

## 11. Interações do usuário autenticado

Após autenticar-se, o usuário pode:

- Consultar sua identificação.
- Consultar seu papel.
- Consultar seus dados pessoais.
- Atualizar campos permitidos.
- Solicitar acesso comercial.
- Consultar o estado da solicitação.
- Retornar ao portal.
- Encerrar sua sessão.

As operações dependem
de uma sessão válida
e das permissões correspondentes.

## 12. Gerenciamento do perfil pessoal

Os campos disponíveis para edição são:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.

O usuário não pode utilizar
a atualização do perfil para alterar:

- Identificador interno da conta.
- Papel.
- Permissões administrativas.
- Estado da solicitação comercial.
- Hash da senha.
- Informações internas de segurança.

O backend rejeita campos não autorizados.

A alteração do nome completo
foi validada manualmente pela interface
e confirmada no PostgreSQL.

Os demais campos editáveis
foram contemplados pelos testes automatizados.

## 13. Solicitação de acesso comercial

O usuário autenticado pode solicitar
habilitação comercial.

A interface apresenta uma confirmação
antes do envio da solicitação.

Após a criação, o estado inicial é:

    pending

Os estados previstos são:

| Estado | Significado |
|---|---|
| pending | Aguardando análise |
| approved | Solicitação aprovada |
| rejected | Solicitação rejeitada |

A solicitação não concede
automaticamente privilégios comerciais.

A criação de solicitações duplicadas
é impedida pelo backend.

O envio e a persistência da solicitação
foram validados em ambiente local.

A aprovação e rejeição por responsáveis
autorizados permanecem pendentes
na arquitetura atual.

## 14. Interações do comerciante

A habilitação comercial é independente
do papel autenticado da conta.

O comerciante deverá possuir acesso
às funcionalidades comerciais
de acordo com sua autorização.

Entre as funcionalidades previstas estão:

- Cadastro de estabelecimentos.
- Atualização de informações.
- Gerenciamento de fotografias.
- Envio de conteúdos para análise.
- Consulta do estado de revisão.

O gerenciamento comercial completo
ainda não está operacional
na arquitetura FastAPI/PostgreSQL.

## 15. Interações do moderador

O moderador representa um papel
com responsabilidades específicas
de análise e revisão.

Entre suas atribuições previstas estão:

- Analisar solicitações comerciais.
- Aprovar ou rejeitar solicitações.
- Revisar estabelecimentos.
- Analisar informações enviadas.
- Registrar justificativas.
- Preservar a qualidade do catálogo.

As estruturas de papéis,
permissões e persistência
foram preparadas.

As interfaces anteriores receberam
aprovação visual em etapa específica.

Entretanto, o painel operacional
e os fluxos completos de moderação
permanecem pendentes na versão 2.0.

## 16. Interações do administrador

O administrador representa um papel
com privilégios específicos de gestão.

Entre as responsabilidades previstas estão:

- Gerenciamento de privilégios.
- Acompanhamento administrativo.
- Consulta de registros de auditoria.
- Supervisão das operações.
- Controle de atribuição de papéis.

Não existe administrador padrão
com credenciais predefinidas.

A existência de estruturas administrativas
no banco não representa
a conclusão do módulo.

O painel administrativo completo
permanece pendente.

## 17. Controle de acesso

Os papéis operacionais são:

    tourist
    moderator
    admin

O visitante representa uma condição
de acesso não autenticado.

A habilitação comercial é independente
dos papéis armazenados.

O backend consulta as permissões
associadas à identidade autenticada.

Informações enviadas pelo navegador
não constituem autorização suficiente
para operações privilegiadas.

## 18. Comunicação entre frontend e backend

A comunicação utiliza requisições HTTP
e dados estruturados em JSON.

O arquivo:

    dist/auth-client.js

centraliza as principais operações
relacionadas à conta.

O arquivo:

    dist/account.js

controla as interações da interface.

As operações são processadas
pelos módulos correspondentes
do backend FastAPI.

O frontend não possui acesso direto
às credenciais do PostgreSQL.

## 19. Retorno das operações

A interface deve apresentar informações
compreensíveis sobre o resultado
das solicitações realizadas.

Entre as situações contempladas estão:

- Cadastro concluído.
- Credenciais inválidas.
- Campos inválidos.
- Conflitos de unicidade.
- Sessão expirada.
- Operação não autorizada.
- Perfil atualizado.
- Solicitação comercial enviada.
- Solicitação já existente.
- Indisponibilidade do serviço.

A confirmação de sucesso deve depender
da resposta efetiva do backend.

Mensagens de sucesso não devem
simular operações que não foram realizadas.

## 20. Proteção das credenciais

As senhas são protegidas
pelo algoritmo Argon2id.

O sistema não armazena senhas
em texto simples.

A configuração operacional utiliza:

| Parâmetro | Valor |
|---|---:|
| Custo de tempo | 2 |
| Custo de memória | 19.456 KiB |
| Paralelismo | 1 |
| Comprimento do hash | 32 bytes |
| Comprimento do salt | 16 bytes |

As credenciais não devem ser incluídas
em respostas da API,
documentos públicos ou evidências acadêmicas.

## 21. Gerenciamento de sessões

Após autenticação válida,
o backend gera um token aleatório
associado à sessão.

O PostgreSQL armazena
o hash SHA-256 desse token.

O navegador recebe a credencial
por meio de um cookie de autenticação.

Nome do cookie:

    __Host-rota_session

A sessão possui duração configurada
de sete dias.

Ela pode ser revogada
antes do término desse período.

## 22. Proteção dos cookies

O cookie de autenticação utiliza:

- HttpOnly.
- Secure.
- SameSite=Lax.
- Path=/.
- Prazo de validade definido.

O atributo HttpOnly restringe
o acesso direto ao cookie
por código JavaScript.

O atributo Secure estabelece
a utilização de transporte seguro,
observadas as particularidades
do ambiente local de desenvolvimento.

A publicação externa deverá utilizar HTTPS.

## 23. Proteção contra CSRF

As operações autenticadas de escrita
utilizam controles contra
Cross-Site Request Forgery.

Entre os mecanismos estão:

- Validação da sessão.
- Verificação da origem.
- Verificação do contexto da requisição.
- Validação do token CSRF.

O frontend envia o token
por meio do cabeçalho:

    X-CSRF-Token

O token CSRF não substitui
a credencial de autenticação.

## 24. Limitação de tentativas

O sistema utiliza controles persistentes
para reduzir tentativas automatizadas
de cadastro e autenticação.

### 24.1. Cadastro

Janela de controle de 15 minutos:

| Controle | Limite |
|---|---:|
| Global | 100 |
| Por endereço IP | 5 |

### 24.2. Login

Janela de controle de 15 minutos:

| Controle | Limite |
|---|---:|
| Global | 300 |
| Por endereço IP | 20 |
| Por identificador | 10 |

Esses mecanismos contribuem
para reduzir abusos,
mas não eliminam todos os riscos
relacionados à autenticação.

## 25. Encerramento da sessão

O logout realiza a revogação
da sessão correspondente no PostgreSQL.

O cookie de autenticação
também é removido pelo backend.

Uma sessão revogada não deve
autorizar novas operações protegidas.

Fechar o navegador não equivale
necessariamente à realização de logout.

## 26. Armazenamento no navegador

A plataforma utiliza mecanismos
de armazenamento no navegador
para determinados recursos públicos
e preferências de apresentação.

Entre as finalidades estão:

- Preferência de idioma.
- Preferência de tema.
- Recursos locais do catálogo,
  conforme a implementação existente.

A credencial operacional de sessão
não é armazenada pelo cliente
em localStorage ou sessionStorage.

O token CSRF utilizado pelo cliente
permanece em memória durante sua utilização.

O preenchimento de formulários
pode depender de recursos nativos
do navegador.

Não existe garantia de recuperação
dos campos após atualização,
fechamento da página ou navegação.

## 27. Proteção das respostas HTTP

As operações relacionadas à conta
utilizam mecanismos destinados
a reduzir exposição indevida
de informações.

Entre os controles implementados estão:

- Cache-Control com no-store.
- Restrições de interpretação de conteúdo.
- Política de referência no-referrer.
- Respostas limitadas aos campos necessários.
- Bloqueio de rotas privadas descontinuadas.

A configuração de cabeçalhos
deverá ser novamente avaliada
antes da publicação independente.

As políticas CSP utilizadas
na etapa exclusivamente visual
não devem ser consideradas automaticamente
vigentes na arquitetura atual.

## 28. Lei Geral de Proteção de Dados

O tratamento de dados pessoais
deve observar a Lei nº 13.709/2018,
Lei Geral de Proteção de Dados Pessoais.

Entre os princípios relevantes estão:

- Finalidade.
- Adequação.
- Necessidade.
- Livre acesso.
- Qualidade dos dados.
- Transparência.
- Segurança.
- Prevenção.
- Não discriminação.
- Responsabilização e prestação de contas.

A existência de mecanismos técnicos
não representa, isoladamente,
conformidade integral com a legislação.

## 29. Inventário de dados tratados

### 29.1. Identificação pessoal

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Identificador interno da conta.

### 29.2. Autenticação e segurança

- Hash da senha.
- Hash dos tokens de sessão.
- Datas de criação e expiração.
- Informações de revogação.
- Contadores e identificadores
  relacionados aos limites de tentativas.

### 29.3. Gerenciamento da conta

- Papel autenticado.
- Data de criação.
- Data de atualização.
- Versão dos termos aceitos.
- Data do aceite.

### 29.4. Solicitação comercial

- Identificador da solicitação.
- Estado da solicitação.
- Data de criação.
- Data de atualização.

O esquema também contempla campos
destinados à futura revisão comercial
e auditoria administrativa.

A existência desses campos não significa
que todos os respectivos tratamentos
estejam atualmente operacionais.

## 30. Finalidades do tratamento

| Informação | Finalidade |
|---|---|
| Nome completo | Identificação da conta |
| Nome de usuário | Identificação e autenticação |
| E-mail | Identificação e autenticação |
| Hash da senha | Verificação segura da credencial |
| Sessão | Manutenção do acesso autenticado |
| Papel | Controle de autorização |
| Aceite dos termos | Registro da versão aceita |
| Solicitação comercial | Gerenciamento do pedido de habilitação |
| Limites de tentativas | Prevenção de abuso |

As finalidades devem ser revisadas
sempre que novas funcionalidades
ou tratamentos forem incorporados.

## 31. Minimização dos dados

O projeto deve limitar a coleta
às informações necessárias
para suas funcionalidades.

O cadastro operacional não exige:

- CPF.
- RG.
- Endereço residencial.
- Dados bancários.
- Informações de cartão.
- Dados de saúde.
- Informações biométricas.

A inclusão de novos campos
deverá ser fundamentada
por necessidade funcional
e avaliação de privacidade.

## 32. Bases legais

O tratamento de dados pessoais
deve possuir fundamento jurídico
adequado às respectivas finalidades.

A definição das bases legais
deverá considerar, quando aplicável:

- Execução de contrato ou procedimentos
  preliminares relacionados.
- Cumprimento de obrigação legal.
- Legítimo interesse,
  mediante avaliação apropriada.
- Consentimento,
  quando constituir a base adequada.

O aceite dos termos de uso
não deve ser confundido
com consentimento genérico
para qualquer tratamento de dados.

A definição definitiva das bases legais
permanece sujeita à revisão responsável.

## 33. Responsabilidades de privacidade

A organização interna do projeto
contempla responsabilidades
gerenciais e operacionais.

| Responsabilidade | Identificação |
|---|---|
| Responsabilidade gerencial | Erica Graciano |
| Responsabilidade operacional | Renan Souza |
| Decisões relacionadas à privacidade | Em conjunto |

A identificação interna dos responsáveis
não substitui a definição jurídica
do controlador dos dados pessoais.

A identificação formal do controlador
e as atribuições legais correspondentes
deverão ser consolidadas
antes da habilitação pública
das funcionalidades autenticadas.

## 34. Canal de contato

O canal de contato definido
para o projeto é:

    tur.rotadosol@gmail.com

Esse endereço constitui uma referência
para comunicação relacionada à plataforma.

Deverá ser estabelecido um procedimento
para recebimento, análise e resposta
às solicitações dos titulares.

A existência do endereço eletrônico
não comprova, isoladamente,
a operacionalização integral
desse atendimento.

## 35. Direitos dos titulares

O tratamento de dados deverá observar
os direitos previstos na legislação,
quando aplicáveis.

Entre eles estão:

- Confirmação da existência de tratamento.
- Acesso aos dados.
- Correção de informações.
- Anonimização, bloqueio ou eliminação,
  nas hipóteses legais.
- Portabilidade, conforme regulamentação.
- Informações sobre compartilhamento.
- Revogação do consentimento,
  quando aplicável.
- Informações sobre as consequências
  da negativa de consentimento.

A consulta e atualização de parte
dos dados pessoais já estão disponíveis
na área de conta.

Os demais procedimentos de atendimento
aos direitos dos titulares
permanecem pendentes de consolidação.

## 36. Retenção e eliminação

Os dados pessoais devem ser mantidos
pelo período necessário
ao cumprimento de suas finalidades,
observadas as hipóteses legais
de conservação.

A política definitiva de retenção
deverá estabelecer:

- Categorias de dados.
- Finalidades.
- Prazos de conservação.
- Critérios de eliminação.
- Tratamento de contas inativas.
- Tratamento de sessões expiradas.
- Tratamento de registros de segurança.
- Retenção de auditorias.
- Tratamento de cópias de segurança.

O prazo de validade de uma sessão
não equivale ao prazo de retenção
de todos os dados associados à conta.

Não foi estabelecido neste documento
um prazo definitivo de retenção
sem aprovação correspondente.

## 37. Compartilhamento de dados

A arquitetura operacional atual
utiliza PostgreSQL local
para armazenamento dos dados da conta.

O fluxo de autenticação não depende
de provedor externo de identidade.

A futura contratação de hospedagem
ou banco de dados remoto deverá considerar:

- Identificação dos fornecedores.
- Responsabilidades contratuais.
- Segurança das informações.
- Localização do processamento.
- Eventuais transferências internacionais.
- Condições de retenção e eliminação.
- Transparência perante os titulares.

Recursos turísticos externos,
como mapas, previsões e links,
também deverão ser considerados
na avaliação de privacidade.

## 38. Termos de uso

A plataforma disponibiliza
uma página de termos de uso:

    /terms.html

O cadastro operacional exige
a indicação de aceite
e a versão correspondente.

A versão exigida atualmente
pelo backend é:

    2026-11-11-minuta-v2

O aceite é registrado no banco
juntamente com sua data.

A existência desse registro
não comprova aprovação jurídica
definitiva do documento.

## 39. Política de privacidade

A plataforma disponibiliza
uma página de política de privacidade:

    /privacy.html

O documento deverá apresentar
informações claras sobre:

- Identificação do controlador.
- Canal de contato.
- Categorias de dados tratados.
- Finalidades.
- Bases legais.
- Compartilhamento.
- Retenção.
- Direitos dos titulares.
- Medidas de segurança.
- Procedimentos de atendimento.

A abertura da página foi verificada
durante a validação manual do portal.

A revisão integral de seu conteúdo
e sua adequação à arquitetura atual
deverão ser confirmadas separadamente.

## 40. Bloqueios de privacidade

A arquitetura contempla variáveis
destinadas ao controle da disponibilidade
das funcionalidades autenticadas.

Entre elas estão:

    PRIVACY_READY
    PRIVACY_CONTROLLER
    PRIVACY_CONTACT
    AUTH_ENABLED
    REGISTRATION_ENABLED
    SITES_DEV_PREVIEW

A habilitação pública depende
das condições previstas
pelos controles operacionais.

A identificação do controlador
e o canal de contato
devem ser devidamente configurados.

Não habilitar a condição de prontidão
de privacidade sem a avaliação
e autorização correspondentes.

## 41. Ambiente controlado de desenvolvimento

A validação local utiliza
configuração específica:

    AUTH_ENABLED=development
    REGISTRATION_ENABLED=development
    SITES_DEV_PREVIEW=1

Essa configuração é destinada
a testes em endereço de loopback.

O ambiente de desenvolvimento
deve utilizar dados fictícios.

A configuração de desenvolvimento
não deve ser utilizada
como substituição dos controles
necessários à publicação pública.

## 42. Separação dos ambientes

O projeto utiliza dois bancos:

    rota_do_sol
    rota_do_sol_test

Os ambientes possuem usuários
e permissões de conexão separados.

Essa organização reduz o risco
de alterações indevidas
nos dados operacionais
durante testes automatizados.

Dados pessoais reais não devem
ser utilizados desnecessariamente
nas suítes de testes.

## 43. Proteção de configurações sensíveis

Não devem ser publicados:

- Arquivos .env reais.
- Senhas do PostgreSQL.
- Tokens de autenticação.
- Chaves privadas.
- Hashes de credenciais.
- Exportações com dados pessoais.
- Backups sensíveis.
- Logs com informações privadas.

O arquivo .env.example
deve conter somente valores
demonstrativos.

O arquivo .gitignore estabelece
exclusões destinadas ao versionamento.

A revisão dos arquivos versionados
deverá ocorrer antes da publicação
do repositório.

## 44. Incidentes de segurança

A continuidade do projeto deverá
estabelecer procedimentos para:

- Identificação de incidentes.
- Registro das ocorrências.
- Avaliação de impacto.
- Contenção.
- Correção.
- Recuperação.
- Preservação de evidências.
- Comunicação aos responsáveis.
- Avaliação das obrigações legais
  de comunicação aos titulares e à ANPD.

Não existe, nesta etapa,
um plano integral de resposta
a incidentes homologado.

## 45. Acessibilidade

A interface deve considerar:

- Identificação dos campos.
- Legibilidade.
- Contraste.
- Navegação por teclado.
- Indicação de foco.
- Mensagens compreensíveis.
- Organização semântica.
- Adaptação a diferentes telas.
- Identificação de controles desabilitados.

As verificações históricas
incluíram navegação por teclado
e inspeção de diferentes larguras.

A versão atual recebeu validações
manuais dos principais fluxos.

Entretanto, não foi realizada
auditoria integral de acessibilidade
da arquitetura atual.

Não é possível declarar conformidade
com um nível específico das WCAG
sem avaliação correspondente.

## 46. Responsividade

A plataforma utiliza recursos CSS
destinados à adaptação da interface
a diferentes dimensões de tela.

Foram preservados os componentes
visuais anteriormente aprovados.

A etapa histórica incluiu inspeções
em largura de 390 pixels.

Essa evidência pertence
à implementação anterior.

A validação completa da versão 2.0
em aparelhos físicos e diferentes
navegadores permanece pendente.

## 47. Validação manual atual

Foram realizadas verificações
em navegador e PostgreSQL local.

| Funcionalidade | Resultado |
|---|---|
| Portal turístico | Validado localmente |
| Cadastro | Validado |
| Login | Validado |
| Persistência da sessão | Validada |
| Logout | Validado |
| Atualização do nome completo | Validada |
| Solicitação comercial | Validada |
| Persistência no PostgreSQL | Validada |
| Tema claro e escuro | Verificados |
| Português e inglês | Verificados |
| Abertura dos documentos legais | Verificada |

Os resultados correspondem
aos cenários efetivamente examinados.

Não representam homologação jurídica
ou auditoria integral de segurança.

## 48. Testes automatizados

Última execução consolidada:

    04/12/2026

| Indicador | Resultado |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Tempo de execução | 22,14 segundos |

Entre os cenários contemplados estão:

- Validação de cadastro.
- Autenticação.
- Sessões.
- Revogação.
- Expiração.
- Controle de permissões.
- Proteção contra CSRF.
- Isolamento entre contas.
- Atualização de perfil.
- Conflitos de unicidade.
- Solicitações comerciais.
- Concorrência.
- Bloqueios de privacidade.

Os 46 testes específicos
de perfil e acesso comercial
estão incluídos nos 214 aprovados.

A suíte JavaScript histórica
não foi reexecutada
na última consolidação.

## 49. Preservação das evidências históricas

O registro original da etapa visual
de 11/11/2026 foi preservado em:

    [arquivo historico externo]

O documento contém evidências
relacionadas à interface anterior,
incluindo:

- Sete testes Node/Miniflare aprovados.
- Verificações de formulários.
- Navegação entre páginas.
- Interação com campos.
- Aceite visual.
- Navegação por teclado.
- Inspeção de diferentes larguras.
- Verificação de temas.
- Restrições de envio de dados.

Esses resultados não devem ser somados
aos testes atuais ou apresentados
como validações da arquitetura 2.0.

## 50. Situação dos mecanismos de privacidade

| Componente | Situação |
|---|---|
| Proteção de senhas | Implementada |
| Sessões protegidas | Implementadas |
| Controle de permissões | Implementado |
| Proteção CSRF | Implementada |
| Limitação de tentativas | Implementada |
| Consulta de dados pessoais | Implementada |
| Atualização de perfil | Implementada |
| Registro de aceite | Implementado |
| Canal de contato | Definido |
| Página de termos | Disponível |
| Página de privacidade | Disponível |
| Identificação formal do controlador | Pendente |
| Bases legais definitivas | Pendentes |
| Política de retenção | Pendente |
| Atendimento integral aos titulares | Pendente |
| Exclusão de conta pela interface | Pendente |
| Confirmação de e-mail | Pendente |
| Recuperação de senha | Pendente |
| Autenticação multifator | Pendente |
| Plano de resposta a incidentes | Pendente |
| Auditoria jurídica | Pendente |
| Auditoria de segurança | Pendente |
| Auditoria de acessibilidade | Pendente |
| Validação em produção | Pendente |

## 51. Diretrizes para publicação

A publicação independente
deverá considerar:

- Configuração segura do ambiente.
- Utilização de HTTPS.
- Proteção das credenciais.
- Revisão dos controles de origem.
- Configuração adequada do PostgreSQL.
- Revisão dos cabeçalhos de segurança.
- Avaliação dos fornecedores externos.
- Revisão dos documentos legais.
- Identificação formal do controlador.
- Definição das bases legais.
- Definição da política de retenção.
- Validação dos fluxos publicados.

A disponibilização do portal público
não implica autorização automática
para habilitação pública do cadastro.

## 52. Escopo da entrega acadêmica

A versão atual prioriza
a demonstração das funcionalidades
efetivamente implementadas
e validadas localmente.

A documentação deve distinguir:

- Funcionalidades operacionais.
- Funcionalidades parcialmente implementadas.
- Recursos históricos.
- Funcionalidades planejadas.
- Limitações técnicas.
- Pendências jurídicas.
- Resultados de testes.

A entrega acadêmica não representa
certificação de conformidade legal
ou aprovação integral para produção.

## 53. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Autenticação](AUTENTICACAO.md)
- [Desenvolvimento local](DESENVOLVIMENTO_LOCAL.md)
- [Decisões arquiteturais](DECISOES_ARQUITETURAIS.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Histórico de implementação](HISTORICO_IMPLEMENTACAO.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- [Defesa técnica](DEFESA_AUTENTICACAO.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- [Termos de uso](../dist/terms.html)
- [Política de privacidade](../dist/privacy.html)
- Registro original de interações (arquivado separadamente)
- Índice histórico (arquivado separadamente)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 54. Considerações finais

O Rota do Sol 2.0 estabelece
uma arquitetura integrada
para interação, autenticação,
gerenciamento de contas
e persistência de dados.

Os mecanismos implementados
contribuem para a segurança
e a proteção das informações
dos usuários.

A evolução da plataforma deverá
preservar os princípios de necessidade,
transparência, segurança
e responsabilidade no tratamento
de dados pessoais.

As funcionalidades pendentes
e as obrigações legais
deverão permanecer documentadas
até sua efetiva implementação,
avaliação e aprovação.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Documentação técnica de interação,
segurança e privacidade.

**Última atualização:** 04/12/2026.
