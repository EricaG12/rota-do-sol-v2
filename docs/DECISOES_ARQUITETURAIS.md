
# Decisões Arquiteturais — Rota do Sol 2.0

## 1. Apresentação

Este documento registra as principais decisões
arquiteturais adotadas durante o desenvolvimento
da plataforma digital de turismo Rota do Sol.

Seu objetivo é apresentar as justificativas técnicas,
as alternativas consideradas, as limitações identificadas
e as soluções adotadas ao longo da evolução do projeto.

As decisões são organizadas de maneira a distinguir
as implementações históricas da arquitetura operacional
consolidada na versão 2.0.

## 2. Objetivos arquiteturais

A arquitetura do projeto foi orientada pelos seguintes
objetivos:

- Separação de responsabilidades.
- Organização modular.
- Integração entre frontend e backend.
- Persistência real de dados.
- Segurança das informações.
- Controle de acesso.
- Facilidade de manutenção.
- Independência tecnológica.
- Rastreabilidade das alterações.
- Possibilidade de expansão.
- Validação por testes automatizados.
- Adequação aos requisitos acadêmicos.
- Proteção dos dados pessoais.

## 3. Registro das decisões arquiteturais

Cada decisão arquitetural recebe um identificador ADR,
correspondente a Architectural Decision Record.

Os identificadores facilitam a consulta,
a manutenção e a rastreabilidade das decisões.

| Identificador | Decisão | Situação |
|---|---|---|
| ADR-001 | Arquitetura Full Stack | Adotada |
| ADR-002 | Python como linguagem do backend | Adotada |
| ADR-003 | FastAPI como framework | Adotada |
| ADR-004 | SQLite temporário | Histórica |
| ADR-005 | PostgreSQL como banco definitivo | Adotada |
| ADR-006 | SQLAlchemy como ORM | Adotada |
| ADR-007 | Alembic para migrações | Adotada |
| ADR-008 | Infraestrutura intermediária Worker/D1/R2 | Histórica |
| ADR-009 | Autenticação própria | Adotada |
| ADR-010 | Argon2id para proteção de senhas | Adotada |
| ADR-011 | Sessões persistentes e cookies | Adotada |
| ADR-012 | Comunicação de mesma origem | Adotada |
| ADR-013 | Controle centralizado de permissões | Adotada |
| ADR-014 | Habilitação comercial independente | Adotada |
| ADR-015 | Controle de concorrência e auditoria | Parcial |
| ADR-016 | Separação dos bancos operacional e de testes | Adotada |
| ADR-017 | Testes automatizados | Adotada |
| ADR-018 | Proteção de dados desde a arquitetura | Adotada |
| ADR-019 | Preservação do frontend | Adotada |
| ADR-020 | Consolidação do Rota do Sol 2.0 | Adotada |
| ADR-021 | Organização da documentação histórica | Adotada |
| ADR-022 | Versionamento e publicação no GitHub | Planejada |
| ADR-023 | Hospedagem independente | Planejada |
| ADR-024 | Congelamento do escopo do MVP | Adotada |

## 4. ADR-001 — Arquitetura Full Stack

### Contexto

O projeto necessita de uma plataforma que apresente
informações turísticas e permita operações autenticadas
com persistência real de dados.

### Decisão

Adotar uma arquitetura Full Stack composta por:

- Camada de apresentação.
- Camada de comunicação HTTP.
- Camada de aplicação.
- Camada de regras de negócio.
- Camada de persistência.

### Justificativa

A separação permite organizar responsabilidades,
reduzir acoplamentos e facilitar a manutenção.

### Situação

Implementada e validada localmente.

## 5. ADR-002 — Python como linguagem do backend

### Decisão

Utilizar Python como linguagem principal
do backend operacional.

### Justificativa

- Legibilidade.
- Organização modular.
- Disponibilidade de bibliotecas.
- Integração com bancos relacionais.
- Suporte a testes automatizados.
- Adequação ao desenvolvimento acadêmico.

### Situação

Adotada na arquitetura atual.

## 6. ADR-003 — FastAPI como framework

### Decisão

Utilizar FastAPI para implementar
a camada de serviços HTTP.

### Justificativa

- Organização de endpoints.
- Validação de requisições.
- Integração com modelos de dados.
- Documentação OpenAPI.
- Suporte a testes.
- Separação entre rotas e serviços.

### Situação

Implementado e validado em ambiente local.

## 7. ADR-004 — SQLite como solução temporária

