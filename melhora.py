import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

bloco = '''
<div class="card"><h3>🔥 CASSINO PRO - MELHORADO</h3>
<p>Saldo Pro: <b id="saldoPro">1000</b> | Multiplicador: <b id="multPro">1.00x</b></p>

<div style="background:#111;border-radius:12px;padding:12px;margin:8px 0">
<b>🚀 CRASH PRO</b><br>
<canvas id="crashPro" width="300" height="100" style="width:100%;background:#000;border-radius:10px"></canvas><br>
<span id="crashTxt">1.00x</span><br>
<input id="valorCrash" type="number" value="100">
<button onclick="iniciarCrash()" style="background:#00ff88">COMEÇAR</button>
<button onclick="retirarCrash()" style="background:#ffd700">💰 RETIRAR AGORA</button>
<p id="resCrash"></p>
</div>

<div style="background:#111;border-radius:12px;padding:12px;margin:8px 0">
<b>🎰 SLOTS PRO</b><br>
<div id="slotsPro" style="font-size:40px">🍒 🍒 🍒</div>
<button onclick="girarSlotsPro()">🎰 GIRAR SLOTS - 100</button>
<p id="resSlots"></p>
</div>

<div style="background:#111;border-radius:12px;padding:12px;margin:8px 0">
<b>💣 MINES PRO 5x5</b><br>
<div id="minesPro" style="display:grid;grid-template-columns:repeat(5,1fr);gap:5px"></div>
<p>Multiplicador: <b id="multMines">1.00x</b> | <button onclick="retirarMines()">💰 RETIRAR</button> <button onclick="novoMines()">NOVO JOGO</button></p>
<p id="resMines"></p>
</div>
</div>
<script>
let saldoPro=1000; let crashAtivo=false; let crashMult=1; let crashTimer=null; let crashValor=100; let crashCrashou=0;
let minesBombas=[]; let minesRevelados=0; let minesAtivo=false; let minesValor=100;
function atualizarSaldo(){ document.getElementById("saldoPro").innerText=saldoPro; document.getElementById("multPro").innerText=crashMult.toFixed(2)+"x"; }
function iniciarCrash(){
  if(crashAtivo) return; crashValor=parseInt(document.getElementById("valorCrash").value)||100;
  if(crashValor>saldoPro){ alert("Sem saldo!"); return; }
  saldoPro-=crashValor; crashAtivo=true; crashMult=1; crashCrashou=(Math.random()*4+1.2);
  let cv=document.getElementById("crashPro"); let cx=cv.getContext("2d"); cx.clearRect(0,0,300,100);
  document.getElementById("resCrash").innerText="Subindo... clica RETIRAR!";
  crashTimer=setInterval(()=>{
    crashMult+=0.05;
    cx.clearRect(0,0,300,100); cx.strokeStyle="#00ff88"; cx.lineWidth=3; cx.beginPath(); cx.moveTo(0,100);
    for(let x=0;x<300;x+=10){ let y=100-(x/300*crashMult*30); cx.lineTo(x,y); } cx.stroke();
    document.getElementById("crashTxt").innerText=crashMult.toFixed(2)+"x";
    if(crashMult>=crashCrashou){ clearInterval(crashTimer); crashAtivo=false; document.getElementById("resCrash").innerText="💥 CRASHOU em "+crashMult.toFixed(2)+"x - Perdeu "+crashValor; atualizarSaldo(); try{ if(navigator.vibrate) navigator.vibrate(400); }catch(e){} }
  },100);
}
function retirarCrash(){
  if(!crashAtivo) return; clearInterval(crashTimer); crashAtivo=false;
  let ganho=Math.floor(crashValor*crashMult); saldoPro+=ganho;
  document.getElementById("resCrash").innerText="🟢 RETIROU em "+crashMult.toFixed(2)+"x - Ganhou "+(ganho-crashValor);
  atualizarSaldo(); try{ if(navigator.vibrate) navigator.vibrate([100,50,100]); }catch(e){}
}
function girarSlotsPro(){
  if(saldoPro<100){ alert("Sem saldo!"); return; } saldoPro-=100;
  let simbolos=["🍒","🍋","⭐","💎","🍀","🔔"];
  let i=0; let timer=setInterval(()=>{
    let a=simbolos[Math.floor(Math.random()*6)]; let b=simbolos[Math.floor(Math.random()*6)]; let c=simbolos[Math.floor(Math.random()*6)];
    document.getElementById("slotsPro").innerText=a+" "+b+" "+c;
    i++;
    if(i>12){ clearInterval(timer);
      let txt=document.getElementById("slotsPro").innerText.split(" ");
      if(txt[0]===txt[1] && txt[1]===txt[2]){ saldoPro+=500; document.getElementById("resSlots").innerText="🟢 JACKPOT +400!"; }
      else if(txt[0]===txt[1] || txt[1]===txt[2]){ saldoPro+=200; document.getElementById("resSlots").innerText="🟢 DOIS IGUAIS +100!"; }
      else { document.getElementById("resSlots").innerText="🔴 Perdeu 100"; }
      atualizarSaldo();
    }
  },100);
}
function novoMines(){
  minesBombas=[]; while(minesBombas.length<5){ let n=Math.floor(Math.random()*25); if(!minesBombas.includes(n)) minesBombas.push(n); }
  minesRevelados=0; minesAtivo=true; minesValor=100; saldoPro-=100;
  document.getElementById("multMines").innerText="1.00x"; document.getElementById("resMines").innerText="Clique nos quadrados!";
  let div=document.getElementById("minesPro"); div.innerHTML="";
  for(let i=0;i<25;i++){ let b=document.createElement("button"); b.innerText="❓"; b.style.background="#222"; b.onclick=()=>{ if(!minesAtivo) return; if(minesBombas.includes(i)){ b.innerText="💣"; b.style.background="#ff4444"; minesAtivo=false; document.getElementById("resMines").innerText="💥 BOMBA! Perdeu 100"; } else { b.innerText="💎"; b.style.background="#00ff88"; minesRevelados++; let mult=1+minesRevelados*0.3; document.getElementById("multMines").innerText=mult.toFixed(2)+"x"; document.getElementById("resMines").innerText="SAFE! Pode retirar!"; } atualizarSaldo(); }; div.appendChild(b); }
  atualizarSaldo();
}
function retirarMines(){
  if(!minesAtivo || minesRevelados===0) return; minesAtivo=false;
  let mult=1+minesRevelados*0.3; let ganho=Math.floor(100*mult); saldoPro+=ganho;
  document.getElementById("resMines").innerText="🟢 RETIROU "+mult.toFixed(2)+"x - Ganhou "+(ganho-100);
  atualizarSaldo();
}
novoMines();
</script>
'''

if 'CASSINO PRO' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("MELHORADO OK")
else:
    print("Ja melhorado")

p.write_text(t)
print("PRONTO - MELHORADO!")
