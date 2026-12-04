
# Histórico de versões — Rota do Sol

Este documento registra as principais alterações estruturais,
tecnológicas e funcionais realizadas ao longo do desenvolvimento
da plataforma Rota do Sol.

## [2.0.0] — 04/12/2026

### Atualização oficial para Rota do Sol 2.0

A plataforma Rota do Sol passou por um processo de reestruturação,
modernização e evolução tecnológica, dando origem à sua segunda
geração, oficialmente denominada Rota do Sol 2.0.

Esta atualização representa uma transformação significativa da
arquitetura do sistema, preservando sua identidade visual, sua
finalidade turística e seu compromisso com o desenvolvimento
local do município de Saquarema.

### Alterações estruturais

- Reestruturação da arquitetura do sistema.
- Reorganização do código-fonte.
- Separação das responsabilidades entre frontend, backend
  e banco de dados.
- Consolidação da arquitetura Full Stack.
- Organização das configurações de desenvolvimento e testes.

### Alterações tecnológicas

- Implementação do backend em Python e FastAPI.
- Adoção do PostgreSQL como banco de dados principal.
- Integração com SQLAlchemy e Psycopg.
- Implementação de migrações versionadas com Alembic.
- Separação entre bancos de desenvolvimento e testes.
- Integração real entre frontend, backend e banco de dados.

### Funcionalidades implementadas

- Catálogo turístico integrado ao PostgreSQL.
- Cadastro de usuários.
- Autenticação por nome de usuário ou e-mail.
- Gerenciamento de sessões.
- Encerramento de sessão.
- Consulta de dados pessoais.
- Edição de perfil.
- Solicitação de acesso comercial.
- Consulta do status da solicitação comercial.
- Persistência das informações no banco de dados.

### Melhorias de segurança

- Proteção de senhas com Argon2id.
- Proteção de operações autenticadas contra CSRF.
- Controle de permissões.
- Validação de dados no backend.
- Limitação de tentativas de autenticação.
- Proteção das variáveis de ambiente.
- Isolamento entre os bancos de desenvolvimento e testes.
- Prevenção de solicitações comerciais duplicadas.

### Validação e qualidade

- 258 testes automatizados coletados.
- 214 testes aprovados.
- 44 testes ignorados.
- Nenhuma falha nos testes executados.
- 5 avisos técnicos.
- Validação funcional dos principais fluxos pelo navegador.
- Confirmação da persistência de dados diretamente no PostgreSQL.

### Melhorias documentais

- Atualização da documentação técnica.
- Padronização dos arquivos README.
- Registro da arquitetura operacional.
- Documentação dos endpoints da API.
- Registro dos resultados dos testes.
- Consolidação das funcionalidades implementadas.
- Identificação das limitações e pendências.

### Funcionalidades preservadas

- Identidade visual da plataforma.
- Informações turísticas.
- Pesquisa e filtros.
- Agenda de eventos.
- Galerias de imagens.
- Planejamento de viagens.
- Temas claro e escuro.
- Suporte aos idiomas português e inglês.

### Funcionalidades pendentes

- Painel operacional do moderador.
- Painel operacional do administrador.
- Área de gerenciamento do comerciante.
- Aprovação e rejeição de solicitações comerciais.
- Gerenciamento de estabelecimentos comerciais.
- Migração de dados das implementações anteriores.
- Publicação definitiva no GitHub.
- Hospedagem independente.
- Habilitação pública de contas após atendimento dos
  requisitos técnicos e de privacidade.

### Situação da versão

MVP funcional validado em ambiente local, em preparação
para publicação e entrega acadêmica.

## [1.0] — Versão original

A primeira geração do Rota do Sol estabeleceu os fundamentos
conceituais, acadêmicos, visuais e funcionais da plataforma
digital de turismo de Saquarema.

Essa versão constituiu a base para a evolução do projeto,
permitindo identificar necessidades de aprimoramento,
reorganização estrutural e integração tecnológica.

Seus principais fundamentos foram preservados e utilizados
como referência para o desenvolvimento da versão 2.0.

A data exata de lançamento da versão original deverá ser
consolidada conforme os registros históricos do projeto.

---

Rota do Sol 2.0

Universidade de Vassouras

Projeto de Extensão Integrador V — 2026
