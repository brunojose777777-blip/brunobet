import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

bloco = '''
<div class="card"><h3>🎡 ROLETA PROFISSIONAL</h3>
<p>Saldo: <b id="saldoRoleta">1000</b> BrunoCoin</p>
<canvas id="roda" width="300" height="300" style="width:100%;max-width:300px;background:#111;border-radius:50%"></canvas>
<p><b id="numRoleta" style="font-size:28px">🎡 GIRE!</b></p>
<p>Quanto apostar?</p>
<div style="display:flex;gap:6px"><button onclick="setValor(10)">10</button><button onclick="setValor(50)">50</button><button onclick="setValor(100)">100</button><button onclick="setValor(500)">500</button></div>
<input id="valorRoleta" type="number" value="100" style="margin-top:8px">
<p>Aposta em:</p>
<div style="display:flex;gap:6px"><button onclick="setCor('vermelho')" id="btnVermelho" style="background:#ff4444">🔴 VERMELHO 2x</button><button onclick="setCor('preto')" id="btnPreto" style="background:#222;color:#fff">⚫ PRETO 2x</button><button onclick="setCor('verde')" id="btnVerde" style="background:#00ff88">🟢 VERDE 14x</button></div>
<p id="escolhaRoleta">Escolhido: VERMELHO</p>
<button onclick="girarRoleta()" style="background:#ffd700;font-size:18px;padding:16px">🎡 GIRAR ROLETA</button>
<p id="resRoleta"></p>
<div id="histRoleta" style="font-size:20px"></div>
</div>
<script>
let saldoR=1000; let escolha="vermelho"; let girando=false; let angulo=0; let histR=[];
let numeros=[0,32,15,19,4,21,2,25,17,34,6,27,13,36,11,30,8,23,10,5,24,16,33,1,20,14,31,9,22,18,29,7,28,12,35,3,26];
function setValor(v){ document.getElementById("valorRoleta").value=v; }
function setCor(c){ escolha=c; document.getElementById("escolhaRoleta").innerText="Escolhido: "+c.toUpperCase(); }
function desenhaRoda(){
  let cv=document.getElementById("roda"); let cx=cv.getContext("2d");
  cx.clearRect(0,0,300,300); cx.save(); cx.translate(150,150); cx.rotate(angulo);
  for(let i=0;i<numeros.length;i++){
    let a=i/numeros.length*Math.PI*2;
    cx.beginPath(); cx.moveTo(0,0); cx.arc(0,0,140,a,a+Math.PI*2/numeros.length); cx.closePath();
    let n=numeros[i]; cx.fillStyle = n===0 ? "#00ff88" : (i%2===0 ? "#ff4444" : "#222");
    cx.fill(); cx.strokeStyle="#fff"; cx.stroke();
    cx.save(); cx.rotate(a+Math.PI/numeros.length); cx.fillStyle="#fff"; cx.font="bold 11px Arial"; cx.fillText(n, 105, 4); cx.restore();
  }
  cx.restore();
  cx.fillStyle="#ffd700"; cx.beginPath(); cx.moveTo(150,0); cx.lineTo(140,25); cx.lineTo(160,25); cx.fill();
}
desenhaRoda();
function girarRoleta(){
  if(girando) return; girando=true;
  let valor=parseInt(document.getElementById("valorRoleta").value)||100;
  if(valor>saldoR){ alert("Saldo insuficiente!"); girando=false; return; }
  if(valor<=0){ alert("Coloca um valor!"); girando=false; return; }
  saldoR-=valor; document.getElementById("saldoRoleta").innerText=saldoR;
  let voltas=Math.random()*5+5; let alvo=Math.floor(Math.random()*numeros.length);
  let totalAngulo=voltas*Math.PI*2 + (alvo/numeros.length*Math.PI*2);
  let inicio=angulo; let inicioT=Date.now();
  function anima(){
    let p=(Date.now()-inicioT)/4000;
    if(p>=1){ p=1; }
    let ease=1-Math.pow(1-p,3);
    angulo=inicio+totalAngulo*ease;
    desenhaRoda();
    if(p<1){ requestAnimationFrame(anima); }
    else {
      let num=numeros[alvo];
      let cor = num===0 ? "verde" : (alvo%2===0 ? "vermelho" : "preto");
      let ganhou = cor===escolha;
      let ganho = 0;
      if(ganhou){ ganho = cor==="verde" ? valor*14 : valor*2; saldoR+=ganho; }
      document.getElementById("saldoRoleta").innerText=saldoR;
      document.getElementById("numRoleta").innerText="🎡 Saiu "+num+" - "+cor.toUpperCase();
      document.getElementById("resRoleta").innerText = ganhou ? "🟢 GREEN +"+(ganho-valor) : "🔴 RED -"+valor;
      if(ganhou){ try{ if(navigator.vibrate) navigator.vibrate([100,50,100]); }catch(e){} }
      else { try{ if(navigator.vibrate) navigator.vibrate(300); }catch(e){} }
      histR.unshift(num===0?"🟢":(cor==="vermelho"?"🔴":"⚫")); if(histR.length>10) histR.pop();
      document.getElementById("histRoleta").innerText=histR.join(" ");
      girando=false;
    }
  }
  anima();
}
</script>
'''

if 'ROLETA PROFISSIONAL' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("ROLETA PRO OK")
else:
    print("Ja tem roleta pro")

p.write_text(t)
print("PRONTO - ROLETA GIRANDO!")