### Contexto histórico

Em 10/11/2026, limitações do ambiente de desenvolvimento
impediam a utilização direta de uma instância PostgreSQL
por conexão local.

### Decisão histórica

Utilizar SQLite temporariamente por meio do SQLAlchemy,
preservando o planejamento de migração para PostgreSQL.

### Evidências históricas

Naquela etapa foram registrados:

- 41 testes Pytest aprovados.
- 1 teste Node aprovado.
- Execução de migrações em SQLite.
- Geração de SQL compatível com PostgreSQL.

Esses resultados pertencem à implementação anterior.

### Situação atual

O SQLite deixou de constituir o banco operacional
do projeto.

A decisão permanece registrada exclusivamente
para fins de rastreabilidade histórica.

## 8. ADR-005 — PostgreSQL como banco definitivo

### Decisão

Adotar PostgreSQL como banco de dados
da arquitetura operacional do Rota do Sol 2.0.

### Justificativa

- Integridade referencial.
- Restrições de unicidade.
- Transações.
- Controle de concorrência.
- Suporte a tipos estruturados.
- Possibilidade de expansão.
- Compatibilidade com SQLAlchemy e Alembic.

### Implementação

Ambiente local validado com PostgreSQL 17.

Banco operacional:

    rota_do_sol

Banco dedicado aos testes:

    rota_do_sol_test

A aplicação utiliza o driver Psycopg.

### Situação

Implementado e validado com conexões reais,
migrações, consultas e operações persistentes.

## 9. ADR-006 — SQLAlchemy como ORM

### Decisão

Utilizar SQLAlchemy como camada de comunicação
e abstração do banco de dados.

### Justificativa

- Organização dos modelos.
- Gerenciamento de conexões.
- Controle de transações.
- Consultas estruturadas.
- Integração com FastAPI.
- Integração com Alembic.

### Situação

Implementado na arquitetura operacional.

## 10. ADR-007 — Alembic para migrações

### Decisão

Gerenciar as alterações estruturais do banco
por meio de migrações versionadas.

### Migrações existentes

| Revisão | Identificação |
|---|---|
| 0001 | accounts |
| 0002 | private_data |
| 0003 | local_accounts |
| 0004 | operational_schema |

A revisão operacional validada é:

    0004_operational_schema

O banco local possui 15 tabelas,
incluindo estruturas operacionais,
estruturas anteriores preservadas
e controle de versão das migrações.

### Justificativa

A utilização de migrações permite acompanhar
a evolução do esquema e reproduzir sua estrutura
em ambientes devidamente configurados.

### Situação

Implementado e validado em PostgreSQL real.

## 11. ADR-008 — Infraestrutura intermediária

### Contexto histórico

Durante uma etapa anterior, o projeto utilizou
uma infraestrutura intermediária de execução web
com serviços de persistência associados.

### Componentes utilizados

- Worker JavaScript.
- Banco de dados D1.
- Armazenamento de imagens R2.
- Contratos compartilhados de comunicação.
- Camada de compatibilidade.

A arquitetura Python permaneceu preservada
durante essa etapa.

### Evidências históricas

Em 10/11/2026 foram registrados:

- 14 testes D1/Worker aprovados.
- 42 testes Pytest aprovados.
- 1 teste Node aprovado.

Etapas posteriores ampliaram a infraestrutura
de autenticação, perfis, estabelecimentos,
moderação e administração.

### Decisão posterior

Consolidar a arquitetura operacional em:

    FastAPI + PostgreSQL

A infraestrutura intermediária permanece
preservada como referência histórica e técnica.

### Situação

Histórica.

A implementação anterior não deve ser confundida
com as funcionalidades efetivamente disponíveis
no backend Python atual.

### Referências

- Compatibilidade da infraestrutura anterior (arquivado separadamente)
- Camada intermediária implementada (arquivado separadamente)

## 12. ADR-009 — Autenticação própria

### Contexto

Foram consideradas alternativas de autenticação
por provedores externos e mecanismos próprios.

A dependência de um provedor externo exigiria
configuração adicional de identidade,
credenciais, disponibilidade e integração.

### Decisão

Utilizar autenticação própria,
integrada ao FastAPI e ao PostgreSQL.

### Justificativa

- Controle sobre as regras de cadastro.
- Controle sobre o gerenciamento de sessões.
- Integração direta com o banco.
- Independência de provedores externos.
- Possibilidade de testes locais.
- Centralização das permissões.

