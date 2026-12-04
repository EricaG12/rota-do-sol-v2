
# Controle de Pendências e Continuidade — Rota do Sol 2.0

## 1. Apresentação

Este documento centraliza as pendências técnicas,
documentais, operacionais, jurídicas e acadêmicas
do projeto Rota do Sol 2.0.

Seu objetivo é permitir o acompanhamento
das atividades concluídas, parcialmente desenvolvidas,
pendentes e adiadas.

Os registros históricos permanecem preservados
em documentação específica.

A identificação de uma funcionalidade como concluída
deve respeitar o ambiente e o escopo
em que foi efetivamente validada.

## 2. Identificação

| Elemento | Identificação |
|---|---|
| Projeto | Rota do Sol 2.0 |
| Marca pública | Rota do Sol |
| Versão documental | 2.0.0 |
| Instituição | Universidade de Vassouras |
| Disciplina | Projeto de Extensão Integrador V |
| Ambiente validado | Desenvolvimento local |
| Data de atualização | 04/12/2026 |

## 3. Diretriz vigente

A prioridade atual é consolidar,
validar, publicar e entregar
o produto mínimo viável.

O projeto deverá preservar:

- Arquitetura Full Stack.
- Backend Python.
- Framework FastAPI.
- Banco PostgreSQL.
- Identidade visual.
- Funcionalidades turísticas.
- Autenticação própria.
- Controles de segurança.
- Documentação técnica.
- Registros históricos relevantes.

A inclusão de novas funcionalidades complexas
não constitui prioridade da entrega atual.

As atividades de publicação deverão respeitar
as autorizações, condições de segurança
e requisitos de privacidade aplicáveis.

## 4. Classificação das atividades

| Situação | Significado |
|---|---|
| Concluído | Implementado e validado no escopo registrado |
| Implementado | Desenvolvido, com validações adicionais possíveis |
| Parcial | Parte da funcionalidade está disponível |
| Pendente | Atividade ainda não concluída |
| Adiado | Atividade retirada da prioridade imediata |
| Histórico | Registro de arquitetura ou etapa anterior |
| Desativado | Recurso deliberadamente indisponível |
| A definir | Depende de decisão ou autorização |

A classificação não representa
aprovação automática de requisitos acadêmicos.

## 5. Classificação das prioridades

| Prioridade | Descrição |
|---|---|
| P0 | Indispensável para segurança ou entrega |
| P1 | Necessária para consolidação do MVP |
| P2 | Complementar à qualidade do produto |
| P3 | Evolução futura ou funcionalidade adiada |

As prioridades são organizadas
de acordo com o escopo atual da entrega.

## 6. Evolução para o Rota do Sol 2.0

A versão atual consolida
uma evolução da arquitetura anterior.

Entre as principais alterações estão:

- Utilização de PostgreSQL real.
- Separação dos bancos de dados.
- Aplicação das migrações operacionais.
- Autenticação própria no FastAPI.
- Proteção de senhas com Argon2id.
- Gerenciamento de sessões.
- Integração da interface de conta.
- Gerenciamento de perfil pessoal.
- Solicitação de acesso comercial.
- Ampliação dos testes automatizados.
- Reorganização da documentação.

A identificação oficial estabelecida é:

    Rota do Sol 2.0

A evolução não representa
conclusão integral de todos os módulos
previstos na documentação acadêmica.

## 7. Arquitetura operacional

| Componente | Tecnologia |
|---|---|
| Frontend | HTML, CSS e JavaScript |
| Backend | Python e FastAPI |
| Banco de dados | PostgreSQL |
| ORM | SQLAlchemy |
| Driver | Psycopg |
| Migrações | Alembic |
| Servidor | Uvicorn |
| Autenticação | Implementação própria |
| Proteção de senhas | Argon2id |
| Testes | Pytest |
| Versionamento | Git |
| Repositório planejado | GitHub |

As tecnologias históricas
permanecem documentadas separadamente.

## 8. Infraestrutura local

| Atividade | Situação |
|---|---|
| Configuração do Python | Concluído |
| Ambiente virtual | Concluído |
| Instalação das dependências | Concluído |
| Instalação do PostgreSQL | Concluído |
| Banco operacional | Concluído |
| Banco de testes | Concluído |
| Usuários independentes | Concluído |
| Separação de permissões | Concluído |
| Conexões reais | Validadas |
| Migrações | Aplicadas |
| Inicialização do catálogo | Concluído |
| Execução do FastAPI | Validada |

A recriação do ambiente virtual
após a renomeação do diretório
permanece pendente.

## 9. Banco de dados

Os bancos utilizados localmente são:

| Ambiente | Banco | Usuário |
|---|---|---|
| Operacional | rota_do_sol | rota_app |
| Testes | rota_do_sol_test | rota_test |

A revisão atual das migrações é:

    0004_operational_schema

Foram identificadas 15 tabelas
no banco operacional.

As estruturas relacionadas
a estabelecimentos, imagens,
moderação e auditoria
não representam módulos completos.

## 10. Catálogo turístico principal

Os seis registros principais
foram inicializados no PostgreSQL.

| ID | Conteúdo | Situação |
|---|---|---|
| 1 | Praias de Saquarema | Operacional |
| 2 | Turismo Religioso | Operacional |
| 3 | Gastronomia em Saquarema | Operacional |
| 4 | Área do Surfista | Operacional |
| 5 | Onde ficar em Saquarema | Operacional |
| 6 | Eventos em Saquarema | Operacional |

O conteúdo detalhado dos módulos
permanece parcialmente organizado
em arquivos JavaScript e JSON.

A migração integral dos dados turísticos
para estruturas relacionais
não foi realizada.

## 11. Funcionalidades públicas

| Funcionalidade | Situação |
|---|---|
| Portal turístico | Validado localmente |
| Cards principais | Validados |
| Pesquisa textual | Validada |
| Filtros por categoria | Validados |
| Filtros por localização | Validados |
| Agenda | Validada |
| Notícias | Validadas quanto à interface |
| Galeria | Validada |
| Roteiros | Validados |
| Planejamento turístico | Validado |
| Idioma português | Validado |
| Idioma inglês | Validado |
| Tema claro | Validado |
| Tema escuro | Validado |
| Páginas legais | Abertura validada |

A validação da interface
não representa auditoria integral
da atualidade ou precisão
de todos os conteúdos publicados.

## 12. Módulo de Praias

### Funcionalidades implementadas

- Agrupamento de praias.
- Apresentação por card principal.
- Fotografias.
- Descrições.
- Informações de localização.
- Navegação para mapas.
- Organização responsiva.

