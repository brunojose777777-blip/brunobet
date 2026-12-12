import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

card = '''
<div class="card"><h3>🪪 SUA CARTEIRINHA BRUNOBET</h3>
<input id="nickJogador" placeholder="Digite seu nick" style="width:100%;padding:10px;border-radius:10px;border:1px solid #333;background:#111;color:#fff;margin-bottom:10px">
<button onclick="gerarCarteirinha()" style="width:100%;padding:12px;background:#00ff88;border:none;border-radius:10px;font-weight:900">GERAR MINHA CARTEIRINHA</button>
<div id="carteirinha" style="display:none;margin-top:14px;background:linear-gradient(135deg,#111,#1a3a2a);border:2px solid #00ff88;border-radius:16px;padding:16px;text-align:left">
<div style="font-size:11px;color:#00ff88;font-weight:900">BRUNOBET • CARTEIRA DO JOGADOR • JOGO FICTÍCIO</div>
<div id="cardNick" style="font-size:22px;font-weight:900;margin-top:8px">SEU NICK</div>
<div style="font-size:12px;color:#aaa;margin-top:6px">ID DO JOGADOR: <b id="cardId" style="color:#fff">BRUNO-0000</b></div>
<div style="font-size:12px;color:#aaa">TIPO: <b style="color:#fff">BRUNOCOIN - SALDO DO JOGO</b></div>
<div style="font-size:12px;color:#aaa">ENTROU EM: <b id="cardData" style="color:#fff">--/--/----</b></div>
<div style="font-size:11px;color:#00ff88;margin-top:10px">Cartão virtual do jogo - sem valor real - sem CPF - sem dados bancários</div>
</div></div>
<script>
function gerarCarteirinha(){
  let nick = document.getElementById('nickJogador').value.trim();
  if(!nick){ alert('Digite seu nick primeiro!'); return; }
  let id = 'BRUNO-' + Math.floor(1000 + Math.random()*9000);
  let hoje = new Date().toLocaleDateString('pt-BR');
  document.getElementById('cardNick').innerText = nick.toUpperCase();
  document.getElementById('cardId').innerText = id;
  document.getElementById('cardData').innerText = hoje;
  document.getElementById('carteirinha').style.display = 'block';
}
</script>
'''

if 'CARTEIRINHA BRUNOBET' not in t:
    t = t.replace('<div class="grid">', card + '<div class="grid">')
    print("Carteirinha OK")
else:
    print("Ja tem carteirinha")

p.write_text(t)
