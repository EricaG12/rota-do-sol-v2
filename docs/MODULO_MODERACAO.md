
# Módulo de Moderação — Rota do Sol 2.0

## 1. Apresentação

O Módulo de Moderação constitui um componente estratégico da plataforma digital de turismo Rota do Sol 2.0.

Sua finalidade é garantir a qualidade, a integridade e a confiabilidade das informações comerciais disponibilizadas aos visitantes e turistas do município de Saquarema.

O módulo estabelece uma camada de controle entre as informações encaminhadas pelos comerciantes e sua disponibilização pública.

## 2. Objetivos

### 2.1. Objetivo geral

Estabelecer mecanismos de análise, controle e aprovação das informações comerciais submetidas à plataforma.

### 2.2. Objetivos específicos

- Analisar solicitações de acesso comercial.
- Verificar informações encaminhadas pelos comerciantes.
- Aprovar ou rejeitar solicitações comerciais.
- Analisar estabelecimentos submetidos à publicação.
- Verificar a adequação das imagens comerciais.
- Registrar justificativas das decisões.
- Garantir a rastreabilidade das operações.
- Reduzir a publicação de informações inadequadas.
- Contribuir para a confiabilidade da plataforma.
- Preservar a qualidade da experiência turística.

## 3. Justificativa

A disponibilização de informações comerciais sem mecanismos de controle pode comprometer a qualidade e a confiabilidade de uma plataforma turística.

A existência de um módulo de moderação permite estabelecer procedimentos de análise antes da concessão de determinadas permissões e da publicação de conteúdos comerciais.

O moderador atua como responsável pela análise operacional das solicitações e dos conteúdos encaminhados pelos usuários.

Sua atuação deverá respeitar as regras de negócio, as permissões estabelecidas e os requisitos de proteção de dados pessoais.

## 4. Atores envolvidos

| Ator | Participação |
|---|---|
| Visitante | Consulta informações públicas |
| Turista | Solicita autorização comercial |
| Comerciante | Encaminha informações comerciais |
| Moderador | Analisa solicitações e conteúdos |
| Administrador | Supervisiona operações e permissões |

## 5. Identificação técnica do moderador

O papel operacional do moderador é identificado pelo valor:

```text
moderator
```

A arquitetura atual contempla três papéis técnicos:

| Papel | Identificador |
|---|---|
| Turista | tourist |
| Moderador | moderator |
| Administrador | admin |

O acesso comercial constitui uma autorização independente do papel principal da conta.

A solicitação comercial não transforma automaticamente o usuário em moderador ou administrador.

## 6. Permissões

A arquitetura de autorização contempla permissões específicas relacionadas à moderação.

| Permissão | Finalidade |
|---|---|
| commercial_requests_review | Análise de solicitações comerciais |
| establishments_review | Análise de estabelecimentos |

Essas permissões são atribuídas aos papéis `moderator` e `admin` pelo mecanismo de autorização.

A definição das permissões encontra-se implementada no backend.

Entretanto, os endpoints responsáveis pela execução das decisões de moderação ainda não foram integrados à arquitetura operacional da versão 2.0.

### 6.1. Limites de atuação

O moderador não deverá possuir autorização automática para:

- Conceder papéis administrativos.
- Alterar suas próprias permissões.
- Promover usuários a administrador.
- Consultar senhas ou hashes de senhas.
- Consultar identificadores privados de sessão.
- Modificar diretamente estruturas do banco.
- Executar operações reservadas ao administrador.

As permissões `roles_manage` e `administrative_audit_read` são reservadas ao papel `admin`.

## 7. Arquitetura planejada

O módulo deverá integrar as três camadas da arquitetura do Rota do Sol 2.0.

```text
+--------------------------------------+
|         PAINEL DO MODERADOR          |
|       HTML, CSS e JavaScript         |
+--------------------------------------+
                   |
                   | HTTP / JSON
                   |
+--------------------------------------+
|               FASTAPI                |
|                                      |
| Autenticacao                         |
| Autorizacao                          |
| Validacao                            |
| Regras de moderacao                  |
+--------------------------------------+
                   |
                   | SQLAlchemy
                   |
+--------------------------------------+
|              POSTGRESQL              |
|                                      |
| Solicitacoes comerciais              |
| Estabelecimentos                     |
| Imagens                              |
| Eventos e auditoria                  |
+--------------------------------------+
```