### Pendências

- Conciliar a relação atual de praias
  com os registros históricos.
- Revisar as informações turísticas.
- Confirmar autorias e permissões das imagens.
- Atualizar os capítulos acadêmicos.
- Relacionar funcionalidades aos requisitos.
- Verificar links e localizações.

Os registros históricos de outubro
apresentam alterações sucessivas
na composição do módulo.

A relação definitiva deverá corresponder
aos dados efetivamente presentes no código.

## 13. Área do Surfista

### Funcionalidades implementadas

- Card específico para surfe.
- Organização visual própria.
- Galeria.
- Informações sobre condições ambientais.
- Integrações com Open-Meteo previstas no módulo.
- Seleção de praias conforme
  a configuração editorial existente.

### Pendências

- Validar novamente as consultas externas.
- Conferir as fontes meteorológicas.
- Conferir as fontes oceânicas.
- Revisar os horários apresentados.
- Documentar as limitações dos modelos.
- Verificar o comportamento em indisponibilidade.
- Revisar a atribuição dos dados.
- Incorporar o módulo à documentação acadêmica.

As estimativas ambientais
não devem ser apresentadas
como garantia das condições reais do mar.

Estimativas de nível oceânico
não substituem tábuas oficiais de marés.

## 14. Módulo de Eventos

### Funcionalidades implementadas

- Catálogo editorial de eventos.
- Organização por datas.
- Classificação temporal.
- Filtros.
- Fotografias.
- Referências às fontes.
- Identidade visual específica.

O registro histórico contempla
20 eventos ou grupos de eventos.

A classificação temporal considera
o fuso horário:

    America/Sao_Paulo

### Pendências

- Atualizar a programação editorial.
- Verificar datas e cancelamentos.
- Revisar as fontes oficiais.
- Confirmar informações de eventos futuros.
- Verificar permissões das fotografias.
- Incorporar os requisitos acadêmicos.

### Funcionalidade adiada

A descoberta automática
de novos eventos na internet
não está implementada.

A atualização de novos registros
permanece editorial e manual.

## 15. Turismo Religioso

O registro histórico contempla
uma coleção de seis locais.

### Funcionalidades implementadas

- Apresentação de atrativos religiosos.
- Fotografias.
- Descrições.
- Informações históricas.
- Links de mapas.
- Informações complementares.
- Sugestões de passeio.

### Pendências

- Revisar informações históricas.
- Confirmar horários de visitação.
- Verificar localizações.
- Confirmar informações sobre São Jorge.
- Revisar autorias das fotografias.
- Verificar permissões de utilização.
- Atualizar os capítulos acadêmicos.

A existência de informações editoriais
não garante que todos os locais
estejam disponíveis para visitação.

## 16. Gastronomia

O registro histórico contempla
oito restaurantes selecionados.

### Funcionalidades implementadas

- Catálogo gastronômico.
- Card principal.
- Fotografias.
- Filtros.
- Informações de localização.
- Contatos e referências disponíveis.

### Pendências

- Verificar funcionamento dos estabelecimentos.
- Atualizar contatos.
- Revisar informações comerciais.
- Conferir mapas.
- Confirmar autorias e permissões.
- Verificar a situação das fotografias
  anteriormente identificadas como pendentes.
- Incorporar o módulo aos capítulos oficiais.

A presença de um estabelecimento
no catálogo não representa
contratação, parceria comercial
ou garantia de funcionamento.

## 17. Hospedagens

O registro histórico contempla
oito estabelecimentos e seis regiões.

### Funcionalidades implementadas

- Catálogo de hospedagens.
- Organização por regiões.
- Fotografias.
- Filtros.
- Links externos.
- Informações de localização.
- Referências a plataformas de hospedagem.

### Pendências

- Atualizar informações dos estabelecimentos.
- Verificar disponibilidade dos links.
- Revisar fotografias.
- Confirmar permissões de utilização.
- Revisar a classificação por regiões.
- Documentar os encaminhamentos externos.
- Atualizar os capítulos acadêmicos.

O portal não realiza diretamente
reservas ou pagamentos de hospedagem.

## 18. Notícias e conteúdo editorial

### Implementado

- Apresentação de notícias.
- Resumos editoriais.
- Referências às fontes.
- Links para conteúdos originais.
- Organização temporal.

### Pendente

- Atualização periódica.
- Revisão de links.
- Definição de responsabilidade editorial.
- Procedimento de correção de informações.
- Política de retirada de conteúdo.
- Rastreabilidade das fontes.

A atualização automática de notícias
não foi homologada.

## 19. Roteiros e planejamento turístico

### Implementado

- Sugestões de roteiros.
- Informações para visitantes.
- Planejamento turístico.
- Referências a serviços externos.
- Orientações para grupos e excursões.

### Pendente

- Revisar o conteúdo dos roteiros.
- Conferir orientações municipais.
- Atualizar os links de serviços.
- Verificar a exportação de planejamento
  conforme a implementação atual.
- Documentar os limites do serviço.
- Incorporar os fluxos aos requisitos.

O portal não realiza diretamente
reservas, vendas ou contratação
de serviços turísticos.

## 20. Fotografias e direitos de utilização

A documentação histórica registra
fotografias provenientes de fontes externas
e imagens fornecidas pela equipe.

Permanecem pendentes:

- Inventário definitivo das imagens.
- Identificação de autoria.
- Identificação das fontes.
- Verificação das licenças.
- Registro de permissões.
- Revisão das atribuições.
- Substituição de imagens
  sem autorização adequada.

Fotografias fornecidas pela equipe
não devem receber automaticamente
a licença de imagens anteriormente utilizadas.

A verificação dos direitos de utilização
deverá preceder a publicação
de materiais cuja autorização seja incerta.

## 21. Identidade visual e preferências

| Funcionalidade | Situação |
|---|---|
| Logotipos | Implementados |
| Identidade visual | Preservada |
| Cards turísticos | Validados |
| Tema claro | Validado |
| Tema escuro | Validado |
| Idioma português | Validado |
| Idioma inglês | Validado |
| Área de conta | Validada localmente |
| Responsividade integral | Pendente de auditoria |
| Acessibilidade integral | Pendente de auditoria |

A aprovação visual
não representa certificação
de acessibilidade ou compatibilidade universal.

## 22. Autenticação operacional

