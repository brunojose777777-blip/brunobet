import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

# Troca tudo pra BTC
t = t.replace("BrunoCoin", "BTC")
t = t.replace("BRUNOCOIN", "BTC")
t = t.replace("BrunoCoin", "BTC")

bloco = '''
<div class="card"><h3>₿ BRUNOBET 100% BITCOIN</h3>
<p style="font-size:12px;color:#aaa">1 BTC = 100.000.000 sats | Jogo fictício - BTC fictício</p>
<p>💰 Sua Carteira BTC: <b id="saldoBTC" style="font-size:22px;color:#f7931a">0.10000000 BTC</b></p>
<p>= <b id="saldoSats">10.000.000</b> sats | Preço BTC: $<b id="precoBTC">65.000</b></p>
<canvas id="grafBTC" width="300" height="80" style="width:100%;background:#000;border-radius:12px"></canvas>
<p>Quanto apostar?</p>
<div style="display:flex;gap:6px">
<button onclick="setBTC(1000)">1.000 sats</button>
<button onclick="setBTC(10000)">10.000 sats</button>
<button onclick="setBTC(50000)">50.000 sats</button>
<button onclick="setBTC(100000)">100.000 sats</button>
</div>
<input id="valorBTC" type="number" value="10000" placeholder="Valor em sats">
<p>Aposta atual: <b id="apostaAtual">10.000 sats</b></p>
<button onclick="apostarBTC()" style="background:#f7931a;font-size:16px">₿ APOSTAR EM BTC</button>
<p id="resBTC"></p>
<p>Histórico BTC: <span id="histBTC"></span></p>
</div>
<script>
let saldoSats = 10000000;
let precoBTCv = 65000;
let histBTCv = [10000000];
function setBTC(v){ document.getElementById("valorBTC").value=v; document.getElementById("apostaAtual").innerText=v.toLocaleString("pt-BR")+" sats"; }
function atualizarBTC(){
  document.getElementById("saldoBTC").innerText=(saldoSats/100000000).toFixed(8)+" BTC";
  document.getElementById("saldoSats").innerText=saldoSats.toLocaleString("pt-BR");
  document.getElementById("precoBTC").innerText=precoBTCv.toLocaleString("pt-BR");
  let cv=document.getElementById("grafBTC"); if(!cv) return; let cx=cv.getContext("2d"); cx.clearRect(0,0,300,80); cx.strokeStyle="#f7931a"; cx.lineWidth=2; cx.beginPath();
  let max=Math.max(...histBTCv); let min=Math.min(...histBTCv);
  histBTCv.forEach((v,i)=>{ let x=i/(histBTCv.length-1||1)*300; let y=80-((v-min)/(max-min||1)*60+10); if(i==0) cx.moveTo(x,y); else cx.lineTo(x,y); }); cx.stroke();
}
function apostarBTC(){
  let v=parseInt(document.getElementById("valorBTC").value)||10000;
  if(v>saldoSats){ alert("Sem sats! Você tem "+saldoSats.toLocaleString("pt-BR")+" sats"); return; }
  let ganhou=Math.random()<0.48;
  if(ganhou){ let ganho=Math.floor(v*1.9); saldoSats+=ganho-v; document.getElementById("resBTC").innerText="🟢 GREEN +"+(ganho-v).toLocaleString("pt-BR")+" sats"; try{ if(navigator.vibrate) navigator.vibrate([100,50,100]); }catch(e){} }
  else { saldoSats-=v; document.getElementById("resBTC").innerText="🔴 RED -"+v.toLocaleString("pt-BR")+" sats"; try{ if(navigator.vibrate) navigator.vibrate(300); }catch(e){} }
  histBTCv.push(saldoSats); if(histBTCv.length>30) histBTCv.shift();
  let h=document.getElementById("histBTC"); h.innerText = (ganhou?"🟢":"🔴")+" "+h.innerText;
  atualizarBTC();
}
document.getElementById("valorBTC").addEventListener("input",e=>{ document.getElementById("apostaAtual").innerText=parseInt(e.target.value||0).toLocaleString("pt-BR")+" sats"; });
setInterval(()=>{ precoBTCv=precoBTCv*(1+(Math.random()-0.48)*0.02); atualizarBTC(); },3000);
atualizarBTC();
</script>
'''

if '100% BITCOIN' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("100% BTC OK")
else:
    print("Ja e 100% BTC")

p.write_text(t)
print("PRONTO - 100% BITCOIN!")
