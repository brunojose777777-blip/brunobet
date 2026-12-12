import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

bloco = '''
<div class="card"><h3>🎮 100 JOGOS - TODOS COM LÓGICA REAL</h3>
<input id="buscaJogo" placeholder="Buscar jogo... ex: dado, mines, roleta" oninput="filtrarJogos()" style="width:100%;padding:12px;border-radius:10px">
<p style="font-size:12px;color:#aaa">Saldo: <b id="saldo100">1000</b> BrunoCoin | Jogos: <b>100</b> | Win Rate: <b id="win100">0%</b></p>
<canvas id="graficoBanca" width="300" height="120" style="width:100%;background:#000;border-radius:12px"></canvas>
<div id="lista100" class="grid"></div>
</div>
<script>
let saldo100 = 1000; let totalJogadas=0; let totalWins=0; let historico=[1000];
let tipos = [
 {n:"Dado Par/Impar", odd:1.9, tipo:"dado"},
 {n:"Cara ou Coroa", odd:2.0, tipo:"moeda"},
 {n:"Mines 3x", odd:2.5, tipo:"mines"},
 {n:"Blackjack 21", odd:2.0, tipo:"bj"},
 {n:"Roleta 0-9", odd:9.0, tipo:"roleta"},
 {n:"Crash 2x", odd:2.0, tipo:"crash"},
 {n:"Slots Frutas", odd:3.0, tipo:"slots"},
 {n:"Par ou Impar Turbo", odd:1.9, tipo:"dado"},
 {n:"Dado Alto/Baixo", odd:1.9, tipo:"dado2"},
 {n:"Coin Flip Dourado", odd:2.0, tipo:"moeda"}
];
let lista=[];
for(let i=1;i<=100;i++){ let base=tipos[i%10]; lista.push({id:i, nome:base.n+" #"+i, odd:base.odd, tipo:base.tipo}); }
function desenharGrafico(){ let cv=document.getElementById("graficoBanca"); if(!cv) return; let cx=cv.getContext("2d"); cx.clearRect(0,0,300,120); cx.strokeStyle="#00ff88"; cx.lineWidth=2; cx.beginPath(); let max=Math.max(...historico,1000); let min=Math.min(...historico,1000); historico.forEach((v,idx)=>{ let x=idx/(historico.length-1||1)*300; let y=120-((v-min)/(max-min||1)*100+10); if(idx==0) cx.moveTo(x,y); else cx.lineTo(x,y); }); cx.stroke(); }
function render100(filtro=""){ let div=document.getElementById("lista100"); if(!div) return; div.innerHTML=""; lista.filter(j=>j.nome.toLowerCase().includes(filtro.toLowerCase())).forEach(j=>{ div.innerHTML+='<div class="card" style="padding:10px"><b>'+j.nome+'</b><br><small>Odd '+j.odd.toFixed(2)+'x | 100 BrunoCoin</small><br><button onclick="jogar100('+j.id+')">JOGAR</button><span id="res'+j.id+'"></span></div>'; }); }
function filtrarJogos(){ render100(document.getElementById("buscaJogo").value); }
function jogar100(id){ let j=lista.find(x=>x.id===id); let r=Math.random(); let ganhou=false; let detalhe="";
 if(j.tipo==="dado"){ let d=Math.floor(Math.random()*6)+1; ganhou=d%2===0; detalhe="Dado "+d; }
 else if(j.tipo==="moeda"){ let c=Math.random()<0.5?"Cara":"Coroa"; ganhou=c==="Cara"; detalhe=c; }
 else if(j.tipo==="mines"){ let b=Math.floor(Math.random()*3)+1; ganhou=b!==1; detalhe="Bomba em "+b; }
 else if(j.tipo==="bj"){ let s=Math.floor(Math.random()*11)+1+Math.floor(Math.random()*11)+1; ganhou=s>=18&&s<=21; detalhe="Soma "+s; }
 else if(j.tipo==="roleta"){ let s=Math.floor(Math.random()*10); ganhou=s===7; detalhe="Saiu "+s; }
 else if(j.tipo==="crash"){ let mult=(Math.random()*3+0.5).toFixed(2); ganhou=parseFloat(mult)>=2; detalhe="Crash "+mult+"x"; }
 else if(j.tipo==="slots"){ let s=["🍒","🍋","⭐"]; let a=s[Math.floor(Math.random()*3)]; let b=s[Math.floor(Math.random()*3)]; ganhou=a===b; detalhe=a+" "+b; }
 else if(j.tipo==="dado2"){ let d=Math.floor(Math.random()*6)+1; ganhou=d>=4; detalhe="Dado "+d; }
 else { ganhou=r<0.45; detalhe=ganhou?"WIN":"LOSS"; }
 totalJogadas++; if(ganhou) totalWins++;
 let lucro = ganhou ? Math.floor(100*(j.odd-1)) : -100;
 saldo100+=lucro; historico.push(saldo100);
 document.getElementById("saldo100").innerText=saldo100;
 document.getElementById("win100").innerText=Math.floor(totalWins/totalJogadas*100)+"%";
 document.getElementById("res"+id).innerText=" "+detalhe+" | "+(ganhou?"🟢 +"+lucro:"🔴 "+lucro);
 desenharGrafico();
}
render100(); desenharGrafico();
</script>
'''

if '100 JOGOS' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("100 jogos OK")
else:
    print("Ja tem 100 jogos")

p.write_text(t)
print("PRONTO - 100 jogos + grafico realista!")
