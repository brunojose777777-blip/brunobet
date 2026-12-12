import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

bloco = '''
<div class="card"><h3>📊 GRÁFICOS DENTRO DO JOGO</h3>
<p style="font-size:12px;color:#aaa">Cada jogo com seu gráfico ao vivo</p>

<div style="background:#111;border-radius:12px;padding:10px;margin:8px 0">
<b>🚀 CRASH - Curva ao vivo</b><br>
<canvas id="gCrash" width="300" height="100" style="width:100%;background:#000;border-radius:10px"></canvas><br>
<button onclick="jogarCrashGraf()">INICIAR CRASH</button> <span id="crashVal">1.00x</span>
</div>

<div style="background:#111;border-radius:12px;padding:10px;margin:8px 0">
<b>🎲 DADO - Últimos 10 resultados</b><br>
<canvas id="gDado" width="300" height="80" style="width:100%;background:#000;border-radius:10px"></canvas><br>
<button onclick="jogarDadoGraf()">ROLAR DADO</button> <span id="dadoVal">?</span>
</div>

<div style="background:#111;border-radius:12px;padding:10px;margin:8px 0">
<b>💣 MINES - Grade 3x3</b><br>
<div id="minesGrid" style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px"></div>
<button onclick="resetMinesGraf()">NOVO MINES</button> <span id="minesVal">Escolha um quadrado</span>
</div>

<div style="background:#111;border-radius:12px;padding:10px;margin:8px 0">
<b>🪙 CARA OU COROA - Histórico</b><br>
<div id="moedaHist" style="font-size:20px">🪙 - - - - -</div>
<button onclick="jogarMoedaGraf()">JOGAR MOEDA</button>
</div>
</div>
<script>
let histDado=[];
function jogarCrashGraf(){
  let cv=document.getElementById("gCrash"); let cx=cv.getContext("2d");
  cx.clearRect(0,0,300,100); cx.strokeStyle="#00ff88"; cx.lineWidth=3; cx.beginPath(); cx.moveTo(0,100);
  let x=0; let mult=1.0; let stop=Math.random()*150+50;
  let timer=setInterval(()=>{
    x+=5; mult+=0.15;
    let y=100-(mult*20);
    cx.lineTo(x,y); cx.stroke();
    document.getElementById("crashVal").innerText=mult.toFixed(2)+"x";
    if(x>=stop){ clearInterval(timer); cx.fillStyle="#ff4444"; cx.fillText("CRASHOU em "+mult.toFixed(2)+"x", 80, 50); }
  },50);
}
function jogarDadoGraf(){
  let d=Math.floor(Math.random()*6)+1; histDado.push(d); if(histDado.length>10) histDado.shift();
  document.getElementById("dadoVal").innerText="Saiu "+d;
  let cv=document.getElementById("gDado"); let cx=cv.getContext("2d"); cx.clearRect(0,0,300,80);
  histDado.forEach((v,i)=>{
    cx.fillStyle = v%2==0 ? "#00ff88" : "#ff4444";
    cx.fillRect(i*30+5, 80-v*10, 20, v*10);
    cx.fillStyle="#fff"; cx.fillText(v, i*30+12, 75);
  });
}
function resetMinesGraf(){
  let grid=document.getElementById("minesGrid"); grid.innerHTML="";
  let bomba=Math.floor(Math.random()*9);
  for(let i=0;i<9;i++){
    let b=document.createElement("button"); b.innerText="💎"; b.style.background="#222"; b.style.color="#fff";
    b.onclick=()=>{
      if(i===bomba){ b.innerText="💣"; b.style.background="#ff4444"; document.getElementById("minesVal").innerText="BOOM! Era aqui!"; }
      else { b.innerText="✅"; b.style.background="#00ff88"; document.getElementById("minesVal").innerText="SAFE! Continua!"; }
    };
    grid.appendChild(b);
  }
  document.getElementById("minesVal").innerText="Escolha um quadrado";
}
resetMinesGraf();
let histMoeda=[];
function jogarMoedaGraf(){
  let r=Math.random()<0.5?"🟡 Cara":"⚪ Coroa"; histMoeda.push(r.includes("Cara")?"🟡":"⚪"); if(histMoeda.length>10) histMoeda.shift();
  document.getElementById("moedaHist").innerText=histMoeda.join(" ");
}
</script>
'''

if 'GRÁFICOS DENTRO DO JOGO' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("Graficos dentro OK")
else:
    print("Ja tem")

p.write_text(t)
print("PRONTO - graficos dentro dos jogos!")
