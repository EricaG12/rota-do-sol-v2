/* Tradução da interface sem alterar IDs, filtros, nomes próprios ou URLs. */
(()=>{
 const dictionary=window.rotaEnglish||{},normal=s=>s.replace(/\s+/g,' ').trim();
 const entries=Object.entries(dictionary).map(([a,b])=>[normal(a),b]).sort((a,b)=>b[0].length-a[0].length);
 const escapeRE=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 const phrases=new RegExp('(?<![\\p{L}])(?:'+entries.filter(([a])=>a.length>=4).map(([a])=>escapeRE(a)).join('|')+')(?![\\p{L}])','gu');
 const exact=new Map(entries),textSources=new WeakMap(),attributeSources=new WeakMap();
 let language=document.documentElement.lang==='en'?'en':'pt',observer;
 const store=(key,value)=>{try{localStorage.setItem(key,value)}catch{}};
 function translate(source){
  const key=normal(source);if(exact.has(key))return (source.match(/^\s*/)?.[0]||'')+exact.get(key)+(source.match(/\s*$/)?.[0]||'');
  const text=source.replace(phrases,match=>exact.get(match)||match);
  return text.replace(/(\d+) descobertas para explorar/g,'$1 discoveries to explore').replace(/(\d+) estabelecimentos na seleção/g,'$1 establishments in this selection').replace(/(\d+) eventos encontrados/g,'$1 events found').replace(/\b(\d+) dias?\b/g,'$1 days').replace(/\bDia (\d+)\b/g,'Day $1').replace(/\bperíodo\b/g,'period').replace(/\brajadas\b/g,'gusts').replace(/\bchuva\b/g,'rain').replace(/\bmodelo\b/g,'model').replace(/Foto de acervo enviada pela equipe/g,'Archive photo supplied by the team').replace(/Consultando a previsão para/g,'Fetching the forecast for').replace(/Previsão para/g,'Forecast for').replace(/Em cache/g,'Cached').replace(/Consulta /g,'Updated ');
 }
 function apply(root=document.body){
  observer?.disconnect();
  // O texto de uma opção sem value explícito também é seu valor. Fixá-lo preserva os filtros.
  root.querySelectorAll?.('option:not([value])').forEach(o=>o.setAttribute('value',o.value));
  const walker=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let node;
  while(node=walker.nextNode()){
   if(!node.parentElement||node.parentElement.closest('script,style,[data-language],.brand-logo,[contenteditable],textarea'))continue;
   const current=node.nodeValue,previous=textSources.get(node);const source=previous&&current===previous.output?previous.source:current;
   const output=language==='en'?translate(source):source;if(current!==output)node.nodeValue=output;textSources.set(node,{source,output});
  }
  root.querySelectorAll?.('[placeholder],[aria-label],[title],img[alt]').forEach(el=>{
   if(el.closest('.brand-logo,[data-language]'))return;
   let records=attributeSources.get(el)||{};
   for(const attr of ['placeholder','aria-label','title','alt']){if(!el.hasAttribute(attr))continue;const current=el.getAttribute(attr),previous=records[attr],source=previous&&current===previous.output?previous.source:current;const output=language==='en'?translate(source):source;if(current!==output)el.setAttribute(attr,output);records[attr]={source,output};}
   attributeSources.set(el,records);
  });
  observer?.observe(document.body,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:['placeholder','aria-label','title','alt']});
 }
 function controls(){document.querySelectorAll('[data-language]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.language===language)));const dark=document.documentElement.dataset.theme==='dark',button=document.querySelector('#themeToggle');button.textContent=dark?'☀':'☾';button.setAttribute('aria-pressed',String(dark));button.setAttribute('aria-label',language==='en'?(dark?'Switch to light theme':'Switch to dark theme'):(dark?'Ativar tema claro':'Ativar tema escuro'));}
 function setLanguage(next){language=next==='en'?'en':'pt';document.documentElement.lang=language==='en'?'en':'pt-BR';store('rota-language',language);apply();controls();}
 document.querySelectorAll('[data-language]').forEach(b=>b.onclick=()=>setLanguage(b.dataset.language));
 document.querySelector('#themeToggle').onclick=()=>{const next=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=next;store('rota-theme',next);controls()};
 document.querySelector('.brand-logo').addEventListener('click',e=>{e.preventDefault();history.replaceState(null,'','#inicio');window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'})});
 if(typeof ResizeObserver!=='undefined')new ResizeObserver(([entry])=>{document.documentElement.style.scrollPaddingTop=(entry.target.getBoundingClientRect().height+16)+'px'}).observe(document.querySelector('body>header'));
 observer=new MutationObserver(()=>apply());apply();controls();
 window.rotaPreferences={get language(){return language},translate,setLanguage,apply};
})();
