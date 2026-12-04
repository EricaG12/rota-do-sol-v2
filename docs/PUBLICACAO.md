
# Planejamento de Publicação e Implantação — Rota do Sol 2.0

## 1. Apresentação

Este documento estabelece as diretrizes técnicas
para publicação, implantação, configuração,
validação e manutenção do Rota do Sol 2.0
em infraestrutura independente.

A estratégia de publicação deverá preservar
a arquitetura operacional validada localmente,
a identidade visual, as regras de negócio
e os mecanismos de segurança existentes.

## 2. Identificação

| Elemento | Identificação |
|---|---|
| Projeto | Rota do Sol 2.0 |
| Marca pública | Rota do Sol |
| Versão documental | 2.0.0 |
| Instituição | Universidade de Vassouras |
| Disciplina | Projeto de Extensão Integrador V |
| Ambiente validado | Desenvolvimento local |
| Publicação independente | Pendente |
| Última atualização | 04/12/2026 |

## 3. Objetivos da publicação

- Disponibilizar o portal em endereço público.
- Estabelecer hospedagem independente.
- Publicar o código-fonte em repositório autorizado.
- Preservar o backend Python.
- Preservar o framework FastAPI.
- Utilizar PostgreSQL como banco operacional.
- Preservar a identidade visual.
- Estabelecer comunicação HTTPS.
- Proteger configurações e credenciais.
- Validar os recursos publicados.
- Viabilizar avaliações por usuários reais.
- Apoiar a apresentação acadêmica.

## 4. Evolução da estratégia de publicação

A estratégia anterior considerava
a utilização de Supabase Auth
como provedor externo de identidade.

O Rota do Sol 2.0 utiliza
autenticação própria no FastAPI,
com persistência em PostgreSQL.

A publicação deverá respeitar
essa evolução arquitetural.

A utilização de um serviço externo
de hospedagem PostgreSQL não implica
a substituição da autenticação própria.

## 5. Arquitetura atual

| Camada | Tecnologia |
|---|---|
| Frontend | HTML, CSS e JavaScript |
| Backend | Python e FastAPI |
| Servidor ASGI | Uvicorn |
| Banco de dados | PostgreSQL |
| Persistência | SQLAlchemy |
| Driver | Psycopg |
| Migrações | Alembic |
| Autenticação | Implementação própria |
| Proteção de senhas | Argon2id |
| Sessões | Tokens opacos persistidos |
| Testes | Pytest |
| Versionamento | Git |
| Repositório planejado | GitHub |

A arquitetura deverá ser preservada
durante a implantação.

## 6. Arquitetura planejada para produção

    Usuário
       |
       | HTTPS
       |
    Domínio público
       |
    Serviço de hospedagem
       |
    FastAPI
       |
       ├── Frontend HTML/CSS/JavaScript
       |
       ├── API REST
       |
       ├── Autenticação e autorização
       |
       └── SQLAlchemy / Psycopg
                    |
                    | Conexão protegida
                    |
               PostgreSQL

O navegador não deverá possuir
acesso direto às credenciais
ou à conexão do banco de dados.

## 7. Hospedagem do frontend

O frontend está organizado
principalmente no diretório:

    dist/

A estratégia atual prevê
a disponibilização dos arquivos estáticos
pelo próprio backend FastAPI.

Essa organização permite
manter frontend e API na mesma origem.

Entre os benefícios estão:

- Simplificação da integração.
- Redução de configurações CORS.
- Utilização de caminhos relativos.
- Centralização da implantação.
- Simplificação dos controles de sessão.
- Preservação dos contratos HTTP.

## 8. Hospedagem do backend

O serviço de hospedagem deverá oferecer:

- Compatibilidade com Python.
- Execução de aplicações ASGI.
- Suporte ao FastAPI.
- Instalação de dependências.
- Configuração de variáveis de ambiente.
- Conexão com PostgreSQL.
- Comunicação HTTPS.
- Registros operacionais.
- Verificações de disponibilidade.
- Possibilidade de reinicialização.
- Integração com repositório Git.

A escolha definitiva do fornecedor
deverá considerar os requisitos técnicos,
os custos e as condições de utilização.

## 9. Alternativas de infraestrutura

Entre as alternativas que poderão
ser avaliadas estão:

| Serviço | Possível finalidade |
|---|---|
| Render | Hospedagem do backend |
| Railway | Hospedagem da aplicação e banco |
| Supabase | PostgreSQL gerenciado |
| Neon | PostgreSQL gerenciado |
| VPS | Infraestrutura independente |

Esses serviços representam alternativas,
não fornecedores definitivamente contratados.

A disponibilidade de planos gratuitos,
limites, preços e condições comerciais
deverá ser verificada antes da contratação.

## 10. Diretriz sobre Supabase

O Supabase poderá ser avaliado
como fornecedor de PostgreSQL.

Sua eventual utilização
não exige a adoção do Supabase Auth.

A autenticação operacional deverá
permanecer sob responsabilidade
do backend FastAPI.