| Funcionalidade | Situação |
|---|---|
| Cadastro próprio | Validado |
| Login próprio | Validado |
| Consulta de sessão | Validada |
| Persistência da sessão | Validada |
| Logout | Validado |
| Proteção de senhas | Implementada |
| Controle de tentativas | Testado |
| Proteção CSRF | Testada |
| Controle de permissões | Testado |
| Isolamento entre contas | Testado |

A autenticação operacional
não depende de um provedor externo
de identidade.

A habilitação pública permanece
condicionada aos requisitos
de segurança e privacidade.

## 23. Perfil pessoal

| Funcionalidade | Situação |
|---|---|
| Consulta de perfil | Implementada |
| Alteração de nome completo | Validada ponta a ponta |
| Alteração de nome de usuário | Testada automaticamente |
| Alteração de e-mail | Testada automaticamente |
| Validação de campos | Testada |
| Controle de unicidade | Testado |
| Proteção de campos privilegiados | Testada |
| Persistência PostgreSQL | Validada |

A atualização do nome completo
foi confirmada por meio da interface
e de consulta direta ao banco.

## 24. Solicitação de acesso comercial

| Funcionalidade | Situação |
|---|---|
| Criar solicitação | Validada |
| Consultar solicitação | Validada |
| Exibir estado pendente | Validado |
| Persistência | Validada |
| Prevenir duplicidade | Testado |
| Controlar concorrência | Testado |
| Verificar habilitação | Testado |
| Aprovar solicitação | Pendente |
| Rejeitar solicitação | Pendente |

A solicitação comercial
não altera automaticamente
o papel do usuário.

Os estados previstos são:

    pending
    approved
    rejected

A validação dos estados aprovado e rejeitado
em testes controlados não representa
a conclusão do fluxo de moderação.

## 25. Módulo de Comerciante

### Situação atual

Parcialmente desenvolvido.

A versão atual permite
solicitar habilitação comercial.

As estruturas de persistência
para estabelecimentos e imagens
estão previstas no banco.

### Funcionalidades pendentes

- Painel comercial operacional.
- Cadastro de estabelecimentos.
- Edição de estabelecimentos.
- Gerenciamento de fotografias.
- Envio para análise.
- Acompanhamento de revisão.
- Correção de conteúdo rejeitado.
- Publicação de conteúdo aprovado.

### Prioridade

P3 — evolução adiada.

A conclusão integral do módulo
não constitui prioridade
da entrega atual.

## 26. Módulo de Moderador

### Situação atual

Parcialmente desenvolvido.

Existem estruturas relacionadas a:

- Papel moderator.
- Permissões de revisão.
- Solicitações comerciais.
- Estados de análise.
- Controle de versões.
- Referências históricas de interface.

### Funcionalidades pendentes

- Painel operacional.
- Listagem de solicitações.
- Consulta detalhada.
- Aprovação comercial.
- Rejeição comercial.
- Revisão de estabelecimentos.
- Registro de justificativas.
- Validação ponta a ponta.

### Prioridade

P3 — evolução adiada.

A documentação específica
do módulo encontra-se em:

    docs/MODULO_MODERACAO.md

A aprovação visual anterior
não equivale à homologação
funcional da arquitetura atual.

## 27. Módulo de Administrador

### Situação atual

Parcialmente desenvolvido.

Existem estruturas relacionadas a:

- Papel admin.
- Permissões administrativas.
- Auditoria.
- Controle de versões.
- Referências históricas de interface.

### Funcionalidades pendentes

- Painel administrativo operacional.
- Gerenciamento de papéis.
- Consulta de registros de auditoria.
- Procedimento seguro de criação
  do primeiro administrador.
- Proteção operacional
  do último administrador.
- Revogação associada
  à alteração de privilégios.
- Validação ponta a ponta.

### Prioridade

P3 — evolução adiada.

As estruturas existentes
não representam conclusão
do módulo administrativo.

## 28. Papéis e atores

A arquitetura distingue:

| Ator | Representação |
|---|---|
| Visitante | Acesso anônimo |
| Turista | tourist |
| Comerciante | Habilitação comercial independente |
| Moderador | moderator |
| Administrador | admin |

A habilitação comercial
não constitui um papel separado
na implementação operacional.

A documentação acadêmica
deverá refletir essa distinção
entre atores e papéis técnicos.

## 29. Autenticação externa e recuperação

| Funcionalidade | Situação | Prioridade |
|---|---|---|
| Google OAuth | Desativado | P3 |
| Supabase Auth | Histórico | P3 |
| Confirmação de e-mail | Pendente | P3 |
| Serviço SMTP | Pendente | P3 |
| Recuperação de senha | Pendente | P3 |
| Redefinição de senha | Pendente | P3 |
| Autenticação multifator | Pendente | P3 |

A ausência de confirmação de e-mail
significa que a aplicação
não comprova a titularidade
do endereço informado.

A eventual habilitação pública
deverá considerar os riscos
dessas limitações.

As prioridades indicadas referem-se
ao escopo atual do MVP.

Os requisitos indispensáveis
à abertura pública da autenticação
deverão ser reavaliados antes da publicação.

## 30. Segurança operacional

### Controles implementados

- Argon2id.
- Sessões com tokens opacos.
- Armazenamento do hash dos tokens.
- Cookies HttpOnly.
- Cookies Secure.
- SameSite=Lax.
- Expiração de sessões.
- Revogação de sessões.
- Proteção CSRF.
- Verificação de origem.
- Limitação de tentativas.
- Controle de permissões.
- Validação de dados.
- Isolamento entre contas.
- Bloqueio de rotas antigas.

### Pendências

- Auditoria integral de segurança.
- Revisão da configuração de produção.
- Inspeção completa de segredos.
- Revisão de dependências.
- Configuração de proxy confiável.
- Validação de HTTPS.
- Revisão de logs.
- Plano de resposta a incidentes.

As pendências indispensáveis
à segurança da publicação
possuem prioridade P0.

## 31. Proteção de credenciais

O arquivo .gitignore
foi revisado.

Os valores de senha
presentes nas URLs dos bancos
dos arquivos .env.example
foram verificados como demonstrativos.

Permanecem pendentes:

- Inspeção completa de segredos.
- Verificação dos arquivos rastreados.
- Verificação do histórico Git disponível.
- Confirmação das regras de exclusão.
- Criação de credenciais de produção.
- Substituição de credenciais
  eventualmente expostas.

Não publicar:

- Arquivos .env reais.
- Senhas.
- Tokens.
- Chaves privadas.
- Cookies de sessão.
- Hashes de credenciais.
- Bancos de dados locais.
- Exportações com informações pessoais.
- Backups sensíveis.

A proteção das credenciais
constitui prioridade P0.