### Consequências

A aplicação assume a responsabilidade
pela proteção de credenciais,
validação de identidade e gerenciamento de sessões.

A autenticação externa permanece desativada.

### Situação

Implementada e validada localmente.

## 13. ADR-010 — Argon2id para proteção de senhas

### Decisão

Utilizar Argon2id para proteção
das senhas dos usuários.

### Configuração operacional

| Parâmetro | Valor |
|---|---:|
| Custo de tempo | 2 |
| Memória | 19.456 KiB |
| Paralelismo | 1 |
| Comprimento do hash | 32 bytes |
| Comprimento do salt | 16 bytes |

### Justificativa

A proteção por hash especializado reduz
os riscos associados ao armazenamento
de credenciais.

Senhas não devem ser persistidas
em texto simples.

### Situação

Implementada.

## 14. ADR-011 — Sessões persistentes e cookies

### Decisão

Utilizar sessões persistentes no PostgreSQL,
associadas a tokens aleatórios de autenticação.

O banco armazena o hash SHA-256 do token.

O navegador recebe o cookie:

    __Host-rota_session

### Controles adotados

- HttpOnly.
- Secure.
- SameSite=Lax.
- Expiração.
- Revogação.
- Verificação de origem.
- Proteção contra CSRF.

### Justificativa

Permitir o gerenciamento centralizado
das sessões e a revogação de acessos
pelo backend.

### Situação

Implementada e validada localmente.

## 15. ADR-012 — Comunicação de mesma origem

### Decisão

Disponibilizar o frontend e a API
por meio da mesma origem HTTP.

### Justificativa

- Simplificação da integração.
- Gerenciamento consistente dos cookies.
- Redução da necessidade de configurações CORS.
- Controle de origem das requisições.
- Facilidade de execução local.

### Endereço de desenvolvimento

    http://127.0.0.1:8000

A configuração de produção deverá utilizar HTTPS
e respeitar os controles de origem da aplicação.

### Situação

Implementada localmente.

## 16. ADR-013 — Controle centralizado de permissões

### Decisão

Determinar as permissões no backend
a partir da identidade autenticada
e dos dados persistidos no PostgreSQL.

### Papéis operacionais

- tourist
- moderator
- admin

O visitante representa uma condição anônima,
não um papel autenticado.

### Regras

- O cadastro cria exclusivamente contas tourist.
- O frontend não concede privilégios.
- O usuário não pode alterar o próprio papel.
- Não existe administrador padrão automático.
- Operações protegidas dependem de autorização.
- Permissões administrativas não são inferidas
  pela ordem de criação das contas.

### Situação

A estrutura de autorização está implementada.

As operações completas de moderação
e administração permanecem pendentes.

## 17. ADR-014 — Habilitação comercial independente

### Contexto histórico

Uma implementação anterior considerava
a classificação comercial como uma alteração
direta do papel da conta.

### Decisão atual

Separar o papel de autenticação
da habilitação comercial.

O usuário mantém sua identidade
e solicita acesso comercial pela mesma conta.

### Estados previstos

- pending
- approved
- rejected

### Justificativa

- Evitar contas duplicadas.
- Separar responsabilidades.
- Impedir concessão automática de privilégios.
- Permitir análise administrativa.
- Preservar a identidade original.

### Situação

A criação e consulta da solicitação
estão implementadas e validadas.

A aprovação e rejeição por moderadores
ainda não estão operacionais na arquitetura atual.

## 18. ADR-015 — Concorrência, revisão e auditoria

### Contexto

Operações comerciais e administrativas
podem envolver alterações concorrentes
e decisões que exigem rastreabilidade.

### Decisão

Adotar mecanismos de controle transacional,
versionamento de registros e auditoria,
conforme a natureza de cada operação.

### Diretrizes para continuidade

- Controle de versões esperadas.
- Revalidação das permissões.
- Registro de decisões administrativas.
- Preservação de conteúdo aprovado.
- Registro dos responsáveis pelas alterações.
- Prevenção de sobrescritas indevidas.

### Implementação histórica

A arquitetura anterior contemplava snapshots
de estabelecimentos aprovados,
armazenamento separado de imagens,
controle otimista de concorrência
e auditoria de decisões.

### Implementação atual

O PostgreSQL possui estruturas preparadas
para estabelecimentos, imagens, eventos
e auditoria administrativa.

A criação de solicitações comerciais utiliza
controle transacional para evitar duplicidade.

