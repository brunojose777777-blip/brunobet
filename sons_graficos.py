import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

bloco = '''
<div class="card"><h3>🔊 SONS + GRÁFICOS ANIMADOS</h3>
<p style="font-size:12px;color:#aaa">Liga o som do celular! 🔊</p>
<button onclick="toggleSom()">🔊 LIGAR / DESLIGAR SOM</button>
<p><button onclick="testarSomWin()">🎉 TESTAR SOM WIN</button> <button onclick="testarSomLose()">💥 TESTAR SOM LOSE</button> <button onclick="testarSomClick()">👆 TESTAR CLICK</button></p>
<canvas id="graficoAnimado" width="300" height="100" style="width:100%;background:#000;border-radius:12px"></canvas>
<p><button onclick="jogarComSom()">🎮 JOGAR COM SOM + GRÁFICO</button> <span id="resSom">?</span></p>
<div id="confete" style="font-size:24px;height:30px"></div>
</div>
<script>
let somLigado=true;
function toggleSom(){ somLigado=!somLigado; alert(somLigado?"Som LIGADO 🔊":"Som DESLIGADO 🔇"); }
function beep(freq, dur, tipo="sine"){
  if(!somLigado) return;
  try{
    let ctx=new (window.AudioContext||window.webkitAudioContext)();
    let o=ctx.createOscillator(); let g=ctx.createGain();
    o.connect(g); g.connect(ctx.destination);
    o.frequency.value=freq; o.type=tipo; g.gain.value=0.2;
    o.start(); o.stop(ctx.currentTime+dur);
  }catch(e){}
}
function somWin(){ beep(523,0.15); setTimeout(()=>beep(659,0.15),150); setTimeout(()=>beep(784,0.3),300); }
function somLose(){ beep(200,0.3,"sawtooth"); }
function somClick(){ beep(800,0.05); }
function testarSomWin(){ somWin(); document.getElementById("resSom").innerText="🎉 WIN!"; document.getElementById("confete").innerText="🎉🎊🥳🎉🎊"; }
function testarSomLose(){ somLose(); document.getElementById("resSom").innerText="💥 LOSE!"; document.getElementById("confete").innerText="💥😢"; }
function testarSomClick(){ somClick(); document.getElementById("resSom").innerText="👆 CLICK!"; }
let histAnim=[1000];
function jogarComSom(){
  somClick();
  let ganhou=Math.random()<0.5;
  let lucro=ganhou?100:-100;
  let ultimo=histAnim[histAnim.length-1];
  histAnim.push(ultimo+lucro); if(histAnim.length>20) histAnim.shift();
  if(ganhou){ somWin(); document.getElementById("resSom").innerText="🟢 WIN +100"; document.getElementById("confete").innerText="🎉🎉🎉"; }
  else { somLose(); document.getElementById("resSom").innerText="🔴 LOSE -100"; document.getElementById("confete").innerText="💥"; }
  let cv=document.getElementById("graficoAnimado"); let cx=cv.getContext("2d"); cx.clearRect(0,0,300,100);
  cx.strokeStyle="#00ff88"; cx.lineWidth=3; cx.beginPath();
  let max=Math.max(...histAnim); let min=Math.min(...histAnim);
  histAnim.forEach((v,i)=>{ let x=i/19*300; let y=100-((v-min)/(max-min||1)*80+10); if(i==0) cx.moveTo(x,y); else cx.lineTo(x,y); });
  cx.stroke();
  cx.fillStyle="#fff"; cx.fillText("Banca: "+(ultimo+lucro), 10, 15);
}
</script>
'''

if 'SONS + GRÁFICOS' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("Sons OK")
else:
    print("Ja tem sons")

p.write_text(t)
print("PRONTO - sons + graficos animados!")
