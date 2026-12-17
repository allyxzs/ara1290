# Trilingual page for ARA 1290 (EN default, PT, ES).
PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1290 — Local Marketing Manager</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',sans-serif;background:radial-gradient(900px 520px at 10% -10%,#5b1a1a,transparent),radial-gradient(820px 520px at 112% 112%,#3d1408,transparent),#1c0d0d;color:#fff1f1}
.wrap{max-width:1180px;margin:auto;padding:22px}
header{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fff1f1;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#f87171,#fb923c);color:#10101e}
h1{font-size:clamp(30px,5vw,54px);margin:20px 0 4px;line-height:1.05}
.sub{color:#e0b8b8;max-width:760px;line-height:1.55}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);margin-top:18px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;margin-top:18px}
.kpi{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:18px;backdrop-filter:blur(12px)}
.kpi small{display:block;color:#f87171;font-weight:800;letter-spacing:.06em;text-transform:uppercase;font-size:12px}
.kpi b{font-size:clamp(26px,4vw,40px);display:block;margin-top:6px;overflow-wrap:anywhere}
.bar{height:12px;border-radius:99px;background:rgba(255,255,255,.15);overflow:hidden;margin-top:10px}
.bar i{display:block;height:100%;background:linear-gradient(90deg,#f87171,#fb923c)}
textarea{width:100%;min-height:130px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:rgba(0,0,0,.35);color:#fff1f1;padding:14px;font-family:ui-monospace,monospace}
.btn{border:0;border-radius:999px;padding:12px 24px;font-weight:800;background:linear-gradient(90deg,#f87171,#fb923c);color:#10101e;cursor:pointer;margin-top:12px}
.note{color:#e0b8b8;font-size:14px;line-height:1.55;margin-top:16px}
.chip{display:inline-block;border-radius:999px;padding:4px 12px;font-size:12px;font-weight:800;background:rgba(255,255,255,.12)}
@media(max-width:640px){.wrap{padding:14px}.card{padding:16px}}

.map{position:relative;height:430px;border-radius:24px;overflow:hidden;border:1px solid rgba(255,255,255,.16);
background:linear-gradient(rgba(255,255,255,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.07) 2px,transparent 2px),
linear-gradient(35deg,transparent 48%,rgba(251,146,60,.22) 49%,rgba(251,146,60,.22) 51%,transparent 52%),#2a1114;
background-size:72px 72px,72px 72px,100% 100%,100% 100%}
.pin{position:absolute;transform:translate(-50%,-100%);background:none;border:0;cursor:pointer;text-align:center;color:#fff1f1}
.pin i{display:block;width:34px;height:34px;margin:auto;border-radius:50% 50% 50% 4px;transform:rotate(-45deg);
background:linear-gradient(135deg,#f87171,#fb923c);border:3px solid #fff;box-shadow:0 6px 18px rgba(0,0,0,.5)}
.pin.sel i{background:linear-gradient(135deg,#fff,#fbbf24)}
.pin span{display:block;margin-top:4px;font-size:12px;font-weight:800;text-shadow:0 2px 6px #000;max-width:130px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin-top:16px}
.camp{border-radius:20px;padding:16px;background:rgba(255,255,255,.06);border:2px solid rgba(255,255,255,.13);cursor:pointer}
.camp.sel{border-color:#f87171;box-shadow:0 0 22px rgba(248,113,113,.4)}
.camp h3{margin:0 0 6px}.camp .big{font-size:34px;font-weight:800}
.st-star{background:rgba(251,191,36,.35)}.st-steady{background:rgba(52,211,153,.25)}
.st-watch{background:rgba(251,146,60,.32)}.st-pause{background:rgba(248,113,113,.38)}
.detailgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:14px}
.detailgrid div{background:rgba(255,255,255,.06);border-radius:18px;padding:16px}
.detailgrid small{color:#fca5a5;font-weight:800;text-transform:uppercase;font-size:11px;letter-spacing:.05em}
.detailgrid b{display:block;font-size:25px;margin-top:5px;overflow-wrap:anywhere}
.row{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;padding:12px 16px;border-radius:16px;background:rgba(255,255,255,.06);margin-top:10px}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1290</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>

<section class="kpis">
<div class="kpi"><small data-i18n="k_spent"></small><b id="k-spent">–</b></div>
<div class="kpi"><small data-i18n="k_leads"></small><b id="k-leads">–</b></div>
<div class="kpi"><small data-i18n="k_sales"></small><b id="k-sales">–</b></div>
<div class="kpi"><small data-i18n="k_roi"></small><b id="k-roi">–</b></div>
</section>
<section class="card"><h2 data-i18n="map"></h2>
<div class="filters pill" id="filters"><button data-ch="all" class="on" data-i18n="all"></button></div>
<div class="map" id="map"></div><div class="grid" id="grid"></div></section>
<section class="card"><h2><span data-i18n="detail"></span> — <span id="d-name">–</span></h2>
<div class="detailgrid" id="detail"></div></section>
<section class="card"><h2 data-i18n="channels"></h2><div id="channels"></div></section>
<section class="card"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={"en":{"title":"Local Marketing Manager","subtitle":"A soft-red neighborhood campaign map: pins for each district, cost per lead, conversion, ROI and efficiency score per campaign and channel — private and offline.","k_spent":"Total spent","k_leads":"Leads","k_sales":"Sales","k_roi":"Overall ROI","map":"Neighborhood campaign map","detail":"Selected campaign","channels":"By channel","cpl":"Cost per lead","cac":"Cost per sale","conversion":"Conversion","roi":"ROI","score":"Efficiency score","budget_use":"Budget used","reach":"Reach","leads":"leads","sales":"sales","spent":"spent","revenue":"revenue","all":"All channels","star":"star","steady":"steady","watch":"watch","pause":"pause","tryhint":"Paste JSON like the example ({\"campaigns\":[...]}) with budget, spent, reach, leads, sales and revenue, then analyze locally.","analyze":"Analyze campaigns","ok":"Campaigns updated.","err":"Invalid JSON or values.","limits":"Honest limits: a local organizer over campaign numbers you provide. Scores and ROI describe the past data you entered; they do not guarantee future results or replace marketing, tax or legal advice.","try":"Analyze your campaigns"},"pt":{"title":"Gestor de Marketing Local","subtitle":"Mapa vermelho-suave de campanhas do bairro: pinos por distrito, custo por lead, conversão, ROI e pontuação de eficiência por campanha e canal — privado e offline.","k_spent":"Total gasto","k_leads":"Leads","k_sales":"Vendas","k_roi":"ROI geral","map":"Mapa de campanhas do bairro","detail":"Campanha selecionada","channels":"Por canal","cpl":"Custo por lead","cac":"Custo por venda","conversion":"Conversão","roi":"ROI","score":"Pontuação de eficiência","budget_use":"Orçamento usado","reach":"Alcance","leads":"leads","sales":"vendas","spent":"gasto","revenue":"receita","all":"Todos os canais","star":"estrela","steady":"estável","watch":"observar","pause":"pausar","tryhint":"Cole JSON como o exemplo ({\"campaigns\":[...]}) com budget, spent, reach, leads, sales e revenue, e analise localmente.","analyze":"Analisar campanhas","ok":"Campanhas atualizadas.","err":"JSON ou valores inválidos.","limits":"Limites honestos: organizador local a partir de números de campanha que você fornece. Pontuações e ROI descrevem os dados passados inseridos; não garantem resultados futuros nem substituem aconselhamento de marketing, fiscal ou jurídico.","try":"Analise suas campanhas"},"es":{"title":"Gestor de Marketing Local","subtitle":"Mapa rojo suave de campañas del barrio: pines por distrito, coste por lead, conversión, ROI y puntuación de eficiencia por campaña y canal — privado y sin conexión.","k_spent":"Total gastado","k_leads":"Leads","k_sales":"Ventas","k_roi":"ROI general","map":"Mapa de campañas del barrio","detail":"Campaña seleccionada","channels":"Por canal","cpl":"Coste por lead","cac":"Coste por venta","conversion":"Conversión","roi":"ROI","score":"Puntuación de eficiencia","budget_use":"Presupuesto usado","reach":"Alcance","leads":"leads","sales":"ventas","spent":"gastado","revenue":"ingresos","all":"Todos los canales","star":"estrella","steady":"estable","watch":"observar","pause":"pausar","tryhint":"Pega JSON como el ejemplo ({\"campaigns\":[...]}) con budget, spent, reach, leads, sales y revenue, y analiza localmente.","analyze":"Analizar campañas","ok":"Campañas actualizadas.","err":"JSON o valores no válidos.","limits":"Límites honestos: organizador local a partir de números de campaña que aportas. Las puntuaciones y el ROI describen los datos pasados ingresados; no garantizan resultados futuros ni sustituyen asesoramiento de marketing, fiscal o jurídico.","try":"Analiza tus campañas"}};
const LANGKEY="ara1290-lang";
let lang=localStorage.getItem("ara1290-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0,filter="all";

function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem(LANGKEY,lang);apply();});
function money(v){return v.toLocaleString(lang==="en"?"en-US":lang==="pt"?"pt-BR":"es-ES",{maximumFractionDigits:0});}
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");}

const POS=[[16,34],[38,22],[62,38],[26,72],[54,80],[82,64],[72,16],[44,54]];
function visible(){return data.ranking.map((c,i)=>[c,i]).filter(x=>filter==="all"||x[0].channel===filter);}
function render(){const t=I18N[lang];
 document.getElementById("k-spent").textContent=money(data.total_spent);
 document.getElementById("k-leads").textContent=money(data.total_leads);
 document.getElementById("k-sales").textContent=money(data.total_sales);
 document.getElementById("k-roi").textContent=data.roi_pct.toFixed(0)+"%";
 const chans=["all"].concat(data.channels.map(c=>c.channel));
 document.getElementById("filters").innerHTML=chans.map(ch=>
  '<button data-ch="'+esc(ch)+'" class="'+(ch===filter?"on":"")+'">'+(ch==="all"?t.all:esc(ch))+'</button>').join("");
 document.querySelectorAll("[data-ch]").forEach(b=>b.onclick=()=>{filter=b.dataset.ch;render();});
 const vis=visible();
 document.getElementById("map").innerHTML=vis.map(function(x){const c=x[0],i=x[1],p=POS[i%POS.length];
  return '<button class="pin'+(i===sel?" sel":"")+'" data-i="'+i+'" style="left:'+p[0]+'%;top:'+p[1]+'%"><i></i><span>'+
   esc(c.neighborhood)+'</span></button>';}).join("");
 document.getElementById("grid").innerHTML=vis.map(function(x){const c=x[0],i=x[1];
  return '<article class="camp'+(i===sel?" sel":"")+'" data-i="'+i+'"><h3>'+esc(c.campaign)+'</h3>'+
   '<span class="chip st-'+c.status+'">'+t[c.status]+'</span> <span class="chip">'+esc(c.channel)+'</span>'+
   '<div class="big">'+c.score.toFixed(0)+'</div><small>'+t.score+' · '+t.roi+' '+c.roi_pct.toFixed(0)+'% · '+
   t.conversion+' '+c.conversion_pct.toFixed(1)+'%</small><div class="bar"><i style="width:'+
   Math.min(100,c.budget_use_pct)+'%"></i></div></article>';}).join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});
 const c=data.ranking[sel];document.getElementById("d-name").textContent=c.campaign;
 const cells=[[t.cpl,money(c.cpl)],[t.cac,money(c.cac)],[t.conversion,c.conversion_pct.toFixed(1)+"%"],
  [t.roi,c.roi_pct.toFixed(0)+"%"],[t.budget_use,c.budget_use_pct.toFixed(1)+"%"],[t.reach,money(c.reach)]];
 document.getElementById("detail").innerHTML=cells.map(x=>'<div><small>'+x[0]+'</small><b>'+x[1]+'</b></div>').join("");
 document.getElementById("channels").innerHTML=data.channels.map(ch=>
  '<div class="row"><strong>'+esc(ch.channel)+'</strong><span>'+t.spent+' '+money(ch.spent)+' · '+
  ch.leads+' '+t.leads+' · '+ch.sales+' '+t.sales+' · '+t.roi+' '+ch.roi_pct.toFixed(0)+'%</span></div>').join("");}
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/campaigns",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0;data=await r.json();sel=0;filter="all";render();document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({campaigns:[{campaign:"Centro Lunch Promo",channel:"social",neighborhood:"Centro",budget:4000,spent:3200,reach:48000,leads:640,sales:128,revenue:9600}]},null,2);
apply();
</script></body></html>
"""