### Situação

Parcialmente implementada.

Os fluxos administrativos completos,
a publicação de snapshots e a moderação
de estabelecimentos permanecem pendentes.

### Referências

- Ciclo comercial anterior (arquivado separadamente)
- Perfis e confirmação de gravação (arquivado separadamente)
- [Módulo de Moderação](MODULO_MODERACAO.md)

## 19. ADR-016 — Separação dos ambientes de banco

### Decisão

Utilizar bancos e usuários distintos
para operações normais e testes automatizados.

| Ambiente | Banco | Usuário |
|---|---|---|
| Desenvolvimento | rota_do_sol | rota_app |
| Testes | rota_do_sol_test | rota_test |

### Controles

- Credenciais independentes.
- Permissões de conexão separadas.
- Restrição de acesso entre os bancos.
- Validação do sufixo _test.
- Esquemas temporários durante os testes.

### Justificativa

Reduzir o risco de alterações indevidas
nos dados operacionais durante a execução
dos testes automatizados.

### Situação

Implementada e validada localmente.

## 20. ADR-017 — Testes automatizados

### Decisão

Utilizar Pytest como ferramenta principal
de validação automatizada do backend.

### Escopo

- Conexão com PostgreSQL.
- Migrações.
- Cadastro.
- Autenticação.
- Sessões.
- Permissões.
- Segurança.
- Perfil pessoal.
- Solicitação comercial.
- Restrições de acesso.
- Concorrência.
- Contratos HTTP.

### Resultado consolidado

Execução realizada em 04/12/2026:

| Indicador | Resultado |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Tempo de execução | 22,14 segundos |

Os resultados históricos de outras arquiteturas
não são somados à suíte atual.

A suíte JavaScript anterior não foi reexecutada
nesta consolidação.

### Situação

Implementada e executada em PostgreSQL real.

## 21. ADR-018 — Proteção de dados desde a arquitetura

### Decisão

Incorporar mecanismos técnicos de proteção
de dados pessoais desde a implementação.

### Diretrizes

- Minimização dos dados coletados.
- Restrição de acesso.
- Proteção de credenciais.
- Controle de sessões.
- Registro de aceite.
- Validação de permissões.
- Proteção contra requisições indevidas.
- Bloqueios condicionados à configuração
  de privacidade.
- Separação entre configurações públicas
  e informações secretas.

### Canal de contato

    tur.rotadosol@gmail.com

### Situação

Controles técnicos implementados.

A revisão jurídica e operacional necessária
à disponibilização pública permanece pendente.

A implementação técnica não constitui,
isoladamente, certificação de conformidade
com a LGPD.

## 22. ADR-019 — Preservação do frontend

### Decisão

Preservar a identidade visual e os componentes
turísticos desenvolvidos nas etapas anteriores,
adaptando a comunicação com o backend atual.

### Tecnologias

- HTML.
- CSS.
- JavaScript.

### Módulos preservados

- Portal turístico.
- Catálogo.
- Praias.
- Área do Surfista.
- Eventos.
- Turismo religioso.
- Gastronomia.
- Hospedagens.
- Preferências de idioma e tema.

### Justificativa

Evitar reconstruções desnecessárias
de componentes anteriormente aprovados.

Concentrar o desenvolvimento na integração
funcional e na persistência real de dados.

### Situação

Frontend integrado ao FastAPI
e validado localmente.

## 23. ADR-020 — Consolidação do Rota do Sol 2.0

### Data

04/12/2026.

### Contexto

A evolução do projeto estabeleceu uma arquitetura
operacional diferente das primeiras implementações.

As alterações envolveram backend, banco de dados,
autenticação, sessões, perfil, segurança,
testes e organização documental.

### Decisão

Identificar a segunda geração do projeto como:

    Rota do Sol 2.0

### Arquitetura consolidada

    Frontend
        HTML + CSS + JavaScript
                |
                v
    Backend
        Python + FastAPI
                |
                v
    Serviços e regras de negócio
                |
                v
    Persistência
        SQLAlchemy + Psycopg
                |
                v
    Banco de dados
        PostgreSQL

### Identificações planejadas

| Elemento | Identificação |
|---|---|
| Projeto | Rota do Sol 2.0 |
| Marca pública | Rota do Sol |
| Versão do projeto | 2.0.0 |
| Diretório principal planejado | Rota_do_Sol_V2 |
| Repositório planejado | rota-do-sol-v2 |
| Banco operacional | rota_do_sol |
| Banco de testes | rota_do_sol_test |