## 32. Privacidade e proteção de dados

A arquitetura contempla
mecanismos técnicos relacionados
à proteção de dados pessoais.

Entre eles estão:

- Minimização dos campos.
- Proteção das credenciais.
- Controle de acesso.
- Isolamento entre contas.
- Registro de aceite dos termos.
- Consulta de dados pessoais.
- Atualização de perfil.
- Bloqueios de disponibilidade.

Permanecem pendentes:

- Identificação jurídica do controlador.
- Definição das bases legais.
- Política definitiva de retenção.
- Procedimentos de exclusão.
- Atendimento aos direitos dos titulares.
- Revisão dos fornecedores.
- Procedimentos de resposta a incidentes.
- Avaliação jurídica dos documentos.

A implementação técnica
não representa certificação
de conformidade com a LGPD.

## 33. Responsabilidades internas

| Responsabilidade | Identificação |
|---|---|
| Gerencial | Erica Graciano |
| Operacional | Renan Souza |
| Decisões relacionadas à privacidade | Em conjunto |

Canal de contato:

    tur.rotadosol@gmail.com

A organização interna
não substitui a identificação jurídica
do controlador dos dados pessoais.

## 34. Termos de uso e política de privacidade

Os documentos estão disponíveis em:

    dist/terms.html
    dist/privacy.html

A versão dos termos exigida
pela implementação atual é:

    2026-11-11-minuta-v2

Permanecem pendentes:

- Revisão jurídica.
- Revisão das finalidades.
- Atualização da arquitetura descrita.
- Identificação formal do controlador.
- Definição dos prazos de retenção.
- Revisão dos direitos dos titulares.
- Correspondência entre a versão apresentada
  e a versão registrada no backend.

A disponibilidade das páginas
não representa aprovação jurídica.

## 35. Habilitação pública das contas

O cadastro e a autenticação
foram validados localmente.

A abertura pública
permanece condicionada a:

- Infraestrutura adequada.
- Comunicação HTTPS.
- Configuração segura do backend.
- Proteção do banco.
- Validação da origem.
- Revisão de privacidade.
- Identificação do controlador.
- Documentação legal adequada.
- Autorização correspondente.

O modo de desenvolvimento
não deverá ser utilizado publicamente.

A publicação inicial do portal
poderá ocorrer com autenticação
e cadastro públicos desabilitados.

## 36. Testes automatizados

A última execução consolidada
registrou:

    214 passed, 44 skipped, 5 warnings in 22.14s

| Indicador | Resultado |
|---|---:|
| Testes coletados | 258 |
| Testes aprovados | 214 |
| Testes com falha | 0 |
| Testes ignorados | 44 |
| Avisos técnicos | 5 |
| Tempo de execução | 22,14 segundos |

Os testes operacionais
utilizaram PostgreSQL real.

A execução não representa
cobertura integral do código.

## 37. Testes específicos de perfil

O arquivo:

    backend/tests/test_profile_operational.py

registrou:

    46 passed, 2 warnings in 6.08s

Os cenários contemplam:

- Consulta de perfil.
- Atualização de dados.
- Validação de campos.
- Controle de unicidade.
- Isolamento entre contas.
- Proteção CSRF.
- Solicitação comercial.
- Controle de concorrência.
- Restrições de acesso.

Os 46 testes estão incluídos
nos 214 testes aprovados.

Não devem ser somados novamente.

## 38. Testes ignorados e avisos

A execução consolidada
registrou 44 testes ignorados.

A distribuição corresponde a:

- 42 testes históricos.
- 2 testes dependentes de componentes
  adicionais da arquitetura anterior.

Também foram registrados
cinco avisos técnicos.

Permanecem pendentes:

- Revisão dos avisos.
- Avaliação das dependências históricas.
- Reexecução específica
  dos testes aplicáveis.
- Revisão da suíte JavaScript.

Os testes ignorados
não representam testes aprovados.

## 39. Validação manual

Foram confirmados localmente:

- Carregamento do portal.
- Exibição dos seis cards.
- Pesquisa e filtros.
- Navegação turística.
- Idiomas português e inglês.
- Temas claro e escuro.
- Cadastro de conta fictícia.
- Login.
- Persistência da sessão.
- Logout.
- Atualização do nome completo.
- Solicitação comercial.
- Persistência dos dados no PostgreSQL.

Permanecem pendentes:

- Validação em diferentes navegadores.
- Testes completos em aparelhos físicos.
- Auditoria de acessibilidade.
- Testes de carga.
- Homologação em produção.

## 40. Evidências técnicas

As evidências deverão registrar:

- Data.
- Ambiente.
- Funcionalidade.
- Procedimento.
- Resultado esperado.
- Resultado observado.
- Versão da aplicação.
- Commit, quando disponível.
- Captura de tela ou registro técnico.
- Limitações identificadas.

Não produzir evidências fictícias.

Não apresentar testes automatizados
como avaliações realizadas
por usuários externos.

## 41. Documentação técnica

A atualização principal
da documentação contempla:

- README principal.
- README do backend.
- README do frontend.
- Histórico de versões.
- Evolução do projeto.
- Módulo de Moderação.
- Decisões arquiteturais.
- Desenvolvimento local.
- Autenticação.
- Defesa técnica.
- Histórico de implementação.
- Interações e privacidade.
- Relatórios técnicos.
- Testes e evidências.
- Planejamento de publicação.
- Organização dos registros históricos.

A conferência final
dos arquivos e referências
permanece pendente.

## 42. Padronização documental

Os documentos oficiais
deverão utilizar a identificação:

    Rota do Sol 2.0

A redação deverá ser:

- Técnica.
- Profissional.
- Objetiva.
- Impessoal.
- Consistente.
- Baseada em evidências.

As referências à infraestrutura anterior
deverão ser limitadas
aos fatos técnicos relevantes
para compreender a evolução do projeto.

Endereços descontinuados,
referências operacionais obsoletas
e informações internas desnecessárias
não deverão integrar
a documentação pública.

A revisão editorial não deverá
alterar fatos técnicos,
resultados de testes,
autorias ou declarações acadêmicas
eventualmente exigidas.

## 43. Organização dos registros históricos

Os registros históricos
estão organizados em:

    [arquivo historico externo]

A organização tem como finalidade:

- Preservar decisões anteriores.
- Registrar a evolução tecnológica.
- Documentar limitações superadas.
- Manter resultados históricos.
- Evitar confusão entre versões.
- Apoiar a rastreabilidade.

Os registros históricos
não devem ser interpretados
como descrição automática
da arquitetura operacional atual.