A estrutura de persistência e a definição das permissões já fazem parte da arquitetura atual.

A integração operacional do painel e das regras de decisão permanece pendente.

## 8. Interface do moderador

Durante o desenvolvimento anterior do Rota do Sol, foi elaborada uma prévia visual do painel de moderação.

A proposta visual foi aprovada como referência para a continuidade do projeto.

### 8.1. Componentes previstos

- Identificação do moderador autenticado.
- Área de navegação.
- Indicadores de solicitações.
- Listagem de solicitações comerciais.
- Consulta de solicitações pendentes.
- Consulta de informações do solicitante.
- Área de análise.
- Ações de aprovação e rejeição.
- Campo destinado à justificativa.
- Listagem de estabelecimentos submetidos.
- Consulta de informações comerciais.
- Visualização de imagens.
- Mensagens de confirmação e erro.

### 8.2. Estado da interface

A prévia visual foi desenvolvida anteriormente.

Sua integração com os endpoints FastAPI permanece pendente.

A aprovação visual não representa homologação funcional do painel.

## 9. Solicitações de acesso comercial

A solicitação de acesso comercial constitui o primeiro processo relacionado ao módulo de moderação.

O usuário registrado pode solicitar autorização para utilizar as funcionalidades comerciais previstas na plataforma.

### 9.1. Fluxo atualmente implementado

1. O usuário realiza o cadastro.
2. O usuário realiza a autenticação.
3. O usuário acessa sua conta.
4. O usuário solicita acesso comercial.
5. O backend valida a sessão.
6. O backend verifica a existência de solicitação anterior.
7. A solicitação é registrada no PostgreSQL.
8. O estado inicial é definido como pendente.
9. A interface apresenta o estado da solicitação.

Esse fluxo foi validado de ponta a ponta.

### 9.2. Fluxo de moderação previsto

1. O moderador realiza a autenticação.
2. O backend verifica suas permissões.
3. O moderador acessa o painel.
4. O sistema apresenta as solicitações disponíveis.
5. O moderador seleciona uma solicitação.
6. O moderador analisa as informações.
7. O moderador decide pela aprovação ou rejeição.
8. O sistema valida a decisão.
9. O sistema registra a decisão no banco.
10. O sistema atualiza o estado da solicitação.
11. O usuário consulta o resultado em sua conta.

A execução desse fluxo completo permanece pendente de integração.

## 10. Estados da solicitação comercial

| Estado | Identificador | Descrição |
|---|---|---|
| Pendente | pending | Solicitação aguardando análise |
| Aprovada | approved | Autorização comercial concedida |
| Rejeitada | rejected | Autorização comercial não concedida |

### 10.1. Transições previstas

```text
Solicitacao criada
        |
        v
     PENDING
        |
        +-------------------+
        |                   |
        v                   v
    APPROVED             REJECTED
```

A criação da solicitação com estado `pending` encontra-se implementada e validada.

As transições decorrentes das decisões do moderador ainda não estão disponíveis na API operacional da versão 2.0.

## 11. Aprovação comercial

A aprovação comercial deverá ocorrer mediante análise realizada por um usuário autorizado.

### 11.1. Comportamento previsto

- Verificar a identidade do moderador.
- Verificar a permissão de moderação.
- Identificar a solicitação.
- Verificar seu estado atual.
- Verificar a versão da solicitação.
- Registrar a decisão.
- Atualizar o estado para `approved`.
- Registrar o responsável pela análise.
- Registrar a data da decisão.
- Registrar a justificativa correspondente.
- Disponibilizar a autorização comercial.

### 11.2. Resultado esperado

O usuário deverá obter a permissão de acesso comercial sem alteração automática de seu papel principal.

A aprovação comercial não deverá conceder privilégios administrativos.

### 11.3. Situação atual

A verificação da autorização comercial encontra-se implementada.

O comportamento correspondente ao estado aprovado possui cobertura de testes controlados no backend.

A operação de aprovação pelo painel do moderador permanece pendente.

## 12. Rejeição comercial

A rejeição deverá permitir que o moderador registre uma decisão desfavorável à solicitação comercial.

### 12.1. Comportamento previsto