A identificação da versão do projeto
é independente da versão interna da API.

A renomeação física do diretório
e a criação do repositório permanecem pendentes.

### Situação

Identificação e arquitetura adotadas.

## 24. ADR-021 — Organização da documentação histórica

### Decisão

Separar a documentação histórica
da documentação operacional atual.

### Estrutura

    docs/
    |-- [arquivo historico externo]
    |-- evidencias/
    |-- modulos/
    |-- Documentos técnicos atuais

### Resultado da organização

- 26 documentos históricos preservados.
- 1 índice histórico criado.
- 12 documentos técnicos mantidos na raiz de docs.
- Referências relativas corrigidas.
- Nenhum destino inexistente identificado
  na verificação final dos links examinados.

### Justificativa

- Preservar a trajetória do projeto.
- Evitar conflitos entre versões.
- Facilitar a consulta técnica.
- Melhorar a organização acadêmica.
- Manter a rastreabilidade.

### Situação

Organização concluída e validada.

A verificação realizada não contempla
todos os formatos possíveis de referência,
âncoras internas ou links externos.

## 25. ADR-022 — Versionamento e publicação no GitHub

### Decisão

Utilizar Git para controle de versões
e GitHub para armazenamento do repositório.

### Diretrizes

- Preservar o histórico disponível.
- Registrar alterações relevantes.
- Manter documentação atualizada.
- Excluir credenciais do versionamento.
- Revisar arquivos antes da publicação.
- Utilizar um repositório autorizado.
- Evitar sobrescritas indevidas.

### Identificação planejada

    rota-do-sol-v2

### Situação

Planejada.

A publicação do novo repositório
ainda não foi realizada.

## 26. ADR-023 — Hospedagem independente

### Decisão

Planejar a disponibilização do Rota do Sol 2.0
em infraestrutura compatível com FastAPI
e PostgreSQL.

### Requisitos

- Execução de aplicações Python.
- Disponibilidade do PostgreSQL.
- Comunicação HTTPS.
- Configuração segura de variáveis de ambiente.
- Persistência adequada.
- Gerenciamento de domínio.
- Monitoramento operacional.
- Possibilidade de manutenção.
- Proteção das credenciais.

### Limitações atuais

A configuração operacional restringe
a origem da aplicação e as conexões
do PostgreSQL ao ambiente local.

A publicação exige revisão dessas restrições
e dos controles de segurança associados.

### Situação

Planejada.

A infraestrutura definitiva,
o domínio e as condições de publicação
ainda dependem de configuração e validação.

## 27. ADR-024 — Congelamento do escopo do MVP

### Contexto

A etapa atual prioriza a consolidação
do produto mínimo viável e a entrega acadêmica.

### Decisão

Suspender a inclusão de funcionalidades
não indispensáveis à entrega atual.

### Prioridades

- Preservar as funcionalidades validadas.
- Consolidar a documentação.
- Revisar a segurança.
- Organizar o código-fonte.
- Preparar o repositório.
- Viabilizar a publicação.
- Registrar a avaliação dos usuários.
- Preparar a apresentação acadêmica.

### Funcionalidades destinadas à continuidade

- Gerenciamento comercial completo.
- Moderação operacional.
- Administração operacional.
- Aprovação e rejeição comercial.
- Moderação de estabelecimentos.
- Recuperação de senha.
- Confirmação de e-mail.
- Autenticação externa.
- Descoberta automatizada de novos eventos.

### Situação

Adotada para a etapa atual de entrega.

O congelamento do escopo não elimina
as funcionalidades previstas nos requisitos.

As funcionalidades não concluídas
permanecem registradas como pendências.

## 28. Evolução cronológica

### 28.1. Primeiras implementações

- Desenvolvimento do portal turístico.
- Organização dos módulos.
- Definição dos requisitos.
- Construção das interfaces.
- Estruturação da arquitetura inicial.

### 28.2. Desenvolvimento de 10/11/2026

- Utilização temporária de SQLite.
- Preservação da compatibilidade PostgreSQL.
- Desenvolvimento de autenticação local.
- Preparação de integrações externas.
- Implementação de infraestrutura intermediária.
- Execução de testes históricos.

### 28.3. Evolução dos módulos autenticados

