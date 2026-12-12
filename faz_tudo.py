import pathlib, re
p = pathlib.Path("index.html")
t = p.read_text()
print("Começando...")

# 1. CSS - Layout arrumado
css = "<style>*{box-sizing:border-box}body{margin:0;background:#0a0a0a;color:#fff;font-family:Arial} .grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;padding:12px} .card{background:#1a1a1a;border-radius:16px;padding:14px;text-align:center;border:1px solid #333} button{padding:12px;border-radius:10px;border:none;background:#00ff88;color:#000;font-weight:900;width:100%;margin:4px 0} input{padding:12px;border-radius:10px;border:1px solid #333;background:#111;color:#fff;width:100%} .banner{background:linear-gradient(90deg,#00ff88,#00ccff);color:#000;padding:14px;border-radius:14px;margin:12px;text-align:center;font-weight:900} .nav{display:flex;gap:8px;overflow-x:auto;padding:10px} .nav button{min-width:90px;white-space:nowrap}</style>"
if 'box-sizing' not in t:
    t = t.replace('</head>', css + '</head>')
    print("1. Layout OK")

# 2. Banner ficticio + rodape
if 'JOGO FICTÍCIO' not in t:
    t = t.replace('<body>', '<body><div style="background:#0a0a0a;padding:12px;text-align:center;border-bottom:2px solid #00ff88">🛡️ JOGO FICTÍCIO - BRUNOCOIN - SEM DINHEIRO REAL - +18</div>')
    print("2. Banner OK")
if 'Jogo Responsável' not in t:
    t = t.replace('</body>', '<div style="text-align:center;padding:20px;color:#888;font-size:12px">BrunoBet - Jogo demonstração com moedas fictícias - Sem dinheiro real - +18<br>Termos | Jogo Responsável</div></body>')
    print("3. Rodapé OK")

# 3. ADM - login adm / senha bruno123@
t = t.replace('value="bruno123@"', '')
t = t.replace("value='bruno123@'", '')
if 'id="loginAdm"' not in t:
    t = t.replace('ENTRAR ADM', '<input id="loginAdm" placeholder="Login ADM - ex: adm" type="text"><input id="senhaAdm" placeholder="Senha ADM" type="password"><button onclick="entrarAdm()">ENTRAR ADM')
    print("4. ADM campos OK")
if 'function entrarAdm' not in t:
    t = t.replace('</body>', '<script>function entrarAdm(){let l=document.getElementById("loginAdm").value.trim();let s=document.getElementById("senhaAdm").value.trim();if(l==="adm" && s==="bruno123@"){alert("Bem vindo ADM!")}else{alert("Errado! Login: adm / Senha: bruno123@");}}</script></body>')
    print("5. ADM funcao OK")

# 4. Carteirinha
if 'CARTEIRINHA' not in t:
    card = '<div class="card"><h3>🪪 CARTEIRINHA BRUNOBET</h3><input id="nickJogador" placeholder="Digite seu nick"><button onclick="gerarCarteirinha()">GERAR MINHA CARTEIRINHA</button><div id="carteirinha" style="display:none;margin-top:10px;background:#111;border:2px solid #00ff88;border-radius:16px;padding:14px;text-align:left"><div style="color:#00ff88;font-size:11px">BRUNOBET • JOGO FICTÍCIO</div><div id="cardNick" style="font-size:20px;font-weight:900">SEU NICK</div><div>ID: <b id="cardId">BRUNO-0000</b></div><div>TIPO: BRUNOCOIN - SALDO DO JOGO</div><div>ENTROU EM: <b id="cardData">--/--/----</b></div></div></div><script>function gerarCarteirinha(){let n=document.getElementById("nickJogador").value.trim();if(!n){alert("Digite seu nick!");return;}document.getElementById("cardNick").innerText=n.toUpperCase();document.getElementById("cardId").innerText="BRUNO-"+Math.floor(1000+Math.random()*9000);document.getElementById("cardData").innerText=new Date().toLocaleDateString("pt-BR");document.getElementById("carteirinha").style.display="block";}</script>'
    t = t.replace('<div class="grid">', '<div class="grid">' + card)
    print("6. Carteirinha OK")

# 5. 5 Jogos novos
if 'jogarDado' not in t:
    jogos = '<div class="card"><h3>🎲 DADO</h3><p id="dadoRes">🎲 ?</p><button onclick="jogarDado(\'par\')">PAR - 1.90x</button><button onclick="jogarDado(\'impar\')">IMPAR - 1.90x</button></div><div class="card"><h3>🪙 CARA OU COROA</h3><p id="moedaRes">🪙 ?</p><button onclick="jogarMoeda()">JOGAR - 2.00x</button></div><div class="card"><h3>💣 MINES</h3><p id="minesRes">💣 Escolha 1-3</p><button onclick="jogarMines(1)">1</button><button onclick="jogarMines(2)">2</button><button onclick="jogarMines(3)">3</button></div><div class="card"><h3>🃏 BLACKJACK</h3><p id="bjRes">🃏 ?</p><button onclick="jogarBJ()">COMPRAR - 2.00x</button></div><script>function addSaldo(v){let s=document.getElementById("saldo");if(s){let a=parseFloat(s.innerText.replace(/[^0-9.-]/g,""))||1000;s.innerText="Saldo: "+(a+v);}} function jogarDado(e){let d=Math.floor(Math.random()*6)+1;let r=d%2==0?"par":"impar";let g=r==e;document.getElementById("dadoRes").innerText="🎲 "+d+" - "+(g?"GREEN +90":"RED -100");addSaldo(g?90:-100);} function jogarMoeda(){let g=Math.random()<0.5;document.getElementById("moedaRes").innerText="🪙 "+(g?"Cara GREEN +100":"Coroa RED -100");addSaldo(g?100:-100);} function jogarMines(n){let b=Math.floor(Math.random()*3)+1;let g=n!==b;document.getElementById("minesRes").innerText="💣 Bomba "+b+" - "+(g?"GREEN +150":"RED -100");addSaldo(g?150:-100);} function jogarBJ(){let s=Math.floor(Math.random()*11)+1+Math.floor(Math.random()*11)+1;let g=s>=18&&s<=21;document.getElementById("bjRes").innerText="🃏 Soma "+s+" - "+(g?"GREEN +100":"RED -100");addSaldo(g?100:-100);}</script>'
    t = t.replace('<div class="grid">', '<div class="grid">' + jogos)
    print("7. Jogos novos OK")

# 6. Jackpot + Ao Vivo
if 'JACKPOT' not in t:
    t = t.replace('<div class="banner">', '<div style="margin:12px;background:linear-gradient(90deg,#ffd700,#ff8800);color:#000;padding:14px;border-radius:14px;text-align:center;font-weight:900">🏆 JACKPOT: <span id="jackpot">999999</span> BrunoCoin</div><div class="banner">')
    print("8. Jackpot OK")

p.write_text(t)
print("PRONTO - TUDO FEITO!")

# 7. Planilha
import csv
with open('planilha_banca.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,delimiter=';')
    w.writerow(['Data','Jogo','Mercado','Odd','Valor','Resultado','Lucro','Saldo'])
    w.writerow(['12/12/2026','Crash','Crash','1,90','100','green','90','1090'])
    w.writerow(['12/12/2026','Dado','Par','1,90','100','green','90','1180'])
    w.writerow(['12/12/2026','Mines','Mines','2,50','100','red','-100','1080'])
print("Planilha OK!")