- Verificar a identidade do moderador.
- Verificar suas permissões.
- Identificar a solicitação.
- Verificar seu estado atual.
- Registrar a justificativa.
- Atualizar o estado para `rejected`.
- Registrar o responsável pela decisão.
- Registrar a data da decisão.
- Preservar a rastreabilidade da operação.

### 12.2. Resultado esperado

O usuário deverá permanecer sem autorização comercial.

A decisão deverá respeitar as regras de negócio e os requisitos de privacidade.

### 12.3. Situação atual

O estado rejeitado encontra-se previsto no modelo de dados.

A interface da conta possui tratamento para esse estado.

A operação de rejeição pelo painel permanece pendente de integração.

## 13. Moderação de estabelecimentos

O módulo também contempla a análise de estabelecimentos encaminhados pelos comerciantes.

### 13.1. Informações previstas para análise

- Nome do estabelecimento.
- Categoria.
- Descrição.
- Endereço.
- Telefone.
- Horário de funcionamento.
- Imagens.
- Identificação do responsável.
- Estado da publicação.

### 13.2. Estados dos estabelecimentos

| Estado | Identificador |
|---|---|
| Rascunho | draft |
| Pendente | pending |
| Aprovado | approved |
| Rejeitado | rejected |

### 13.3. Fluxo previsto

```text
DRAFT
  |
  | Envio para analise
  v
PENDING
  |
  +-------------------+
  |                   |
  v                   v
APPROVED           REJECTED
```

O fluxo representa as principais etapas previstas de submissão e análise.

A estrutura de persistência encontra-se implementada.

Os endpoints de gerenciamento e moderação de estabelecimentos ainda não foram integrados à arquitetura operacional da versão 2.0.

## 14. Moderação de imagens

As imagens comerciais deverão integrar o processo de análise dos estabelecimentos.

### 14.1. Critérios previstos

- Relação com o estabelecimento.
- Adequação ao contexto turístico.
- Qualidade suficiente para apresentação.
- Ausência de conteúdo inadequado.
- Respeito aos direitos de utilização.
- Compatibilidade com os formatos permitidos.
- Respeito aos limites técnicos.

### 14.2. Estrutura técnica existente

O esquema de persistência contempla:

| Restrição | Valor |
|---|---|
| Formatos previstos | JPEG, PNG e WebP |
| Tamanho máximo registrado | 5 MiB |
| Largura máxima | 4096 pixels |
| Altura máxima | 4096 pixels |

Essas restrições encontram-se previstas na estrutura de metadados do banco.

A implementação operacional do armazenamento, envio, remoção e moderação das imagens permanece pendente.

## 15. Estrutura do banco de dados

O PostgreSQL contempla estruturas destinadas ao funcionamento futuro do módulo.

### 15.1. Usuários e solicitações comerciais

Tabela:

```text
rota_registered_users
```

Campos relacionados à moderação comercial:

| Campo | Finalidade |
|---|---|
| merchant_request_id | Identificação da solicitação |
| merchant_request_status | Estado da solicitação |
| merchant_request_created_at | Data de criação |
| merchant_request_updated_at | Data de atualização |
| merchant_request_version | Controle de versão |
| merchant_request_reviewed_by | Responsável pela análise |
| merchant_request_reviewed_at | Data da análise |
| merchant_request_review_note | Justificativa da decisão |

### 15.2. Estabelecimentos

Tabela:

```text
rota_establishments
```

A estrutura contempla:

- Identificação do estabelecimento.
- Identificação do proprietário.
- Informações comerciais.
- Estado.
- Controle de versão.
- Registro de informações aprovadas.
- Justificativa da análise.
- Responsável pela análise.
- Data da análise.

### 15.3. Imagens

Tabela:

```text
rota_establishment_images
```

Destinada ao armazenamento de metadados relacionados às imagens comerciais.

### 15.4. Histórico de eventos

Tabela:

```text
rota_establishment_events
```

Destinada ao registro de eventos e alterações relacionados aos estabelecimentos.

### 15.5. Auditoria administrativa

Tabela:

```text
rota_administrative_audit
```

Destinada ao registro de informações relacionadas às operações administrativas e decisões previstas.

A existência dessas tabelas representa a preparação estrutural do sistema.

O registro operacional completo das decisões de moderação ainda depende da integração dos serviços correspondentes.

## 16. Controle de concorrência