Antes da publicação,
deverá ser realizada revisão
dos documentos destinados
ao repositório público.

As versões originais
que precisarem ser mantidas integralmente
poderão permanecer em arquivo privado,
fora do repositório público.

## 44. Revisão final das referências

Permanecem pendentes:

- Verificar links relativos.
- Verificar caminhos dos documentos.
- Conferir referências históricas.
- Verificar arquivos mencionados.
- Identificar referências obsoletas.
- Conferir nomes de diretórios.
- Revisar referências à versão anterior.
- Verificar links externos relevantes.
- Conferir o índice histórico.

A existência de um link válido
não garante que o conteúdo relacionado
esteja atualizado.

## 45. Documentação por módulo

Os documentos específicos
dos módulos estão organizados em:

    docs/modulos/

Entre os módulos documentados estão:

- Catálogo.
- Eventos.
- Gastronomia.
- Hospedagens.
- Portal.
- Praias.
- Preferências.
- Turismo Religioso.
- Surfe.

Permanecem pendentes:

- Conferir a arquitetura descrita.
- Revisar referências históricas.
- Verificar consistência dos conteúdos.
- Conciliar funcionalidades implementadas.
- Atualizar informações descontinuadas.
- Revisar os vínculos acadêmicos.

## 46. Documentação acadêmica oficial

A documentação técnica
não substitui os capítulos oficiais
do projeto acadêmico.

Permanecem pendentes
a revisão e a conciliação de:

- Apresentação do projeto.
- Contextualização.
- Problema.
- Justificativa.
- Objetivos.
- Público-alvo.
- Visão do produto.
- Escopo.
- Requisitos funcionais.
- Requisitos não funcionais.
- Casos e fluxos de uso.
- Modelagem de processos.
- Diagramas.
- Demais artefatos acadêmicos aplicáveis.

As alterações deverão respeitar
os capítulos anteriormente aprovados
e o procedimento de revisão acadêmica.

Nenhuma aprovação adicional
deverá ser presumida.

## 47. Requisitos e rastreabilidade

A documentação acadêmica contempla:

    UC-001 a UC-042

E:

    RN-001 a RN-030

A revisão deverá estabelecer
a correspondência entre:

- Requisitos.
- Casos de uso.
- Regras de negócio.
- Atores.
- Endpoints.
- Entidades.
- Interfaces.
- Testes.
- Evidências.

Cada requisito deverá receber
classificação correspondente
ao estado real da implementação.

Não atribuir identificadores
sem consultar os documentos oficiais.

## 48. Classificação dos requisitos

Os requisitos poderão ser classificados
durante a revisão acadêmica como:

| Classificação | Descrição |
|---|---|
| Implementado | Funcionalidade disponível |
| Validado | Funcionalidade testada no escopo registrado |
| Parcial | Implementação incompleta |
| Pendente | Implementação não concluída |
| Adiado | Fora da prioridade atual |
| Revisão necessária | Correspondência ainda não confirmada |

A classificação deverá ser baseada
na implementação efetiva.

A existência de tabelas,
interfaces ou permissões
não comprova isoladamente
a conclusão de um requisito.

## 49. Modelagem de dados

Permanecem pendentes:

- Atualizar o modelo conceitual.
- Atualizar o modelo lógico.
- Atualizar o modelo físico.
- Conciliar entidades históricas.
- Documentar os relacionamentos.
- Registrar restrições.
- Documentar chaves primárias.
- Documentar chaves estrangeiras.
- Identificar estruturas legadas.
- Relacionar tabelas aos módulos.

A modelagem deverá refletir
a revisão operacional:

    0004_operational_schema

As estruturas futuras
deverão ser identificadas
separadamente das operacionais.

## 50. Diagramas e processos

Permanecem pendentes
a revisão ou atualização de:

- Diagrama de arquitetura.
- Diagrama de casos de uso.
- Diagrama de classes.
- Modelo entidade-relacionamento.
- Fluxo de cadastro.
- Fluxo de autenticação.
- Fluxo de sessões.
- Fluxo de atualização de perfil.
- Fluxo de solicitação comercial.
- Processos previstos de moderação.
- Processos previstos de administração.

Os fluxos planejados
deverão ser distinguidos
dos fluxos implementados.

## 51. Renomeação do projeto

A identificação aprovada é:

    Rota do Sol 2.0

A padronização planejada é:

| Elemento | Identificação |
|---|---|
| Marca pública | Rota do Sol |
| Projeto | Rota do Sol 2.0 |
| Diretório | Rota_do_Sol_V2 |
| Repositório planejado | rota-do-sol-v2 |
| Banco operacional | rota_do_sol |
| Banco de testes | rota_do_sol_test |

A renomeação física
permanece pendente.

Os bancos existentes
deverão ser preservados.

## 52. Recriação do ambiente virtual

Após a renomeação,
deverão ser realizadas:

- Recriação do ambiente virtual.
- Ativação do ambiente.
- Instalação das dependências.
- Verificação da versão Python.
- Verificação das conexões.
- Verificação das migrações.
- Execução dos testes.
- Inicialização do servidor.
- Validação do portal.

Não excluir os bancos PostgreSQL
durante a reorganização dos diretórios.

## 53. Preparação do GitHub

Permanecem pendentes:

- Verificar a existência
  de repositório Git local.
- Confirmar o histórico disponível.
- Definir o repositório autorizado.
- Inspecionar arquivos sensíveis.
- Verificar o .gitignore.
- Revisar arquivos de grande tamanho.
- Conferir os recursos estáticos.
- Revisar a documentação pública.
- Preparar os commits.
- Publicar o código-fonte.
- Confirmar o conteúdo publicado.

O nome planejado é:

    rota-do-sol-v2

A publicação deverá respeitar
as orientações acadêmicas
e as permissões do repositório.

## 54. Preservação do histórico Git

Os registros históricos
documentam alterações realizadas
durante o desenvolvimento.

Entretanto, a existência
desses registros não comprova
que o histórico Git completo
esteja presente na cópia atual.

Antes da publicação:

- Verificar a estrutura Git.
- Identificar a origem disponível.
- Preservar commits existentes.
- Evitar sobrescrita de históricos.
- Registrar limitações de recuperação.
- Não fabricar commits anteriores.

A publicação deverá refletir
o histórico efetivamente disponível.

## 55. Adaptação para produção

A configuração atual
possui restrições explícitas
ao ambiente local.

Permanecem pendentes:

- Permitir PostgreSQL remoto autorizado.
- Revisar a validação de DATABASE_URL.
- Revisar a configuração de APP_URL.
- Diferenciar desenvolvimento e produção.
- Configurar comunicação protegida.
- Validar a origem pública.
- Configurar proxy reverso.
- Revisar identificação de clientes.
- Preservar os controles de segurança.
- Executar testes de regressão.

A adaptação constitui
um bloqueio técnico para publicação.

As validações existentes
não deverão ser removidas
indiscriminadamente.

## 56. Hospedagem independente

O fornecedor definitivo
ainda deverá ser escolhido.

Entre os requisitos estão:

- Compatibilidade com Python.
- Suporte ao FastAPI.
- Execução ASGI.
- Integração Git.
- Variáveis de ambiente protegidas.
- Conexão PostgreSQL.
- HTTPS.
- Registros operacionais.
- Verificações de disponibilidade.

Permanecem pendentes:

- Comparação dos fornecedores.
- Verificação dos planos.
- Avaliação dos custos.
- Escolha da infraestrutura.
- Configuração do serviço.
- Implantação.
- Homologação.

Nenhuma contratação
deverá ocorrer sem autorização.

## 57. PostgreSQL remoto

Permanecem pendentes:

- Escolha do fornecedor.
- Criação da instância.
- Definição das credenciais.
- Configuração de SSL.
- Revisão das permissões.
- Aplicação das migrações.
- Inicialização do catálogo.
- Verificação da conexão.
- Validação da persistência.
- Configuração de backups.

O banco remoto
não deverá utilizar as credenciais
do ambiente local.

O banco de produção
deverá permanecer separado
dos ambientes de testes.

## 58. Configuração de implantação

O arquivo existente:

    render.yaml

deverá ser revisado
antes de eventual utilização.

A revisão deverá contemplar:

- Dependências.
- Versão Python.
- Diretório de execução.
- Comando de inicialização.
- Porta atribuída pelo serviço.
- Migrações.
- Inicialização do catálogo.
- Variáveis de ambiente.
- Verificação de saúde.
- Verificação de prontidão.
- Recursos estáticos.

A existência do arquivo
não comprova compatibilidade
com a arquitetura atual.

## 59. Domínio próprio

O domínio definitivo
permanece a definir.

Permanecem pendentes:

- Escolha do nome.
- Verificação de disponibilidade.
- Avaliação do custo de registro.
- Avaliação do custo de renovação.
- Definição do responsável.
- Registro autorizado.
- Configuração DNS.
- Associação à hospedagem.
- Validação HTTPS.

Não registrar domínio
sem autorização correspondente.

## 60. Comunicação HTTPS

Permanecem pendentes:

- Emissão ou configuração do certificado.
- Verificação do domínio.
- Validação da conexão.
- Configuração do proxy.
- Verificação dos cookies Secure.
- Verificação da origem.
- Revisão de conteúdo misto.
- Validação do redirecionamento HTTPS.

A comunicação protegida
constitui requisito indispensável
para a autenticação pública.

## 61. Migração de dados históricos

A arquitetura atual
utiliza PostgreSQL.

Os dados provenientes
de estruturas anteriores
não foram integralmente migrados.

Permanecem pendentes,
caso a migração seja necessária:

- Inventário das fontes.
- Exportação autorizada.
- Avaliação da integridade.
- Mapeamento de entidades.
- Compatibilidade de identificadores.
- Proteção de dados pessoais.
- Validação de relacionamentos.
- Registro das transformações.
- Verificação dos resultados.

Não realizar união automática
de identidades apenas
pela correspondência de e-mail.

A migração integral dos dados históricos
não constitui prioridade imediata
da entrega atual.

## 62. Infraestrutura anterior

O projeto passou
por diferentes etapas tecnológicas.

Entre os componentes históricos estão:

- Cloudflare Workers.
- Banco D1.
- Armazenamento R2.
- Contratos HTTP em JavaScript.
- Estruturas anteriores de autenticação.
- Interfaces comerciais e administrativas.

Esses componentes deverão ser tratados
como referências históricas
quando não integrarem
a arquitetura operacional atual.

A versão 2.0 estabelece
Python, FastAPI e PostgreSQL
como base tecnológica principal.

A infraestrutura anterior
deverá permanecer preservada
até decisão autorizada
sobre sua desativação ou substituição.

## 63. Homologação da publicação

Após a implantação,
deverão ser verificados:

- Disponibilidade do portal.
- Carregamento dos recursos estáticos.
- Funcionamento dos seis cards.
- Pesquisa e filtros.
- Idiomas.
- Temas.
- Comunicação com a API.
- Conexão PostgreSQL.
- Migrações.
- Persistência.
- Verificação de saúde.
- Verificação de prontidão.
- Proteção dos arquivos sensíveis.
- HTTPS.
- Bloqueios de autenticação.
- Bloqueios de cadastro.

Os resultados deverão ser registrados
somente após execução real.

## 64. Backup e recuperação

Permanecem pendentes:

- Estratégia de backup do PostgreSQL.
- Política de retenção.
- Controle de acesso às cópias.
- Proteção dos arquivos.
- Procedimento de recuperação.
- Validação de restauração.
- Estratégia de reversão de implantação.

O repositório Git
não substitui backup
dos dados operacionais.

## 65. Monitoramento operacional

Permanecem pendentes:

- Monitoramento de disponibilidade.
- Acompanhamento de erros.
- Verificação das conexões.
- Controle de consumo de recursos.
- Verificação de reinicializações.
- Acompanhamento de certificados.
- Revisão dos registros operacionais.

Os registros não deverão expor
credenciais ou dados pessoais
desnecessários.

## 66. Exercício 4 — Feedback dos usuários

### Objetivo

Coletar avaliações reais
sobre a utilização do produto.

### Situação

Pendente.

### Atividades

- Definir os participantes.
- Preparar o roteiro de avaliação.
- Disponibilizar o portal.
- Orientar a utilização.
- Registrar as respostas.
- Identificar dificuldades.
- Registrar sugestões.
- Organizar as evidências.
- Consolidar os resultados.

A quantidade de participantes
deverá respeitar as orientações
da disciplina.

Os registros históricos mencionam
cinco participantes reais
como referência de validação.

Essa quantidade deverá ser confirmada
com a orientação acadêmica vigente.

Não inventar participantes,
respostas ou avaliações.

## 67. Exercício 5 — Refinamentos

### Objetivo

Documentar os refinamentos
decorrentes das avaliações.

### Situação

Pendente.

### Atividades