Não substituir automaticamente:

- Cadastro próprio.
- Login próprio.
- Proteção Argon2id.
- Sessões operacionais.
- Controle de permissões.
- Gerenciamento de perfil.
- Solicitação comercial.

Os adaptadores históricos
de autenticação externa
não constituem o fluxo atual.

## 11. Identificação da versão

A versão consolidada
recebeu a identificação:

    Rota do Sol 2.0

A padronização planejada é:

| Elemento | Identificação |
|---|---|
| Marca pública | Rota do Sol |
| Projeto | Rota do Sol 2.0 |
| Versão documental | 2.0.0 |
| Diretório | Rota_do_Sol_V2 |
| Repositório planejado | rota-do-sol-v2 |
| Banco operacional local | rota_do_sol |
| Banco de testes local | rota_do_sol_test |

A versão documental do projeto
não implica alteração automática
da versão interna da API.

## 12. Renomeação do diretório

A renomeação do diretório principal
deverá ocorrer após a consolidação
da documentação.

Diretório planejado:

    Rota_do_Sol_V2

A organização deverá preservar:

    Rota_do_Sol_V2/
    ├── .venv/
    ├── backups/
    └── codigo/

Antes da renomeação:

1. Encerrar o servidor local.
2. Fechar os programas que utilizam a pasta.
3. Preservar os arquivos existentes.
4. Renomear o diretório principal.
5. Reabrir o código no editor.
6. Recriar o ambiente virtual.
7. Reinstalar as dependências.
8. Verificar as conexões.
9. Executar novamente os testes.
10. Validar a aplicação local.

Os bancos PostgreSQL existentes
não precisam ser renomeados
em razão da mudança do diretório.

## 13. Versionamento com Git

O Git será utilizado
para controle das alterações
do código-fonte.

Antes da inicialização ou configuração
do repositório, deverá ser verificada
a existência de histórico Git local.

Comando de verificação:

    git status

Caso não exista repositório,
a inicialização deverá ocorrer
somente após confirmar
a estratégia de preservação histórica.

Não sobrescrever históricos existentes
sem avaliação e autorização.

## 14. Repositório GitHub

O nome planejado para o repositório é:

    rota-do-sol-v2

O endereço definitivo dependerá
da conta ou organização autorizada
a receber o código-fonte.

O repositório deverá conter:

- Código-fonte do backend.
- Arquivos do frontend.
- Recursos estáticos necessários.
- Migrações.
- Scripts de inicialização.
- Testes automatizados.
- Contratos.
- Arquivos de configuração demonstrativos.
- Documentação técnica.
- Histórico de versões.
- Registros de decisões.
- Pendências identificadas.

O repositório utilizado pelo professor
deverá ser considerado conforme
as orientações acadêmicas.

Não enviar alterações diretamente
a repositórios de terceiros
sem autorização correspondente.

## 15. Proteção de arquivos sensíveis

Antes do envio ao GitHub,
deverá ser realizada uma inspeção
dos arquivos destinados ao versionamento.

Não publicar:

- Arquivos .env reais.
- Senhas do PostgreSQL.
- Tokens de autenticação.
- Chaves privadas.
- Credenciais de serviços externos.
- Bancos de dados locais.
- Exportações com dados pessoais.
- Backups sensíveis.
- Cookies de sessão.
- Hashes de credenciais.
- Logs contendo informações privadas.

Os arquivos de configuração demonstrativos
devem utilizar valores fictícios.

## 16. Arquivo .gitignore

O arquivo .gitignore foi revisado
para reduzir a inclusão indevida
de arquivos locais e sensíveis.

Entre as categorias contempladas estão:

- Ambientes virtuais.
- Arquivos de configuração privados.
- Bancos locais.
- Backups.
- Arquivos temporários.
- Cache Python.
- Cache de testes.
- Dependências Node.
- Configurações locais de ferramentas.
- Chaves privadas.

Após a configuração do Git,
deverá ser verificada a exclusão
do arquivo .env.

Comando:

    git check-ignore -v .env

O resultado deverá confirmar
a regra de exclusão correspondente.

O .gitignore não remove automaticamente
arquivos sensíveis já versionados.

## 17. Revisão antes do primeiro commit

Antes de criar o primeiro commit
da cópia atual, verificar:

- Existência de credenciais.
- Arquivos ignorados.
- Arquivos temporários.
- Backups desnecessários.
- Recursos estáticos.
- Dependências.
- Documentação.
- Arquivos de grande tamanho.
- Referências locais.
- Estado do repositório.
- Histórico disponível.

A inclusão dos arquivos deverá ocorrer
somente após essa revisão.

Não utilizar envio forçado
como procedimento padrão.

## 18. Estratégia de commits

Os commits deverão representar
alterações efetivamente realizadas.

Exemplos de mensagens possíveis:

    chore: consolidate Rota do Sol 2.0

    docs: update technical documentation

    feat: integrate operational authentication

    test: validate profile and commercial requests

    fix: prepare secure production configuration