O módulo deverá impedir que decisões simultâneas produzam estados inconsistentes.

A arquitetura contempla campos de versionamento relacionados às solicitações comerciais e aos estabelecimentos.

### 16.1. Objetivos

- Evitar decisões duplicadas.
- Identificar alterações concorrentes.
- Impedir sobrescritas indevidas.
- Preservar a integridade dos registros.
- Garantir consistência das transições.

### 16.2. Estado atual

O controle de concorrência na criação de solicitações comerciais encontra-se implementado e testado.

O controle de concorrência aplicado às decisões de moderação permanece pendente de integração operacional.

## 17. Segurança e autorização

As operações de moderação deverão respeitar os mecanismos de segurança da arquitetura atual.

### 17.1. Requisitos

- Sessão autenticada.
- Verificação de identidade.
- Verificação de papel.
- Verificação de permissões.
- Proteção contra CSRF.
- Validação da origem da requisição.
- Validação dos dados recebidos.
- Controle de concorrência.
- Registro das decisões.
- Proteção de dados pessoais.

### 17.2. Restrições

As decisões não deverão ser executadas exclusivamente com base em verificações realizadas pelo frontend.

A autorização definitiva deverá ocorrer no backend.

Usuários sem as permissões necessárias não deverão conseguir executar operações de moderação.

## 18. Privacidade e LGPD

O módulo deverá observar os requisitos aplicáveis da Lei Geral de Proteção de Dados Pessoais.

### 18.1. Diretrizes

- Minimização dos dados apresentados.
- Restrição de acesso.
- Finalidade específica.
- Proteção de informações pessoais.
- Rastreabilidade das operações.
- Retenção adequada.
- Atendimento aos direitos dos titulares.

O moderador deverá ter acesso apenas às informações necessárias ao desempenho de suas responsabilidades.

Senhas, hashes de senhas e identificadores privados de sessão não deverão ser disponibilizados na interface de moderação.

Contato institucional:

tur.rotadosol@gmail.com

## 19. Regras operacionais previstas

As seguintes diretrizes complementam o planejamento do módulo:

- A moderação exige autenticação.
- A moderação exige autorização específica.
- O usuário não pode aprovar sua própria solicitação comercial por meio da interface pessoal.
- A aprovação comercial não concede papel administrativo.
- As decisões devem ser registradas.
- As transições devem respeitar os estados permitidos.
- As informações devem ser validadas no backend.
- As operações devem preservar a integridade dos registros.
- A publicação comercial deve respeitar os critérios estabelecidos.
- Os dados pessoais devem ser protegidos.

Essas diretrizes não substituem a numeração oficial das regras de negócio da documentação acadêmica.

A vinculação aos identificadores RN e UC deverá respeitar os documentos anteriormente aprovados.

## 20. Endpoints atualmente disponíveis

Os seguintes endpoints já integram a arquitetura operacional e possuem relação com o módulo:

| Método | Endpoint | Finalidade |
|---|---|---|
| GET | /api/auth/session | Consulta da sessão |
| GET | /api/me | Identificação do usuário |
| GET | /api/me/permissions | Consulta de permissões |
| GET | /api/me/commercial-request | Consulta da solicitação pessoal |
| POST | /api/me/commercial-request | Criação da solicitação pessoal |
| GET | /api/merchant/access | Verificação do acesso comercial |

Esses endpoints constituem parte da infraestrutura necessária ao módulo.

Não representam uma API completa de moderação.

## 21. Operações pendentes de integração

- Listagem administrativa de solicitações comerciais.
- Consulta de solicitações por moderadores.
- Aprovação de solicitações comerciais.
- Rejeição de solicitações comerciais.
- Listagem de estabelecimentos submetidos.
- Aprovação de estabelecimentos.
- Rejeição de estabelecimentos.
- Registro operacional das justificativas.
- Registro operacional dos eventos.
- Integração do painel com a API.
- Tratamento de conflitos entre decisões.
- Testes de ponta a ponta.

Os contratos definitivos deverão ser estabelecidos mediante análise da implementação anterior e das regras de negócio aprovadas.

## 22. Testes realizados

A versão 2.0 possui testes relacionados à infraestrutura necessária ao módulo.

Entre os comportamentos verificados estão:

- Autenticação.
- Gerenciamento de sessões.
- Consulta de permissões.
- Criação de solicitações comerciais.
- Consulta de solicitações.
- Prevenção de solicitações duplicadas.
- Controle de concorrência na criação.
- Proteção contra alterações indevidas.
- Restrição de acesso comercial.
- Tratamento dos estados aprovado e rejeitado.
- Isolamento entre usuários.
- Proteção contra CSRF.

Os estados aprovado e rejeitado foram avaliados em condições controladas de teste.

Esses testes não equivalem à execução de uma decisão real pelo painel de moderação.

## 23. Testes previstos para conclusão do módulo

| Cenário | Resultado esperado |
|---|---|
| Acesso sem autenticação | Acesso negado |
| Acesso sem permissão | Acesso negado |
| Consulta por moderador autorizado | Consulta permitida |
| Aprovação válida | Estado atualizado |
| Rejeição válida | Estado atualizado |
| Decisão sem justificativa obrigatória | Operação rejeitada |
| Solicitação inexistente | Operação rejeitada |
| Decisão concorrente incompatível | Conflito identificado |
| Tentativa de alteração de papel | Operação negada |
| Registro de decisão | Informação persistida |
| Consulta posterior pelo solicitante | Estado atualizado apresentado |
| Moderação de estabelecimento | Transição válida registrada |

Os cenários desta seção representam testes planejados, ainda não executados integralmente na arquitetura atual.

## 24. Estado de desenvolvimento

Última atualização: 04/12/2026.

| Componente | Situação |
|---|---|
| Planejamento funcional | Realizado |
| Planejamento visual | Realizado |
| Prévia visual do painel | Desenvolvida anteriormente |
| Aprovação visual | Realizada |
| Papel Moderador | Implementado |
| Permissões de moderação | Implementadas |
| Estrutura de persistência | Implementada |
| Recebimento de solicitações | Validado |
| Consulta do estado pessoal | Validada |
| Prevenção de duplicidade | Validada |
| Controle de concorrência na criação | Validado |
| Estados de aprovação e rejeição | Estruturados |
| Endpoints de moderação | Pendentes de integração |
| Aprovação operacional | Pendente |
| Rejeição operacional | Pendente |
| Moderação de estabelecimentos | Pendente |
| Moderação de imagens | Pendente |
| Registro operacional de decisões | Pendente |
| Integração completa do painel | Pendente |
| Homologação de ponta a ponta | Pendente |

## 25. Planejamento de continuidade

A eventual conclusão do módulo deverá considerar as seguintes etapas:

1. Revisão dos contratos anteriores.
2. Revisão das regras de negócio.
3. Implementação dos serviços de moderação.
4. Implementação dos endpoints.
5. Integração dos mecanismos de autorização.
6. Integração do controle de concorrência.
7. Integração dos registros de auditoria.
8. Integração da interface.
9. Execução dos testes automatizados.
10. Validação de ponta a ponta.
11. Revisão de segurança.
12. Homologação funcional.

A execução dessas etapas dependerá de planejamento e autorização específicos.

## 26. Delimitação do MVP atual

O Rota do Sol 2.0 encontra-se em processo de consolidação para entrega acadêmica.

O Módulo de Moderação permanece parcialmente desenvolvido.

As estruturas existentes foram preservadas e documentadas para demonstrar a evolução tecnológica do projeto e permitir eventual continuidade.

A conclusão integral do módulo não integra o conjunto de funcionalidades homologadas localmente para a versão atual.

## 27. Documentação relacionada

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 28. Considerações finais

O Módulo de Moderação representa um componente importante da arquitetura do Rota do Sol 2.0.

O desenvolvimento realizado estabeleceu fundamentos relacionados à autorização, à persistência, ao controle de estados, ao recebimento de solicitações comerciais e ao planejamento visual.

Esses componentes demonstram a preparação estrutural do sistema para a implementação das operações de moderação.

Entretanto, a integração completa dos serviços, das interfaces e dos mecanismos de decisão permanece pendente.

O registro dessas informações garante transparência, rastreabilidade e continuidade técnica.

---

**Projeto:** Rota do Sol 2.0

**Componente:** Módulo de Moderação.

**Instituição:** Universidade de Vassouras.

**Disciplina:** Projeto de Extensão Integrador V.

**Ano:** 2026.

**Situação:** Parcialmente desenvolvido.