- Analisar o feedback.
- Identificar problemas recorrentes.
- Classificar as sugestões.
- Definir prioridades.
- Selecionar refinamentos viáveis.
- Implementar os ajustes necessários.
- Registrar alterações.
- Executar verificações.
- Comparar resultados.

Os refinamentos deverão corresponder
a problemas ou necessidades
efetivamente identificados.

## 68. Exercício 6 — MVP aprimorado

### Objetivo

Apresentar a versão aprimorada
do produto mínimo viável.

### Situação

Pendente de consolidação acadêmica.

### Atividades

- Consolidar o escopo entregue.
- Registrar funcionalidades.
- Documentar os refinamentos.
- Apresentar a arquitetura.
- Apresentar os resultados.
- Registrar as limitações.
- Disponibilizar a versão final.
- Preparar a descrição do MVP.

A versão local já possui
funcionalidades operacionais validadas.

A conclusão do exercício
depende da entrega correspondente.

## 69. Exercício 7 — Apresentação

### Objetivo

Apresentar o desenvolvimento,
a evolução e os resultados do projeto.

### Situação

Pendente.

### Atividades

- Preparar os slides.
- Organizar a sequência.
- Apresentar o problema.
- Apresentar a proposta.
- Demonstrar a arquitetura.
- Demonstrar o portal.
- Demonstrar as funcionalidades concluídas.
- Apresentar os testes.
- Apresentar o feedback.
- Apresentar os refinamentos.
- Registrar as limitações.
- Preparar a conclusão.
- Ensaiar a apresentação.

A duração prevista é de 10 minutos,
conforme a orientação acadêmica registrada.

## 70. Defesa técnica

A preparação deverá contemplar
questões relacionadas a:

- Python.
- FastAPI.
- PostgreSQL.
- SQLAlchemy.
- Alembic.
- Arquitetura Full Stack.
- Comunicação HTTP.
- Métodos da API.
- Autenticação.
- Argon2id.
- Sessões.
- Cookies.
- CSRF.
- Autorização.
- Perfil pessoal.
- Solicitação comercial.
- Testes automatizados.
- Segurança.
- Privacidade.
- Limitações do projeto.

O documento de apoio encontra-se em:

    docs/DEFESA_AUTENTICACAO.md

A apresentação deverá priorizar
funcionalidades efetivamente implementadas.

## 71. Pendências prioritárias — P0

| ID | Atividade | Situação |
|---|---|---|
| PEN-001 | Revisar arquivos sensíveis | Pendente |
| PEN-002 | Verificar exclusões do Git | Pendente |
| PEN-003 | Adaptar configuração para produção | Pendente |
| PEN-004 | Configurar credenciais de produção | Pendente |
| PEN-005 | Validar HTTPS | Pendente |
| PEN-006 | Preservar bloqueios de privacidade | Pendente |
| PEN-007 | Verificar permissões do banco remoto | Pendente |
| PEN-008 | Confirmar direitos das imagens publicadas | Pendente |
| PEN-009 | Preparar publicação segura | Pendente |
| PEN-010 | Consolidar entrega acadêmica | Pendente |

Essas atividades deverão receber
atenção prioritária.

Os requisitos jurídicos específicos
para abertura de contas públicas
também deverão ser atendidos
antes da habilitação correspondente.

## 72. Pendências de consolidação — P1

| ID | Atividade | Situação |
|---|---|---|
| PEN-011 | Conferir documentação técnica | Pendente |
| PEN-012 | Revisar referências obsoletas | Pendente |
| PEN-013 | Conferir documentos por módulo | Pendente |
| PEN-014 | Renomear o diretório | Pendente |
| PEN-015 | Recriar ambiente virtual | Pendente |
| PEN-016 | Executar validação local final | Pendente |
| PEN-017 | Preparar repositório GitHub | Pendente |
| PEN-018 | Publicar código-fonte | Pendente |
| PEN-019 | Definir hospedagem | Pendente |
| PEN-020 | Configurar PostgreSQL remoto | Pendente |
| PEN-021 | Implantar aplicação | Pendente |
| PEN-022 | Definir domínio próprio | Pendente |
| PEN-023 | Homologar publicação | Pendente |
| PEN-024 | Executar Exercício 4 | Pendente |
| PEN-025 | Executar Exercício 5 | Pendente |
| PEN-026 | Executar Exercício 6 | Pendente |
| PEN-027 | Executar Exercício 7 | Pendente |

## 73. Pendências complementares — P2

| ID | Atividade | Situação |
|---|---|---|
| PEN-028 | Revisar conteúdos turísticos | Pendente |
| PEN-029 | Atualizar agenda editorial | Pendente |
| PEN-030 | Revisar links externos | Pendente |
| PEN-031 | Revisar avisos técnicos | Pendente |
| PEN-032 | Revisar testes JavaScript | Pendente |
| PEN-033 | Ampliar testes de navegadores | Pendente |
| PEN-034 | Ampliar testes em dispositivos | Pendente |
| PEN-035 | Revisar acessibilidade | Pendente |
| PEN-036 | Atualizar diagramas | Pendente |
| PEN-037 | Consolidar rastreabilidade | Pendente |
| PEN-038 | Revisar modelagem de dados | Pendente |

As atividades complementares
poderão ser antecipadas
quando necessárias à entrega acadêmica.

## 74. Funcionalidades adiadas — P3

| ID | Funcionalidade | Situação |
|---|---|---|
| PEN-039 | Painel comercial completo | Adiado |
| PEN-040 | Cadastro de estabelecimentos | Adiado |
| PEN-041 | Gerenciamento de imagens comerciais | Adiado |
| PEN-042 | Aprovação de solicitações | Adiado |
| PEN-043 | Rejeição de solicitações | Adiado |
| PEN-044 | Painel de Moderação completo | Adiado |
| PEN-045 | Painel Administrativo completo | Adiado |
| PEN-046 | Gerenciamento de papéis | Adiado |
| PEN-047 | Auditoria administrativa operacional | Adiado |
| PEN-048 | Google OAuth | Adiado |
| PEN-049 | Confirmação de e-mail | Adiado |
| PEN-050 | Recuperação de senha | Adiado |
| PEN-051 | Autenticação multifator | Adiado |
| PEN-052 | Descoberta automática de eventos | Adiado |
| PEN-053 | Migração integral do catálogo detalhado | Adiado |
| PEN-054 | Migração integral dos dados históricos | Adiado |

O adiamento não representa
exclusão definitiva dos requisitos.

As funcionalidades permanecem
documentadas para eventual continuidade.