As mensagens são exemplos.

Não criar artificialmente
um histórico de commits anteriores
para simular etapas não registradas.

## 19. Preservação do histórico

Os documentos relacionados
às arquiteturas anteriores
estão organizados em:

    [arquivo historico externo]

Esses registros permitem acompanhar:

- Evolução arquitetural.
- Implementações anteriores.
- Decisões técnicas.
- Testes históricos.
- Limitações anteriores.
- Alterações de estratégia.
- Transição para PostgreSQL.
- Evolução da autenticação.

A documentação histórica
não substitui o histórico Git original.

Caso o histórico Git anterior
não esteja presente na cópia atual,
essa limitação deverá ser registrada.

## 20. Banco de dados de produção

A implantação deverá utilizar
uma instância PostgreSQL
compatível com a arquitetura atual.

O banco deverá possuir:

- Credenciais próprias.
- Conexão autorizada.
- Comunicação protegida.
- Permissões adequadas.
- Suporte às migrações.
- Capacidade de armazenamento.
- Política de backup.
- Procedimento de recuperação.
- Monitoramento de disponibilidade.

Não utilizar o banco de testes
como banco de produção.

## 21. Separação dos ambientes

Deverão permanecer distintos:

| Ambiente | Finalidade |
|---|---|
| Desenvolvimento | Implementação e validação local |
| Testes | Verificações automatizadas |
| Produção | Aplicação disponibilizada |

Cada ambiente deverá utilizar
configurações e credenciais apropriadas.

Os testes automatizados destrutivos
não deverão ser executados
contra o banco de produção.

## 22. Restrições atuais do backend

A configuração atual foi preparada
para execução local controlada.

O arquivo:

    backend/app/config.py

possui restrições relacionadas
às conexões PostgreSQL
e à origem da aplicação.

Entre as condições atuais estão:

- Endereços de banco limitados a loopback.
- Restrições de APP_URL.
- Validação do driver PostgreSQL.
- Separação do banco de testes.
- Restrições de parâmetros da conexão.

Essas condições representam
um bloqueio técnico
para implantação externa direta.

A publicação exige adaptação
controlada dessas configurações.

## 23. Adequação da configuração

A configuração de produção
deverá permitir conexões autorizadas
com PostgreSQL remoto.

A adaptação deverá preservar:

- Validação da URL do banco.
- Proteção das credenciais.
- Separação dos ambientes.
- Restrições de conexões inadequadas.
- Verificação de origem.
- Comunicação protegida.
- Controle de disponibilidade.

Não remover indiscriminadamente
as validações existentes.

A implementação deverá distinguir
as necessidades de desenvolvimento
das necessidades de produção.

## 24. Conexão PostgreSQL remota

A conexão deverá utilizar
uma URL compatível com SQLAlchemy
e Psycopg.

Estrutura ilustrativa:

    postgresql+psycopg://USUARIO:SENHA@HOST:5432/BANCO

A configuração de SSL
deverá seguir os requisitos
do fornecedor escolhido.

Parâmetros como sslmode
deverão ser avaliados
na adaptação da configuração.

Quando disponível e aplicável,
deverá ser priorizada
a verificação da identidade
do servidor de banco.

A URL real deverá permanecer
exclusivamente no ambiente do servidor.

## 25. Permissões do PostgreSQL

A implantação deverá avaliar
os privilégios necessários
para execução da aplicação.

Entre os aspectos estão:

- Permissão de conexão.
- Acesso aos esquemas.
- Leitura e escrita nas tabelas.
- Utilização de sequências.
- Execução das migrações.
- Restrições de acesso público.
- Políticas de segurança por linha.

A migração histórica 0002
inclui mecanismos de RLS
relacionados à arquitetura anterior.

A aplicação efetiva dessas políticas,
os privilégios do usuário de conexão
e a propriedade das tabelas
deverão ser conferidos.

Não conceder privilégios administrativos
amplos sem necessidade comprovada.

Sempre que viável,
separar a identidade de migração
da identidade de execução normal.

## 26. Variáveis de ambiente

As configurações deverão ser fornecidas
por mecanismos seguros da hospedagem.

| Variável | Finalidade |
|---|---|
| AUTH_PROVIDER | Identificação do provedor |
| DATABASE_URL | Conexão PostgreSQL |
| APP_URL | Origem pública da aplicação |
| AUTH_ENABLED | Disponibilidade da autenticação |
| REGISTRATION_ENABLED | Disponibilidade do cadastro |
| PRIVACY_READY | Condição de prontidão de privacidade |
| PRIVACY_CONTROLLER | Identificação do controlador |
| PRIVACY_CONTACT | Canal de contato |
| SITES_DEV_PREVIEW | Controle do modo de desenvolvimento |

A variável TEST_DATABASE_URL
deverá ser utilizada somente
nos ambientes destinados a testes.

Não inserir valores reais
na documentação ou no repositório.

