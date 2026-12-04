
# Evolução do Projeto — Rota do Sol 2.0

## 1. Apresentação

Este documento apresenta o processo de evolução estrutural,
tecnológica e funcional da plataforma digital de turismo
Rota do Sol, desenvolvida para o município de Saquarema,
no estado do Rio de Janeiro.

O projeto integra as atividades acadêmicas da disciplina
Projeto de Extensão Integrador V (PEI V), da Universidade
de Vassouras.

A evolução do sistema resultou na consolidação de sua
segunda geração, oficialmente denominada Rota do Sol 2.0,
em 04 de dezembro de 2026.

## 2. Histórico do projeto

O Rota do Sol foi concebido com o objetivo de centralizar
informações turísticas, valorizar os atrativos municipais,
promover estabelecimentos comerciais e contribuir para
o desenvolvimento econômico e turístico de Saquarema.

Durante sua trajetória acadêmica, o projeto passou por
diferentes etapas de planejamento, documentação,
prototipação, desenvolvimento e validação.

A evolução para a versão 2.0 representa a consolidação
dos conhecimentos adquiridos durante essas etapas e
a aplicação de uma arquitetura tecnológica estruturada.

## 3. Primeira geração — Rota do Sol

A primeira geração estabeleceu os fundamentos conceituais,
visuais e funcionais da plataforma.

Entre seus principais componentes estavam:

- Identidade visual.
- Logotipo institucional.
- Organização das categorias turísticas.
- Apresentação de praias.
- Turismo religioso.
- Informações gastronômicas.
- Informações de hospedagem.
- Agenda de eventos.
- Área do Surfista.
- Galerias de imagens.
- Pesquisa e filtragem.
- Planejamento de viagens.
- Internacionalização.
- Temas claro e escuro.
- Planejamento dos perfis de acesso.
- Desenvolvimento de componentes de autenticação.
- Planejamento das áreas comerciais e administrativas.

A primeira geração também passou por diferentes
implementações tecnológicas e experimentações
relacionadas à persistência, autenticação e hospedagem.

Essas experiências contribuíram para a identificação
das necessidades de aprimoramento do sistema.

## 4. Motivação para a evolução

A atualização para a versão 2.0 foi motivada pela
necessidade de consolidar uma arquitetura operacional,
organizada, documentada e verificável.

Os principais objetivos da reestruturação foram:

- Aprimorar a organização do código-fonte.
- Consolidar a arquitetura Full Stack.
- Estabelecer integração efetiva entre as camadas.
- Adotar PostgreSQL como banco de dados principal.
- Padronizar os contratos da API.
- Implementar mecanismos de autenticação.
- Implementar gerenciamento de sessões.
- Aprimorar a segurança.
- Estabelecer testes automatizados.
- Separar os ambientes de desenvolvimento e testes.
- Melhorar a documentação técnica.
- Preparar a aplicação para hospedagem independente.
- Facilitar a manutenção e a evolução do sistema.

## 5. Atualização oficial para o Rota do Sol 2.0

| Identificação | Informação |
|---|---|
| Projeto original | Rota do Sol |
| Segunda geração | Rota do Sol 2.0 |
| Identificação documental da versão | 2.0.0 |
| Marco da atualização | 04/12/2026 |
| Marca apresentada ao público | Rota do Sol |
| Arquitetura | Full Stack |
| Backend | Python e FastAPI |
| Frontend | HTML, CSS e JavaScript |
| Banco de dados | PostgreSQL |
| Repositório planejado | rota-do-sol-v2 |
| Diretório planejado | Rota_do_Sol_V2 |
| Situação | MVP validado localmente |

A identificação da versão 2.0 representa a evolução
tecnológica e funcional do projeto.

A data registrada corresponde ao marco de consolidação
e validação local, não à publicação definitiva
em ambiente de produção.

## 6. Evolução da arquitetura

### 6.1. Arquitetura anterior

Ao longo do desenvolvimento, foram utilizadas diferentes
estruturas tecnológicas e mecanismos de persistência.

Entre os componentes anteriores encontram-se:

- Interfaces desenvolvidas em HTML, CSS e JavaScript.
- Implementações experimentais de backend.
- Estruturas locais de persistência.
- Implementações utilizando SQLite.
- Cloudflare Workers.
- Cloudflare D1.
- Componentes de compatibilidade.
- Diferentes abordagens de autenticação.
- Contratos anteriores de comunicação.

Esses componentes constituem parte do histórico
tecnológico do projeto.

### 6.2. Arquitetura operacional da versão 2.0

