# Hospedagens

## Arquivos

`dist/stays-data.js`, `dist/stays.js`, `dist/stays.css`, `dist/assets/stays/`. O diálogo está em `index.html`; capa e entrada do card em `app.js`. `stays.js` depende de `escapeHTML` e `foodIcon`.

## Seleção atual

| Hospedagem | Região | Redes |
| --- | --- | --- |
| Castelhana Praia | Itaúna | Instagram e Facebook |
| Espuma da Praia | Itaúna | Instagram e Facebook |
| Pousada Canto da Vila | Centro / Vila | Instagram e Facebook |
| Pousada Pratagy | Boqueirão | Instagram e Facebook |
| Saquá Beach Hostel | Boqueirão | Instagram e Facebook |
| Pousada Vivamar | Barra Nova | Instagram e Facebook |
| Pousada Forte do Pouso | Jaconé | Instagram |
| Pousada Recanto do Quati | Vilatur | Instagram e Facebook |

Castelhana é a capa. Cada registro tem `id`, `name`, `region`, `image`, `text`, `features` e `networks`. São oito imagens da equipe, 15 links sociais e seis regiões. Os mapas abrem uma busca pelo nome, região e cidade; não são coordenadas de entrada verificadas.

## Comportamento

Abrir o card limpa o filtro regional, mostra as oito opções e bloqueia a rolagem da página ao fundo. Fechar restaura a rolagem. Selecionar região atualiza a lista e a contagem. Imagens carregam sob demanda. Botões externos abrem em nova aba com proteção de contexto.

Após a lista, Booking.com, Airbnb e Expedia levam a Saquarema. Esta inclusão é uma exceção autorizada para hospedagens à regra de retirar referências de turismo privado. O portal não realiza reservas, não exibe preços fixos e não consulta disponibilidade dessas plataformas.

## Manutenção e verificação

Edite dados em `stays-data.js`; inclua novas regiões nas opções do diálogo e traduções em `i18n-en.js`. Ao mudar a capa, atualize `app.js`. Comodidades precisam ser confirmadas diretamente com o estabelecimento.

Verificações da implementação: oito registros e imagens, filtros com dois resultados em Itaúna e Boqueirão e um nas demais regiões, 15 redes, Forte do Pouso sem Facebook, traduções das descrições/comodidades, três plataformas e sintaxe JS. Conferência visual de celular/desktop permanece pendente.

Incorporação aos capítulos oficiais: PENDENTE.