## 27. Configuração inicial de produção

A implantação pública inicial
deverá preservar os bloqueios
de autenticação e cadastro
enquanto as condições legais
e técnicas estiverem pendentes.

Configuração ilustrativa:

    AUTH_PROVIDER=local
    APP_URL=https://DOMINIO-DEFINIDO
    AUTH_ENABLED=0
    REGISTRATION_ENABLED=0
    PRIVACY_READY=0
    SITES_DEV_PREVIEW=0

Os valores representam
uma configuração planejada.

Sua compatibilidade deverá ser validada
após a adaptação do backend
para execução em produção.

Não utilizar:

    AUTH_ENABLED=development
    REGISTRATION_ENABLED=development
    SITES_DEV_PREVIEW=1

como configuração pública.

## 28. Credenciais de produção

As credenciais utilizadas
no ambiente de produção
deverão ser novas e independentes
das credenciais locais.

Entre as diretrizes estão:

- Utilizar senhas fortes.
- Restringir o acesso às configurações.
- Evitar compartilhamento por mensagens.
- Não incluir credenciais no código.
- Não registrar segredos em logs.
- Substituir credenciais comprometidas.
- Revogar acessos desnecessários.
- Utilizar os mecanismos de segredos
  disponibilizados pela hospedagem.

As credenciais de desenvolvimento
não deverão ser reutilizadas.

## 29. Migrações em produção

O esquema deverá ser preparado
por meio do Alembic.

Comando previsto:

    python -m alembic upgrade head

A revisão atual validada localmente é:

    0004_operational_schema

Antes da execução em produção,
deverão ser avaliados:

- Estado do banco.
- Revisão existente.
- Permissões.
- Compatibilidade do PostgreSQL.
- Políticas RLS.
- Impacto das alterações.
- Existência de backup,
  quando houver dados anteriores.

As migrações deverão ser executadas
de maneira controlada.

Evitar execução concorrente
por múltiplas instâncias da aplicação.

## 30. Inicialização do catálogo

A carga inicial utiliza:

    python -m backend.scripts.bootstrap

O procedimento verifica
a existência de registros no catálogo
antes de executar a carga inicial.

O comportamento deverá ser validado
no ambiente publicado.

O catálogo principal contém
seis registros operacionais.

Não executar cargas destrutivas
sobre dados existentes.

## 31. Migração dos dados anteriores

A arquitetura atual utiliza PostgreSQL.

Os registros históricos
de outras infraestruturas
não foram integralmente transferidos.

Uma eventual migração deverá considerar:

- Origem dos dados.
- Compatibilidade dos esquemas.
- Autorização para transferência.
- Integridade das informações.
- Dados pessoais.
- Proteção das credenciais.
- Identificadores.
- Relacionamentos.
- Validação dos resultados.

A criação de um novo banco
não representa migração automática
dos usuários anteriores.

As contas fictícias de desenvolvimento
não precisam ser transferidas
para o ambiente público.

## 32. Configuração do serviço de hospedagem

O projeto possui o arquivo:

    render.yaml

Esse arquivo pertence
ao planejamento anterior de publicação.

Antes de sua utilização,
deverão ser revisados:

- Versão do Python.
- Diretório de execução.
- Instalação das dependências.
- Comando de inicialização.
- Execução das migrações.
- Inicialização do catálogo.
- Variáveis de ambiente.
- Porta do serviço.
- Verificação de disponibilidade.
- Configuração do banco.
- Recursos estáticos.
- Condições do plano contratado.

A existência do arquivo
não comprova compatibilidade
com a arquitetura atual.

## 33. Instalação das dependências

Comando previsto para construção:

    python -m pip install -r backend/requirements.txt

A hospedagem deverá utilizar
uma versão Python compatível
com as dependências do projeto.

A versão validada localmente é:

    Python 3.12.10

A instalação deverá ser confirmada
por registros do ambiente de construção.

## 34. Inicialização do backend

Em desenvolvimento, utiliza-se:

    python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload

Em hospedagem compatível,
um comando possível é:

    python -m uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT

O comando de produção
depende das convenções do fornecedor.

A opção --reload não deverá
ser utilizada como configuração
normal de produção.

O serviço deverá utilizar
a porta atribuída pela hospedagem.

## 35. Recursos estáticos

A implantação deverá preservar
os arquivos necessários
à apresentação do portal.

Entre eles estão:

- HTML.
- CSS.
- JavaScript.
- Logotipos.
- Fotografias.
- Dados turísticos.
- Arquivos JSON.
- Preferências de idioma.
- Preferências de tema.
- Documentos legais.

O conteúdo de dist/
deverá ser inspecionado
antes do versionamento.

As exclusões de dist/client
e dist/server no .gitignore
deverão ser verificadas
quanto ao impacto na implantação.

## 36. Domínio próprio

A estratégia prevê
a utilização de domínio independente.

O domínio definitivo
ainda deverá ser escolhido.

A escolha deverá considerar:

- Identidade do projeto.
- Disponibilidade.
- Facilidade de memorização.
- Custo de registro.
- Custo de renovação.
- Responsabilidade administrativa.
- Configuração DNS.
- Compatibilidade com a hospedagem.

Não registrar ou contratar
um domínio sem autorização.

## 37. Configuração DNS

Após a definição do domínio,
deverão ser configurados
os registros exigidos pela hospedagem.

Entre os tipos possíveis estão:

- A.
- AAAA.
- CNAME.
- TXT.

Os valores deverão ser fornecidos
pelos serviços efetivamente escolhidos.

Não utilizar endereços fictícios
como configuração definitiva.

A propagação e a resolução DNS
deverão ser verificadas.

## 38. Comunicação HTTPS

A publicação deverá utilizar HTTPS.

Entre os requisitos estão:

- Certificado válido.
- Domínio correspondente.
- Redirecionamento seguro,
  quando aplicável.
- Proteção das credenciais.
- Compatibilidade com cookies Secure.
- Ausência de conteúdo misto inseguro.
- Renovação adequada do certificado.

A configuração deverá considerar
o proxy reverso da hospedagem.

## 39. Proxy reverso e origem pública

A aplicação utiliza verificações
relacionadas à origem das requisições
e ao esquema de comunicação.

Em hospedagens com proxy reverso,
o HTTPS poderá ser encerrado
antes de a requisição chegar ao FastAPI.

Deverão ser avaliados:

- Cabeçalhos encaminhados pelo proxy.
- Proxies efetivamente confiáveis.
- Reconhecimento do esquema HTTPS.
- Identificação do host público.
- Endereço IP utilizado nos limites.
- Validação de origem.
- Compatibilidade com APP_URL.

Não confiar indiscriminadamente
em cabeçalhos encaminhados
por clientes externos.

A configuração incorreta
poderá impedir a autenticação
ou comprometer controles de segurança.

## 40. Cookies de autenticação

O cookie operacional utiliza:

    __Host-rota_session

| Atributo | Configuração |
|---|---|
| HttpOnly | Ativo |
| Secure | Ativo |
| SameSite | Lax |
| Path | / |
| Duração | 7 dias |

A publicação deverá verificar
a compatibilidade desses atributos
com o domínio definitivo.

Não desabilitar Secure
como solução para problemas
de configuração HTTPS.

## 41. Proteção contra CSRF

A arquitetura utiliza
verificação de origem
e token CSRF.

As operações autenticadas de escrita
deverão preservar esses controles.

O frontend utiliza o cabeçalho:

    X-CSRF-Token

A implantação deverá validar
o funcionamento desses mecanismos
na origem pública definitiva.

## 42. Autenticação própria

A versão 2.0 utiliza:

- Cadastro próprio.
- Login próprio.
- Argon2id.
- Tokens opacos.
- Sessões persistentes.
- Controle de permissões.
- Revogação de sessões.
- Limitação de tentativas.
- Proteção contra CSRF.

A publicação deverá preservar
esses mecanismos.

Não substituir a autenticação própria
por mecanismos externos
sem decisão arquitetural correspondente.

## 43. Limitação de tentativas em produção

Os controles de autenticação
e cadastro utilizam registros
persistidos no PostgreSQL.

A publicação deverá verificar:

- Identificação adequada dos clientes.
- Comportamento atrás do proxy.
- Persistência dos limites.
- Compatibilidade entre instâncias.
- Tratamento de respostas HTTP 429.
- Prevenção de exposição de dados.

A configuração do proxy
não deverá permitir falsificação
da identidade utilizada
nos controles de segurança.

## 44. Privacidade e LGPD

A disponibilização pública
das funcionalidades autenticadas
depende de avaliação das condições
de segurança e privacidade.

Entre os elementos necessários estão:

- Identificação formal do controlador.
- Canal de atendimento.
- Finalidades do tratamento.
- Bases legais aplicáveis.
- Política de retenção.
- Direitos dos titulares.
- Compartilhamento de dados.
- Responsabilidades dos fornecedores.
- Procedimentos de segurança.
- Resposta a incidentes.

A publicação do portal turístico
não representa autorização automática
para abertura do cadastro público.

## 45. Responsabilidades internas

A organização interna do projeto
estabeleceu:

| Responsabilidade | Identificação |
|---|---|
| Gerencial | Erica Graciano |
| Operacional | Renan Souza |
| Decisões relacionadas à privacidade | Em conjunto |

Canal de contato:

    tur.rotadosol@gmail.com

A identificação interna
não substitui a definição jurídica
do controlador dos dados pessoais.

## 46. Termos de uso e política de privacidade

Os documentos disponíveis são:

    /terms.html
    /privacy.html

A versão dos termos exigida
pelo backend atual é:

    2026-11-11-minuta-v2

Antes da habilitação pública
do cadastro, deverá ser verificada
a correspondência entre:

- Documentos efetivamente apresentados.
- Versão registrada.
- Arquitetura publicada.
- Finalidades do tratamento.
- Responsabilidades definidas.
- Condições jurídicas aplicáveis.

A aprovação técnica da aplicação
não substitui a avaliação jurídica.

## 47. Habilitação pública da autenticação

A autenticação pública
somente deverá ser habilitada
após avaliação e autorização.

Entre as condições estão:

- HTTPS operacional.
- Banco protegido.
- Origem corretamente configurada.
- Sessões validadas.
- Controles de segurança verificados.
- Documentos legais revisados.
- Controlador identificado.
- Canal de contato definido.
- Condições de privacidade atendidas.

As variáveis de disponibilidade
não deverão ser alteradas
apenas para contornar bloqueios.

## 48. Funcionalidades não concluídas

A publicação não deverá apresentar
como operacionais os módulos pendentes.

Entre eles estão:

- Google OAuth.
- Confirmação de e-mail.
- Recuperação de senha.
- Autenticação multifator.
- Gerenciamento comercial completo.
- Aprovação comercial.
- Rejeição comercial.
- Moderação operacional.
- Administração operacional.
- Exclusão de conta pela interface.

Essas limitações deverão permanecer
documentadas na versão publicada.

## 49. Verificação de disponibilidade

A aplicação disponibiliza:

    GET /api/health

E:

    GET /api/health/ready

Esses endpoints deverão ser avaliados
durante a implantação.

A verificação de disponibilidade
não substitui os testes
das funcionalidades completas.

O endpoint de prontidão
deverá ser utilizado conforme
seu contrato efetivo.

## 50. Monitoramento operacional

A infraestrutura deverá permitir
o acompanhamento de:

- Disponibilidade da aplicação.
- Respostas HTTP.
- Erros do backend.
- Falhas de conexão.
- Consumo de recursos.
- Reinicializações.
- Tempo de resposta.
- Disponibilidade do banco.
- Limites do serviço.
- Validade do certificado.

Os registros operacionais
não deverão expor credenciais
ou dados pessoais desnecessários.

## 51. Backup e recuperação

A estratégia de produção
deverá estabelecer procedimentos
de backup e recuperação.

Entre os elementos estão:

- Frequência dos backups.
- Proteção dos arquivos.
- Controle de acesso.
- Retenção.
- Recuperação do PostgreSQL.
- Recuperação do código.
- Validação das cópias.
- Procedimentos de restauração.

O GitHub preserva código versionado,
mas não substitui backup
dos dados operacionais.

A capacidade de restauração
deverá ser verificada.

## 52. Estratégia de reversão

A publicação deverá considerar
a possibilidade de retorno
a uma versão anterior.

A reversão poderá envolver:

- Código-fonte.
- Configuração da hospedagem.
- Variáveis de ambiente.
- Recursos estáticos.
- Migrações compatíveis.
- Restauração de dados,
  quando necessária.

A reversão do código
não garante reversão segura
do esquema do banco.

Alterações de banco deverão possuir
procedimentos específicos.

## 53. Preservação do endereço anterior

O endereço público anterior
deverá permanecer preservado
até a validação da nova infraestrutura.

Não realizar antecipadamente:

- Exclusão da aplicação anterior.
- Alteração irreversível do endereço.
- Encaminhamento não validado.
- Remoção de dados.
- Desativação de recursos existentes.

A substituição definitiva
deverá ocorrer somente após
a verificação da nova origem
e autorização correspondente.

## 54. Validação local anterior à publicação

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

Também foram validados localmente:

- Portal turístico.
- Cadastro.
- Login.
- Sessões.
- Logout.
- Atualização do nome completo.
- Solicitação comercial.
- Persistência no PostgreSQL.

Esses resultados constituem
a referência de validação local.

Não representam homologação
em hospedagem independente.

## 55. Validação após adaptação

Após as alterações necessárias
para publicação, deverão ser executados
novamente os testes automatizados.

Comando:

    python -m pytest -q -rs --tb=short

O resultado deverá ser comparado
com a referência local anterior.

Eventuais regressões
deverão ser investigadas
antes da implantação definitiva.

## 56. Roteiro de validação da publicação

| ID | Verificação | Situação inicial |
|---|---|---|
| PUB-001 | Repositório GitHub disponível | Pendente |
| PUB-002 | Instalação das dependências | Pendente |
| PUB-003 | Construção da aplicação | Pendente |
| PUB-004 | Inicialização do FastAPI | Pendente |
| PUB-005 | Conexão PostgreSQL remota | Pendente |
| PUB-006 | Migrações aplicadas | Pendente |
| PUB-007 | Inicialização do catálogo | Pendente |
| PUB-008 | Endpoint de saúde | Pendente |
| PUB-009 | Endpoint de prontidão | Pendente |
| PUB-010 | Carregamento do portal | Pendente |
| PUB-011 | Carregamento dos recursos estáticos | Pendente |
| PUB-012 | Disponibilidade do domínio | Pendente |
| PUB-013 | Resolução DNS | Pendente |
| PUB-014 | Certificado HTTPS | Pendente |
| PUB-015 | Verificação da origem | Pendente |
| PUB-016 | Proteção dos arquivos sensíveis | Pendente |
| PUB-017 | Bloqueios de autenticação | Pendente |
| PUB-018 | Bloqueios de cadastro | Pendente |
| PUB-019 | Documentos legais disponíveis | Pendente |
| PUB-020 | Validação do portal público | Pendente |