A versão 2.0 consolida uma arquitetura composta por
três camadas principais.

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
+----------------------------------------+
                    |
                    | SQLAlchemy / Psycopg
                    |
+----------------------------------------+
|             BANCO DE DADOS             |
|               PostgreSQL               |
+----------------------------------------+
```

### 6.3. Camada de apresentação

Responsável pela interface, navegação, formulários,
apresentação das informações e interação com os usuários.

### 6.4. Camada de aplicação

Responsável pelo processamento das requisições,
validação dos dados, autenticação, autorização,
aplicação das regras de negócio e comunicação
com o banco de dados.

### 6.5. Camada de persistência

Responsável pelo armazenamento, recuperação,
relacionamento e integridade dos dados operacionais.

### 6.6. Preservação das implementações anteriores

Os componentes históricos permanecem preservados
para referência técnica e rastreabilidade.

A arquitetura operacional da versão 2.0 utiliza
FastAPI e PostgreSQL como componentes centrais.

A migração dos registros armazenados anteriormente
não foi concluída.

## 7. Evolução do banco de dados

A adoção do PostgreSQL constitui uma das principais
mudanças estruturais da versão 2.0.

### 7.1. Tecnologias utilizadas

- PostgreSQL 17.
- SQLAlchemy.
- Psycopg.
- Alembic.

### 7.2. Separação dos ambientes

Foram configurados dois bancos independentes.

| Ambiente | Banco | Usuário |
|---|---|---|
| Desenvolvimento | rota_do_sol | rota_app |
| Testes | rota_do_sol_test | rota_test |

As permissões de conexão foram configuradas
e verificadas para manter o isolamento entre
os ambientes.

### 7.3. Migrações

A estrutura do banco foi organizada mediante
quatro migrações versionadas.

| Revisão | Finalidade |
|---|---|
| 0001 | Estrutura inicial de conteúdos e perfis |
| 0002 | Proteção de dados privados |
| 0003 | Contas e sessões locais |
| 0004 | Estrutura operacional do sistema |

Revisão validada: `0004 (head)`.

As migrações foram executadas com sucesso
em PostgreSQL real.

### 7.4. Estrutura de persistência

O banco principal possui 15 tabelas, contemplando:

- Catálogo turístico.
- Contas de usuários.
- Sessões.
- Limitação de tentativas.
- Perfis.
- Solicitações comerciais.
- Estabelecimentos.
- Metadados de imagens.
- Histórico de eventos comerciais.
- Estruturas de auditoria administrativa.
- Controle de migrações.

Parte dessas estruturas está destinada a funcionalidades
cuja integração operacional permanece pendente.

## 8. Evolução funcional

### 8.1. Portal turístico

A versão 2.0 preserva as principais funcionalidades
turísticas desenvolvidas anteriormente.

Entre elas:

- Consulta de praias.
- Turismo religioso.
- Gastronomia.
- Área do Surfista.
- Hospedagem.
- Eventos.
- Pesquisa.
- Filtros por categoria.
- Filtros por localização.
- Galerias de imagens.
- Informações de rotas.
- Notícias.
- Planejamento de viagens.
- Português e inglês.
- Temas claro e escuro.

O catálogo principal foi integrado ao PostgreSQL.

Parte das informações detalhadas permanece armazenada
nos arquivos complementares do frontend.

### 8.2. Cadastro de usuários

A versão 2.0 disponibiliza um fluxo operacional
de cadastro integrado ao FastAPI e PostgreSQL.

O cadastro contempla:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.
- Senha.
- Confirmação de senha.
- Aceitação dos termos aplicáveis.
- Validação dos dados.
- Verificação de duplicidade.
- Persistência da conta.

O cadastro foi validado mediante utilização
de dados fictícios no ambiente local.

### 8.3. Autenticação

A autenticação operacional permite:

- Login por nome de usuário.
- Login por endereço de e-mail.
- Validação das credenciais.
- Criação de sessão.
- Consulta da sessão ativa.
- Persistência da autenticação.
- Encerramento da sessão.

Os principais fluxos foram validados pelo navegador.

### 8.4. Gerenciamento de perfil

O usuário autenticado pode consultar e atualizar
seus dados pessoais.

Os campos disponíveis são:

- Nome completo.
- Nome de usuário.
- Endereço de e-mail.

A alteração do nome completo foi validada de ponta
a ponta e confirmada diretamente no PostgreSQL.

Os demais campos possuem cobertura de testes
automatizados no backend.

### 8.5. Solicitação de acesso comercial

A versão 2.0 permite que um usuário registrado
solicite autorização comercial.

O fluxo contempla:

- Identificação do usuário autenticado.
- Criação da solicitação.
- Registro do estado pendente.
- Consulta da situação.
- Prevenção de solicitações duplicadas.
- Persistência no banco de dados.

O envio da solicitação foi validado de ponta a ponta.

A aprovação comercial permanece dependente
da conclusão do módulo de moderação.

## 9. Evolução dos atores do sistema

O projeto contempla cinco atores principais.

| Ator | Responsabilidade |
|---|---|
| Visitante | Consultar informações públicas |
| Turista | Utilizar funcionalidades pessoais |
| Comerciante | Gerenciar informações comerciais autorizadas |
| Moderador | Analisar solicitações e conteúdos |
| Administrador | Gerenciar permissões e operações administrativas |

### 9.1. Visitante

O visitante pode utilizar os recursos públicos
do portal sem possuir uma conta.

O módulo encontra-se funcional.

### 9.2. Turista

O turista possui acesso às funcionalidades
relacionadas à conta pessoal.

Os fluxos de cadastro, autenticação, perfil
e solicitação comercial foram integrados
e validados localmente.

### 9.3. Comerciante

O acesso comercial constitui uma autorização
independente do papel principal da conta.

A versão 2.0 contempla:

- Solicitação de acesso comercial.
- Consulta do estado da solicitação.
- Estrutura de permissões.
- Estrutura de persistência comercial.

A interface completa de gerenciamento de
estabelecimentos permanece pendente de integração.

### 9.4. Moderador

O moderador possui como finalidade analisar
solicitações comerciais e conteúdos submetidos
à moderação.

Durante o desenvolvimento anterior, foi elaborada
e aprovada uma prévia visual do painel de moderação.

A versão 2.0 contempla:

- Definição do papel `moderator`.
- Permissões específicas de moderação.
- Estruturas de persistência.
- Estados de aprovação e rejeição.
- Estruturas destinadas ao registro de decisões.
- Recebimento de solicitações comerciais.

As responsabilidades previstas incluem:

- Consultar solicitações pendentes.
- Aprovar solicitações comerciais.
- Rejeitar solicitações comerciais.
- Analisar estabelecimentos.
- Verificar informações e imagens.
- Registrar justificativas.
- Contribuir para a qualidade dos conteúdos.

O módulo encontra-se parcialmente desenvolvido.

A integração dos endpoints, a execução das decisões
de moderação e os testes completos de ponta a ponta
permanecem pendentes.

### 9.5. Administrador

O administrador possui como finalidade gerenciar
permissões, papéis e operações administrativas.

Durante o desenvolvimento anterior, foi elaborada
e aprovada uma prévia visual do painel administrativo.

A versão 2.0 contempla:

- Definição do papel `admin`.
- Permissões administrativas.
- Estruturas de auditoria.
- Estruturas destinadas ao gerenciamento de papéis.

As responsabilidades previstas incluem:

- Gerenciamento de usuários.
- Gerenciamento de papéis.
- Controle de permissões.
- Consulta de registros de auditoria.
- Supervisão das atividades de moderação.

O módulo encontra-se parcialmente desenvolvido.

Sua integração operacional permanece pendente.

## 10. Evolução da segurança

A versão 2.0 incorpora mecanismos destinados
à proteção das informações e das operações.

### 10.1. Mecanismos implementados

- Proteção de senhas com Argon2id.
- Proteção dos identificadores de sessão.
- Cookies HttpOnly.
- Cookies Secure.
- Política SameSite.
- Proteção contra CSRF.
- Verificação da origem das requisições.
- Limitação de tentativas de autenticação.
- Limitação de tentativas de cadastro.
- Validação dos dados recebidos.
- Controle de permissões.
- Restrições de integridade.
- Isolamento entre usuários.
- Separação entre bancos de desenvolvimento e testes.
- Controle de concorrência.
- Prevenção de solicitações comerciais duplicadas.
- Proteção das variáveis de ambiente.

### 10.2. Limitações

A implementação desses mecanismos não constitui
certificação integral de segurança.

A disponibilização pública depende de revisão
adicional das configurações, da infraestrutura,
dos mecanismos de proteção e das condições
de privacidade.

## 11. Evolução da privacidade

O projeto estabelece como requisito permanente
a observância da Lei Geral de Proteção de Dados
Pessoais, Lei nº 13.709/2018.

Entre as diretrizes estão:

- Minimização da coleta de dados.
- Transparência.
- Finalidade do tratamento.
- Adequação.
- Necessidade.
- Segurança.
- Direitos dos titulares.
- Identificação do controlador.
- Definição das bases legais.
- Retenção e exclusão de dados.
- Canal de atendimento.

A plataforma disponibiliza páginas destinadas
à política de privacidade e aos termos de utilização.

Contato institucional:

tur.rotadosol@gmail.com

A existência desses documentos não representa,
isoladamente, conformidade integral com a legislação.

A autenticação e o cadastro públicos permanecem
condicionados à conclusão das exigências aplicáveis.

## 12. Evolução da qualidade do software

A versão 2.0 estabelece uma abordagem de validação
baseada em testes automatizados e verificações
funcionais de ponta a ponta.

### 12.1. Testes automatizados

Resultado consolidado em 04/12/2026:

| Indicador | Resultado |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Tempo de execução | 22,14 segundos |

Resultado apresentado pelo Pytest:

```text
214 passed, 44 skipped, 5 warnings in 22.14s
```

Todos os testes executados foram aprovados.

Os 44 testes ignorados não são contabilizados
como testes aprovados.

### 12.2. Testes específicos de perfil e acesso comercial

A suíte específica apresentou:

```text
46 passed, 2 warnings in 6.08s
```

Os 46 testes integram o total consolidado
de 214 testes aprovados.

### 12.3. Validação de ponta a ponta

Foram validados os seguintes fluxos:

| Operação | Resultado |
|---|---|
| Inicialização do FastAPI | Validada |
| Conexão com PostgreSQL | Validada |
| Execução das migrações | Validada |
| Inicialização do catálogo | Validada |
| Consulta do catálogo | Validada |
| Cadastro de usuário | Validado |
| Login | Validado |
| Persistência da sessão | Validada |
| Logout | Validado |
| Consulta de perfil | Validada |
| Alteração do nome completo | Validada |
| Persistência da alteração | Validada |
| Solicitação comercial | Validada |
| Persistência do estado pendente | Validada |

As verificações foram realizadas no ambiente local,
utilizando dados fictícios.

### 12.4. Limitações dos testes

Os resultados não representam:

- Cobertura integral do código.
- Ausência garantida de defeitos.
- Auditoria independente de segurança.
- Homologação completa em produção.
- Validação integral dos módulos administrativos.
- Avaliação de todos os requisitos acadêmicos.

A coleta de feedback de usuários reais constitui
uma atividade acadêmica distinta dos testes técnicos.

## 13. Comparação entre as gerações

| Aspecto | Primeira geração | Segunda geração |
|---|---|---|
| Identidade | Rota do Sol | Rota do Sol 2.0 |
| Finalidade turística | Estabelecida | Preservada |
| Identidade visual | Desenvolvida | Preservada |
| Frontend | Desenvolvido | Integrado à arquitetura atual |
| Backend | Diferentes implementações | FastAPI operacional |
| Persistência | Diferentes estruturas | PostgreSQL |
| Migrações | Conforme arquitetura anterior | Alembic |
| Ambientes de banco | Conforme implementação | Desenvolvimento e testes isolados |
| Catálogo | Implementações anteriores | Integração com PostgreSQL |
| Autenticação | Implementações anteriores | Sessões operacionais em FastAPI |
| Perfil | Implementações anteriores | Integrado e validado localmente |
| Solicitação comercial | Desenvolvimento anterior | Integrada e validada localmente |
| Moderação | Planejamento e desenvolvimento anterior | Integração parcial |
| Administração | Planejamento e desenvolvimento anterior | Integração parcial |
| Testes | Registros históricos | 214 testes aprovados na suíte atual |
| Documentação | Desenvolvida ao longo do projeto | Consolidada para a versão 2.0 |
| Hospedagem | Arquitetura anterior | Hospedagem independente pendente |

A comparação evidencia a consolidação da arquitetura
atual, sem desconsiderar as funcionalidades
e os componentes desenvolvidos anteriormente.

## 14. Cronologia da consolidação tecnológica

### Etapa 1 — Planejamento

- Definição do problema.
- Definição dos objetivos.
- Identificação do público-alvo.
- Definição do escopo.
- Levantamento dos requisitos.
- Definição dos atores.
- Modelagem dos casos de uso.

### Etapa 2 — Desenvolvimento da plataforma

- Construção da identidade visual.
- Desenvolvimento das interfaces.
- Organização das categorias turísticas.
- Desenvolvimento dos recursos de navegação.
- Implementação de funcionalidades complementares.

### Etapa 3 — Evolução arquitetural

- Definição da arquitetura Python/FastAPI/PostgreSQL.
- Organização do código.
- Configuração dos ambientes.
- Preparação dos modelos de dados.
- Implementação das migrações.

### Etapa 4 — Integração operacional

- Inicialização do FastAPI.
- Conexão com PostgreSQL.
- Integração do catálogo.
- Integração da autenticação.
- Integração das sessões.
- Integração do perfil.
- Integração da solicitação comercial.

### Etapa 5 — Validação

- Execução das migrações.
- Verificação do isolamento dos bancos.
- Execução dos testes automatizados.
- Validação funcional pelo navegador.
- Confirmação da persistência dos dados.

### Etapa 6 — Consolidação da versão 2.0

- Definição da identificação oficial.
- Atualização dos arquivos README.
- Criação do histórico de versões.
- Documentação da arquitetura.
- Registro das funcionalidades concluídas.
- Registro das funcionalidades pendentes.

### Etapa 7 — Preparação da entrega

Etapa em andamento, contemplando:

- Revisão documental.
- Revisão dos arquivos destinados à publicação.
- Padronização do diretório.
- Publicação no GitHub.
- Preparação da hospedagem independente.
- Coleta de feedback.
- Refinamento do MVP.
- Preparação da apresentação acadêmica.

## 15. Estado atual dos módulos

| Módulo | Situação |
|---|---|
| Portal turístico | Funcional e validado |
| Catálogo | Integrado ao PostgreSQL |
| Cadastro | Validado localmente |
| Autenticação | Validada localmente |
| Sessões | Validadas localmente |
| Área do turista | Funcional |
| Gerenciamento de perfil | Implementado e validado nos fluxos descritos |
| Solicitação comercial | Validada localmente |
| Área do comerciante | Parcialmente desenvolvida |
| Área do moderador | Parcialmente desenvolvida |
| Área do administrador | Parcialmente desenvolvida |
| Auditoria administrativa | Estrutura prevista no banco |
| Autenticação externa | Desabilitada |
| Hospedagem independente | Pendente |

## 16. Funcionalidades pendentes

Permanecem registradas como possibilidades
de evolução futura:

- Integração completa do painel do moderador.
- Integração completa do painel do administrador.
- Aprovação e rejeição de solicitações comerciais.
- Gerenciamento de estabelecimentos.
- Gerenciamento de imagens comerciais.
- Moderação de estabelecimentos.
- Gerenciamento administrativo de papéis.
- Consulta operacional de auditoria.
- Descoberta automática de novos eventos.
- Autenticação por provedores externos.
- Migração de dados anteriores.
- Aprimoramentos adicionais de segurança.
- Adequações necessárias à produção.

A identificação dessas pendências permite
manter a rastreabilidade do escopo original
e das limitações da versão atual.

## 17. Consolidação do MVP

Para a entrega acadêmica da versão 2.0,
foi estabelecido o encerramento da expansão
funcional do MVP.

A prioridade passou a ser a preservação das
funcionalidades existentes, a documentação,
a qualidade técnica e a preparação da entrega.

Essa decisão não representa a conclusão
integral do escopo originalmente planejado.

Os módulos parcialmente desenvolvidos permanecem
documentados para eventual continuidade.

A coleta de feedback poderá identificar ajustes
necessários ao refinamento acadêmico do MVP.

## 18. Entregas acadêmicas

A consolidação do Rota do Sol 2.0 deverá
contribuir para as seguintes atividades:

| Atividade | Objetivo |
|---|---|
| Exercício 4 | Coletar feedback de usuários reais |
| Exercício 5 | Documentar o refinamento |
| Exercício 6 | Entregar o MVP aprimorado e sua descrição |
| Exercício 7 | Apresentar o projeto academicamente |

Os resultados dessas atividades deverão ser
registrados conforme sua realização efetiva.

Os testes técnicos não substituem a coleta
de feedback de usuários reais.

## 19. Documentação relacionada

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- Histórico do projeto (arquivado separadamente)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 20. Considerações finais

A evolução para o Rota do Sol 2.0 representa
um marco importante na trajetória acadêmica
e tecnológica da plataforma.

A consolidação da arquitetura Full Stack,
a integração com PostgreSQL, a implementação
da autenticação operacional, a persistência
dos dados e a execução dos testes automatizados
demonstram o amadurecimento técnico do projeto.

A segunda geração preserva os fundamentos
conceituais e visuais da plataforma original,
ao mesmo tempo que estabelece uma base
tecnológica organizada e verificável.

As funcionalidades ainda não concluídas
permanecem documentadas, garantindo transparência
sobre o estado de desenvolvimento do sistema.

O Rota do Sol 2.0 constitui um MVP funcional
validado em ambiente local, em preparação
para entrega acadêmica e publicação.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Município:** Saquarema — RJ

**Ano:** 2026

**Marco da atualização:** 04/12/2026

**Situação:** Consolidação técnica e acadêmica.
