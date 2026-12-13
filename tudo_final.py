import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

bloco = '''
<div class="card"><h3>🔥 TUDO LIGADO - VIBRA + SOM + GRAFICO</h3>
<button onclick="toggleTudo()">🔊 SOM: LIGADO | 📳 VIBRA: LIGADA</button>
<canvas id="gFinal" width="300" height="100" style="width:100%;background:#000;border-radius:12px"></canvas>
<p><button onclick="jogarTudo()">🎮 JOGAR COM TUDO</button> <span id="resTudo">?</span></p>
<div id="confeteFinal" style="font-size:26px"></div>
<p style="font-size:11px;color:#aaa">Win = vibra 2x + som win + confete | Lose = vibra longa + som lose</p>
</div>
<script>
let tudoSom=true; let histFinal=[1000];
function toggleTudo(){ tudoSom=!tudoSom; alert(tudoSom?"TUDO LIGADO":"TUDO DESLIGADO"); }
function beepFinal(f,d,ty="sine"){ if(!tudoSom) return; try{ let c=new (window.AudioContext||window.webkitAudioContext)(); let o=c.createOscillator(); let g=c.createGain(); o.connect(g); g.connect(c.destination); o.frequency.value=f; o.type=ty; g.gain.value=0.2; o.start(); o.stop(c.currentTime+d);}catch(e){} }
function vibra(p){ if(!tudoSom) return; try{ if(navigator.vibrate) navigator.vibrate(p); }catch(e){} }
function jogarTudo(){
  let ganhou=Math.random()<0.5;
  let ultimo=histFinal[histFinal.length-1];
  histFinal.push(ultimo+(ganhou?100:-100)); if(histFinal.length>20) histFinal.shift();
  if(ganhou){ beepFinal(523,0.15); setTimeout(()=>beepFinal(659,0.15),150); setTimeout(()=>beepFinal(784,0.3),300); vibra([100,50,100]); document.getElementById("resTudo").innerText="🟢 WIN +100"; document.getElementById("confeteFinal").innerText="🎉🎊🥳🎉🎊"; }
  else { beepFinal(200,0.4,"sawtooth"); vibra([400]); document.getElementById("resTudo").innerText="🔴 LOSE -100"; document.getElementById("confeteFinal").innerText="💥😢"; }
  let cv=document.getElementById("gFinal"); let cx=cv.getContext("2d"); cx.clearRect(0,0,300,100);
  cx.strokeStyle="#00ff88"; cx.lineWidth=3; cx.beginPath();
  let max=Math.max(...histFinal); let min=Math.min(...histFinal);
  histFinal.forEach((v,i)=>{ let x=i/19*300; let y=100-((v-min)/(max-min||1)*80+10); if(i==0) cx.moveTo(x,y); else cx.lineTo(x,y); });
  cx.stroke(); cx.fillStyle="#fff"; cx.fillText("Banca: "+(ultimo+(ganhou?100:-100)),10,15);
}
</script>
'''

if 'TUDO LIGADO' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("TUDO OK")

p.write_text(t)
print("PRONTO - TUDO COLOCADO!")