- Desenvolvimento do cadastro.
- Desenvolvimento do login.
- Gerenciamento de sessões.
- Organização do perfil pessoal.
- Definição da habilitação comercial.
- Estruturação das permissões.
- Desenvolvimento de mecanismos de moderação
  na arquitetura anterior.

### 28.4. Migração para a arquitetura atual

- Configuração do PostgreSQL real.
- Criação dos bancos separados.
- Aplicação das migrações.
- Integração do catálogo turístico.
- Implementação da autenticação operacional.
- Integração da interface de conta.
- Implementação do perfil pessoal.
- Implementação da solicitação comercial.
- Execução dos testes automatizados.

### 28.5. Consolidação de 04/12/2026

- Adoção da identificação Rota do Sol 2.0.
- Validação integrada do ambiente local.
- Consolidação dos resultados de testes.
- Atualização da documentação técnica.
- Organização dos documentos históricos.
- Correção das referências documentais.
- Preparação para publicação independente.

## 29. Arquitetura operacional atual

    Rota do Sol 2.0
    |
    |-- Frontend
    |   |-- HTML
    |   |-- CSS
    |   |-- JavaScript
    |
    |-- Backend
    |   |-- Python
    |   |-- FastAPI
    |   |-- Rotas HTTP
    |   |-- Serviços
    |   |-- Validações
    |   |-- Segurança
    |
    |-- Persistência
    |   |-- SQLAlchemy
    |   |-- Psycopg
    |   |-- Alembic
    |   |-- PostgreSQL
    |
    |-- Qualidade
    |   |-- Pytest
    |   |-- Banco dedicado de testes
    |   |-- Validação manual
    |
    |-- Documentação
        |-- Técnica
        |-- Histórica
        |-- Modular
        |-- Evidências
        |-- Acadêmica

## 30. Limitações arquiteturais atuais

| Limitação | Situação |
|---|---|
| Configuração restrita ao ambiente local | Existente |
| Hospedagem independente | Pendente |
| HTTPS no ambiente publicado | Pendente |
| Migração de dados da infraestrutura anterior | Pendente |
| Recuperação de senha | Pendente |
| Confirmação de e-mail | Pendente |
| Autenticação externa | Desabilitada |
| Gerenciamento comercial | Parcial |
| Moderação | Parcial |
| Administração | Parcial |
| Auditoria administrativa operacional | Pendente |
| Revisão jurídica para publicação | Pendente |
| Auditoria completa de segurança | Pendente |

Essas limitações devem ser consideradas
nas decisões de publicação e continuidade.

## 31. Rastreabilidade das decisões

As decisões arquiteturais devem ser relacionadas,
quando aplicável, aos seguintes artefatos:

- Requisitos funcionais.
- Requisitos não funcionais.
- Casos de uso.
- Regras de negócio.
- Modelagem de processos.
- Modelagem do banco de dados.
- Contratos da API.
- Código-fonte.
- Testes automatizados.
- Evidências de validação.

Os identificadores ADR não substituem
os identificadores dos requisitos,
casos de uso ou regras de negócio.

A consolidação da matriz de rastreabilidade
acadêmica deverá respeitar os identificadores
anteriormente aprovados.

## 32. Diretrizes para decisões futuras

Novas decisões arquiteturais deverão registrar:

1. Identificador.
2. Data.
3. Contexto.
4. Problema identificado.
5. Alternativas consideradas.
6. Decisão adotada.
7. Justificativa.
8. Consequências.
9. Impactos na segurança.
10. Situação de implementação.
11. Evidências de validação.

Alterações relevantes deverão ser acompanhadas
da atualização dos documentos correspondentes.

## 33. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- [Autenticação](AUTENTICACAO.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- Documentação histórica (arquivado separadamente)
- [Desenvolvimento local](DESENVOLVIMENTO_LOCAL.md)
- [Histórico de implementação](HISTORICO_IMPLEMENTACAO.md)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 34. Considerações finais

As decisões arquiteturais do Rota do Sol 2.0
representam a evolução progressiva
das soluções tecnológicas adotadas pelo projeto.

A consolidação da arquitetura Python,
FastAPI e PostgreSQL estabelece uma base
operacional integrada e validada localmente.

A preservação das decisões anteriores
permite compreender a trajetória de desenvolvimento
e justificar as mudanças realizadas.

As próximas etapas deverão priorizar
a segurança, a estabilidade,
a entrega acadêmica e a disponibilização
controlada da plataforma.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Documentação de arquitetura.

**Última atualização:** 04/12/2026.