Os resultados deverão ser registrados
somente após execução real.

## 57. Validação das funcionalidades autenticadas

Os seguintes cenários deverão ser
avaliados em ambiente controlado
compatível com a infraestrutura publicada.

| ID | Verificação | Situação inicial |
|---|---|---|
| AUTH-PUB-001 | Cadastro autorizado | Pendente |
| AUTH-PUB-002 | Login | Pendente |
| AUTH-PUB-003 | Cookie de sessão | Pendente |
| AUTH-PUB-004 | Persistência da sessão | Pendente |
| AUTH-PUB-005 | Proteção CSRF | Pendente |
| AUTH-PUB-006 | Consulta de perfil | Pendente |
| AUTH-PUB-007 | Atualização de perfil | Pendente |
| AUTH-PUB-008 | Solicitação comercial | Pendente |
| AUTH-PUB-009 | Persistência no PostgreSQL | Pendente |
| AUTH-PUB-010 | Logout | Pendente |
| AUTH-PUB-011 | Revogação da sessão | Pendente |
| AUTH-PUB-012 | Controle de permissões | Pendente |
| AUTH-PUB-013 | Limitação de tentativas | Pendente |
| AUTH-PUB-014 | Persistência após reinício | Pendente |

Esses testes deverão utilizar
contas fictícias e condições autorizadas.

Não abrir o cadastro público
exclusivamente para executar testes.

## 58. Critérios de aceitação do portal público

A publicação inicial do portal
deverá atender aos seguintes critérios:

- Aplicação disponível.
- Domínio ou endereço público válido.
- HTTPS operacional.
- Frontend carregado corretamente.
- API disponível.
- Banco PostgreSQL conectado.
- Catálogo principal disponível.
- Imagens carregadas.
- Navegação funcional.
- Pesquisa e filtros funcionais.
- Documentos legais acessíveis.
- Credenciais protegidas.
- Bloqueios privados preservados.
- Ausência de falhas críticas conhecidas
  nos cenários avaliados.

A aceitação do portal público
é independente da autorização
para habilitar cadastro e login públicos.

## 59. Custos da infraestrutura

A contratação deverá considerar:

| Componente | Situação |
|---|---|
| Hospedagem do backend | A definir |
| PostgreSQL gerenciado | A definir |
| Domínio | A definir |
| Certificado HTTPS | Conforme fornecedor |
| Armazenamento adicional | Conforme necessidade |
| Backup | Conforme infraestrutura |
| Monitoramento | Conforme infraestrutura |

Não existe orçamento definitivo
aprovado neste documento.

Os custos deverão ser verificados
antes da criação de recursos.

Planos gratuitos não constituem
garantia de disponibilidade permanente.

## 60. Limitações de planos gratuitos

A avaliação de hospedagem
deverá considerar possíveis condições como:

- Suspensão por inatividade.
- Inicialização demorada.
- Limites de armazenamento.
- Limites de processamento.
- Limites de transferência.
- Limites de conexões PostgreSQL.
- Restrições de backup.
- Expiração de recursos.
- Necessidade de método de pagamento.
- Alterações nas condições comerciais.

Essas condições dependem
do fornecedor efetivamente escolhido.

Não assumir que a infraestrutura
será gratuita indefinidamente.

## 61. Sequência planejada de implantação

### Etapa 1 — Documentação

- Finalizar os documentos principais.
- Atualizar as pendências.
- Verificar as referências.
- Preservar os registros históricos.

### Etapa 2 — Organização local

- Renomear o diretório.
- Recriar o ambiente virtual.
- Verificar as dependências.
- Validar as conexões.
- Executar os testes.

### Etapa 3 — Versionamento

- Verificar o histórico Git.
- Inspecionar os arquivos.
- Confirmar o repositório autorizado.
- Criar os commits correspondentes.
- Publicar o código-fonte.

### Etapa 4 — Preparação da infraestrutura

- Escolher a hospedagem.
- Escolher o PostgreSQL.
- Verificar os custos.
- Configurar as credenciais.
- Adaptar o backend.

### Etapa 5 — Implantação

- Instalar as dependências.
- Aplicar as migrações.
- Inicializar o catálogo.
- Iniciar o serviço.
- Verificar a disponibilidade.

### Etapa 6 — Domínio e segurança

- Configurar o domínio.
- Configurar DNS.
- Validar HTTPS.
- Verificar os controles de segurança.
- Preservar os bloqueios de privacidade.

### Etapa 7 — Homologação

