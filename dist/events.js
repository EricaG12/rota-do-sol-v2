/* Janela independente: preserva a agenda e os outros cards do portal. */
const cityEventsDialog=document.querySelector('#cityEventsDialog');
let cityEventsOverflow='';
function cityEventStatus(event,today){if(event.pastEdition)return'past';if(!event.start)return'pending';if(event.end<today)return'past';return event.start>today?'next':'current'}
function cityEventDate(value){return value.split('-').reverse().join('/')}
function renderCityEvents(){
 const today=new Intl.DateTimeFormat('sv-SE',{timeZone:'America/Sao_Paulo'}).format(new Date());
 const state=document.querySelector('#cityEventsState').value,cat=document.querySelector('#cityEventsCategory').value;
 const labels={past:'Edição passada',next:'Próximo',current:'Em andamento',pending:'A confirmar'};
 const order={current:0,next:1,pending:2,past:3};
 const rows=cityEvents.filter(e=>(!cat||e.category===cat)&&(!state||(state==='next'?['next','current'].includes(cityEventStatus(e,today)):cityEventStatus(e,today)===state))).sort((a,b)=>order[cityEventStatus(a,today)]-order[cityEventStatus(b,today)]||(a.start||'').localeCompare(b.start||'')||a.title.localeCompare(b.title,'pt-BR'));
 document.querySelector('#cityEventsCount').textContent=rows.length+' eventos encontrados';
 document.querySelector('#cityEventsList').innerHTML=rows.length?rows.map(e=>`<article class="city-event">${e.image?`<img src="${e.image}" alt="${escapeHTML(e.title)} — imagem da divulgação oficial" loading="lazy">`:'<div class="city-event-placeholder" aria-hidden="true">SAQUAREMA<br><span>'+escapeHTML(e.category)+'</span></div>'}<div class="city-event-body"><div class="city-event-meta">${escapeHTML(e.category)} <span>${labels[cityEventStatus(e,today)]}</span></div><h3>${escapeHTML(e.title)}</h3><p>${escapeHTML(e.text)}</p><p class="city-event-location"><b>Quando:</b> ${e.start?cityEventDate(e.start)+(e.end!==e.start?' a '+cityEventDate(e.end):''):'Datas a confirmar'}<br><b>Onde:</b> ${escapeHTML(e.place)}</p><p class="city-event-note">${escapeHTML(e.note)}</p><a class="outline" href="${e.url}" target="_blank" rel="noopener">Ver publicação oficial ↗</a>${e.image?'<small class="city-event-credit">'+escapeHTML(e.imageCredit)+(e.imagePage?' <a href="'+e.imagePage+'" target="_blank" rel="noopener">Origem da imagem ↗</a>':'')+'</small>':''}</div></article>`).join(''):'<p class="city-events-empty">Nenhum evento neste filtro. Escolha outra categoria ou consulte todos os eventos.</p>';
}
function openCityEvents(){cityEventsOverflow=document.body.style.overflow;document.body.style.overflow='hidden';document.querySelector('#cityEventsState').value='';document.querySelector('#cityEventsCategory').value='';renderCityEvents();cityEventsDialog.showModal();cityEventsDialog.scrollTop=0}
cityEventsDialog.querySelector('.city-events-close').onclick=()=>cityEventsDialog.close();
cityEventsDialog.addEventListener('close',()=>{document.body.style.overflow=cityEventsOverflow});
['#cityEventsState','#cityEventsCategory'].forEach(s=>document.querySelector(s).addEventListener('change',renderCityEvents));