Recursos indispensáveis à segurança
de funcionalidades públicas
deverão ser reclassificados
antes de sua habilitação.

## 75. Sequência de execução

### Etapa 1 — Documentação

- [x] Atualizar os documentos principais.
- [ ] Consolidar o controle de pendências.
- [ ] Revisar referências obsoletas.
- [ ] Conferir documentos por módulo.
- [ ] Verificar links relativos.
- [ ] Conferir o índice histórico.

### Etapa 2 — Organização local

- [ ] Encerrar o servidor.
- [ ] Renomear o diretório.
- [ ] Recriar o ambiente virtual.
- [ ] Instalar as dependências.
- [ ] Verificar as conexões.
- [ ] Executar os testes.
- [ ] Validar o portal.

### Etapa 3 — Versionamento

- [ ] Verificar a estrutura Git.
- [ ] Confirmar o repositório autorizado.
- [ ] Inspecionar arquivos sensíveis.
- [ ] Verificar arquivos ignorados.
- [ ] Preparar commits.
- [ ] Publicar no GitHub.
- [ ] Conferir o conteúdo publicado.

### Etapa 4 — Infraestrutura

- [ ] Escolher a hospedagem.
- [ ] Escolher o PostgreSQL remoto.
- [ ] Avaliar os custos.
- [ ] Adaptar o backend.
- [ ] Configurar credenciais.
- [ ] Executar testes de regressão.

### Etapa 5 — Publicação

- [ ] Implantar a aplicação.
- [ ] Aplicar as migrações.
- [ ] Inicializar o catálogo.
- [ ] Verificar a disponibilidade.
- [ ] Configurar o domínio.
- [ ] Validar HTTPS.
- [ ] Homologar o portal.

### Etapa 6 — Entrega acadêmica

- [ ] Coletar feedback real.
- [ ] Documentar os refinamentos.
- [ ] Consolidar o MVP.
- [ ] Preparar os slides.
- [ ] Ensaiar a apresentação.
- [ ] Realizar a entrega.

## 76. Critérios para conclusão do MVP

A consolidação do MVP
deverá considerar:

- Portal turístico funcional.
- Catálogo principal disponível.
- Navegação pública.
- Integração com FastAPI.
- Persistência PostgreSQL.
- Funcionalidades locais de conta.
- Controles de segurança.
- Testes documentados.
- Repositório organizado.
- Documentação técnica.
- Publicação segura.
- Feedback real.
- Refinamentos registrados.
- Apresentação acadêmica.

A conclusão do MVP
não exige necessariamente
a implementação integral
de todos os módulos futuros.

Os requisitos específicos
da disciplina deverão ser respeitados.

## 77. Critérios para encerramento das pendências

Uma pendência somente deverá
ser classificada como concluída
quando houver evidência correspondente.

A evidência poderá incluir:

- Código implementado.
- Resultado de teste.
- Registro de execução.
- Captura de tela.
- Consulta ao banco.
- Documento revisado.
- Commit confirmado.
- Publicação validada.
- Aprovação acadêmica registrada.

A simples previsão
de uma atividade
não representa sua conclusão.

## 78. Controle de alterações

As atualizações deste documento
deverão registrar:

- Data da alteração.
- Identificação da pendência.
- Situação anterior.
- Situação atual.
- Justificativa.
- Evidência correspondente.
- Responsável, quando aplicável.

Os identificadores PEN
são destinados ao acompanhamento
das pendências deste documento.

Não substituem os identificadores
oficiais dos requisitos,
casos de uso ou regras de negócio.

## 79. Situação consolidada do projeto

| Área | Situação |
|---|---|
| Arquitetura Full Stack | Implementada |
| Ambiente local | Validado |
| PostgreSQL | Validado |
| Migrações | Aplicadas |
| Catálogo principal | Operacional |
| Portal turístico | Validado localmente |
| Cadastro | Validado localmente |
| Login | Validado localmente |
| Sessões | Validadas |
| Logout | Validado |
| Perfil pessoal | Operacional |
| Solicitação comercial | Operacional |
| Comerciante | Parcial |
| Moderador | Parcial |
| Administrador | Parcial |
| Testes automatizados | Executados |
| Documentação principal | Atualizada |
| Conferência documental | Pendente |
| GitHub da versão 2.0 | Pendente |
| Hospedagem independente | Pendente |
| Domínio próprio | Pendente |
| Homologação em produção | Pendente |
| Exercício 4 | Pendente |
| Exercício 5 | Pendente |
| Exercício 6 | Pendente |
| Exercício 7 | Pendente |

## 80. Documentação complementar

- [README principal](README.md)
- [Histórico de versões](CHANGELOG.md)
- [Documentação do backend](backend/README.md)
- [Documentação do frontend](dist/README.md)
- [Evolução do projeto](docs/EVOLUCAO_DO_PROJETO.md)
- [Histórico de implementação](docs/HISTORICO_IMPLEMENTACAO.md)
- [Decisões arquiteturais](docs/DECISOES_ARQUITETURAIS.md)
- [Desenvolvimento local](docs/DESENVOLVIMENTO_LOCAL.md)
- [Autenticação](docs/AUTENTICACAO.md)
- [Relatório de autenticação](docs/RELATORIO_AUTENTICACAO.md)
- [Relatório local](docs/RELATORIO_LOCAL.md)
- [Testes e evidências](docs/TESTES_AUTENTICACAO.md)
- [Interações e privacidade](docs/INTERACOES_E_PRIVACIDADE.md)
- [Módulo de Moderação](docs/MODULO_MODERACAO.md)
- [Defesa técnica](docs/DEFESA_AUTENTICACAO.md)
- [Planejamento de publicação](docs/PUBLICACAO.md)
- Índice histórico (arquivado separadamente)

## 81. Considerações finais

O Rota do Sol 2.0 possui
uma arquitetura Full Stack
validada em ambiente local.

Os principais fluxos públicos
e de gerenciamento de conta
foram implementados e avaliados.

A integração com PostgreSQL
foi confirmada por operações reais
e testes automatizados.

A última execução consolidada
registrou 214 testes aprovados,
zero falhas e 44 testes ignorados.

A prioridade atual consiste
na consolidação documental,
organização do código,
publicação segura
e entrega acadêmica.

Os módulos parcialmente desenvolvidos
e as funcionalidades adiadas
permanecem explicitamente documentados.

O acompanhamento das pendências
deverá refletir exclusivamente
as atividades efetivamente realizadas
e os resultados comprovados.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Controle técnico de pendências,
prioridades e continuidade.

**Última atualização:** 04/12/2026.