- Executar os testes previstos.
- Registrar as evidências.
- Corrigir falhas críticas.
- Validar a aplicação publicada.

### Etapa 8 — Entrega acadêmica

- Coletar feedback real.
- Documentar os refinamentos.
- Consolidar o MVP.
- Preparar os slides.
- Realizar a apresentação.

## 62. Escopo da entrega acadêmica

A publicação deverá apoiar
as atividades previstas
na disciplina Projeto de Extensão Integrador V.

| Atividade | Finalidade |
|---|---|
| Exercício 4 | Coleta de feedback de usuários reais |
| Exercício 5 | Documentação dos refinamentos |
| Exercício 6 | Apresentação do MVP aprimorado |
| Exercício 7 | Slides e apresentação acadêmica |

A avaliação do portal público
poderá ser realizada sem exigir
cadastro de usuários.

As evidências deverão corresponder
a utilizações efetivamente realizadas.

## 63. Controle de escopo

A prioridade da versão atual
é a consolidação e entrega
do produto mínimo viável.

Não deverão ser incorporadas
novas funcionalidades complexas
sem necessidade correspondente.

As atividades prioritárias são:

- Correções indispensáveis.
- Segurança.
- Compatibilidade de implantação.
- Documentação.
- Validação.
- Publicação.
- Entrega acadêmica.

Os módulos não concluídos
deverão permanecer registrados
como possibilidades de continuidade.

## 64. Situação consolidada

| Componente | Situação |
|---|---|
| Arquitetura Full Stack | Implementada |
| FastAPI local | Validado |
| PostgreSQL local | Validado |
| Migrações locais | Aplicadas |
| Catálogo turístico | Operacional |
| Autenticação própria | Validada localmente |
| Perfil pessoal | Operacional localmente |
| Solicitação comercial | Operacional localmente |
| Testes automatizados | Executados |
| Documentação principal | Em consolidação |
| Renomeação do diretório | Pendente |
| Repositório GitHub 2.0 | Pendente |
| Adaptação para produção | Pendente |
| Hospedagem definitiva | A definir |
| PostgreSQL remoto | A definir |
| Domínio próprio | A definir |
| HTTPS público | Pendente |
| Cadastro público | Bloqueado até autorização |
| Homologação em produção | Pendente |
| Entrega acadêmica | Em preparação |

## 65. Preservação do planejamento anterior

O documento original de publicação
foi destinado à preservação em:

    [arquivo historico externo]

Esse registro contém:

- Estratégia anterior com Render.
- Integração planejada com Supabase.
- Configuração histórica de publicação.
- Considerações sobre RLS.
- Dependências externas.
- Restrições de segurança.
- Pendências jurídicas.
- Autorização histórica de 10/11/2026.

As decisões anteriores
devem ser interpretadas
no contexto da etapa correspondente.

Não representam autorização automática
para contratar recursos atuais
ou modificar serviços existentes.

## 66. Documentação complementar

- [README principal](../README.md)
- [Histórico de versões](../CHANGELOG.md)
- [Desenvolvimento local](DESENVOLVIMENTO_LOCAL.md)
- [Decisões arquiteturais](DECISOES_ARQUITETURAIS.md)
- [Autenticação](AUTENTICACAO.md)
- [Relatório de autenticação](RELATORIO_AUTENTICACAO.md)
- [Relatório local](RELATORIO_LOCAL.md)
- [Testes e evidências](TESTES_AUTENTICACAO.md)
- [Interações e privacidade](INTERACOES_E_PRIVACIDADE.md)
- [Evolução do projeto](EVOLUCAO_DO_PROJETO.md)
- [Histórico de implementação](HISTORICO_IMPLEMENTACAO.md)
- [Módulo de Moderação](MODULO_MODERACAO.md)
- [Defesa técnica](DEFESA_AUTENTICACAO.md)
- [Documentação do backend](../backend/README.md)
- [Documentação do frontend](../dist/README.md)
- Planejamento original de publicação (arquivado separadamente)
- Índice histórico (arquivado separadamente)
- [Pendências do projeto](../DOCUMENTACAO_PENDENTE.md)

## 67. Considerações finais

O Rota do Sol 2.0 possui
uma arquitetura Full Stack
validada em ambiente local.

A publicação independente
representa a próxima etapa
de consolidação tecnológica.

A implantação deverá preservar
o código, a identidade visual,
a autenticação própria,
a persistência em PostgreSQL
e os controles de segurança.

A infraestrutura definitiva
deverá ser escolhida
com base em critérios técnicos,
econômicos e operacionais.

A disponibilização pública
deverá respeitar as condições
de segurança e privacidade.

Nenhuma implantação deverá ser
considerada concluída
antes da execução e documentação
das verificações correspondentes.

---

**Projeto:** Rota do Sol 2.0

**Instituição:** Universidade de Vassouras

**Disciplina:** Projeto de Extensão Integrador V

**Classificação:** Planejamento técnico de publicação,
implantação e homologação.

**Última atualização:** 04/12/2026.
