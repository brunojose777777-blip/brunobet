import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

bloco = '''
<div class="card"><h3>🪙 CRYPTOMANIA DENTRO DO BRUNOBET - Reaproveitado</h3>
<p>Saldo Crypto: $<b id="saldoCrypto">10000</b> | Patrimônio: $<b id="totalCrypto">10000</b></p>
<canvas id="grafCrypto" width="300" height="80" style="width:100%;background:#000;border-radius:12px"></canvas>
<div id="listaCrypto"></div>
<div id="minhasCrypto"></div>
<p style="font-size:11px;color:#aaa">Reaproveitado do CryptoMania: mercado ao vivo + carteira + gráfico - atualiza a cada 3s</p>
</div>
<script>
let saldoC=10000;
let moedasC=[
 {sim:"BTC", preco:65000, qtd:0},
 {sim:"ETH", preco:3500, qtd:0},
 {sim:"DOGE", preco:0.15, qtd:0},
 {sim:"SOL", preco:170, qtd:0},
 {sim:"BRUNO", preco:1, qtd:0}
];
let histC=[10000];
function fmtC(v){ return v>=1000 ? v.toLocaleString("pt-BR",{maximumFractionDigits:2}) : v.toFixed(5); }
function renderCrypto(){
 let total=saldoC; moedasC.forEach(m=> total+=m.preco*m.qtd);
 document.getElementById("saldoCrypto").innerText=fmtC(saldoC);
 document.getElementById("totalCrypto").innerText=fmtC(total);
 let lista=document.getElementById("listaCrypto"); lista.innerHTML="";
 moedasC.forEach((m,i)=>{
   lista.innerHTML+='<div style="display:flex;justify-content:space-between;background:#111;padding:10px;border-radius:10px;margin:5px 0"><div><b>'+m.sim+'</b><br>$'+fmtC(m.preco)+'</div><div><button onclick="comprarC('+i+')" style="background:#00ff88">COMPRAR</button><button onclick="venderC('+i+')" style="background:#ff4444;color:#fff">VENDER</button></div></div>';
 });
 let mc=document.getElementById("minhasCrypto"); mc.innerHTML="<b>Minhas:</b> ";
 moedasC.forEach(m=>{ if(m.qtd>0) mc.innerHTML+=m.sim+": "+fmtC(m.qtd)+" | "; });
 let cv=document.getElementById("grafCrypto"); if(!cv) return; let cx=cv.getContext("2d"); cx.clearRect(0,0,300,80); cx.strokeStyle="#00ff88"; cx.lineWidth=2; cx.beginPath();
 let max=Math.max(...histC); let min=Math.min(...histC);
 histC.forEach((v,i)=>{ let x=i/(histC.length-1||1)*300; let y=80-((v-min)/(max-min||1)*60+10); if(i==0) cx.moveTo(x,y); else cx.lineTo(x,y); }); cx.stroke();
}
function comprarC(i){
 let q=parseFloat(prompt("Quantas "+moedasC[i].sim+"? Preço $"+fmtC(moedasC[i].preco)));
 if(!q||q<=0) return; let custo=q*moedasC[i].preco;
 if(custo>saldoC){ alert("Sem saldo!"); return; }
 saldoC-=custo; moedasC[i].qtd+=q; renderCrypto();
}
function venderC(i){
 if(moedasC[i].qtd<=0){ alert("Você não tem "+moedasC[i].sim); return; }
 let q=parseFloat(prompt("Quantas vender? Você tem "+fmtC(moedasC[i].qtd)));
 if(!q||q>moedasC[i].qtd) return;
 saldoC+=q*moedasC[i].preco; moedasC[i].qtd-=q; renderCrypto();
}
setInterval(()=>{
 moedasC.forEach(m=>{ m.preco=m.preco*(1+(Math.random()-0.48)*0.06); });
 let total=saldoC; moedasC.forEach(m=> total+=m.preco*m.qtd); histC.push(total); if(histC.length>30) histC.shift();
 renderCrypto();
},3000);
renderCrypto();
</script>
'''

if 'CRYPTOMANIA DENTRO' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("Reaproveitado OK")
else:
    print("Ja tem")

p.write_text(t)
print("PRONTO - BRUNOBET + CRYPTOMANIA JUNTOS!")
