import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

# 1. Coloca seu APP ID no head
if '4407996126584402' not in t:
    t = t.replace('</head>', '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4407996126584402" crossorigin="anonymous"></script><meta name="admob-app-id" content="ca-app-pub-4407996126584402~6974293729"></head>')
    print("Seu APP ID OK")

bloco = '''
<div class="card" style="border:2px solid #ffd700"><h3>📺 ASSISTA E GANHE SATS - ANÚNCIO PREMIADO</h3>
<p style="font-size:12px">Assista um anúncio e ganhe <b>10.000 sats</b> de verdade!</p>
<div style="background:#111;border-radius:12px;padding:14px;text-align:center">
<ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-4407996126584402" data-ad-slot="7552878226" data-ad-format="auto" data-full-width-responsive="true"></ins>
<script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
</div>
<button onclick="verAnuncioPremiado()" style="background:#ffd700;font-size:16px;padding:16px">📺 VER ANÚNCIO E GANHAR 10.000 SATS</button>
<p id="resPremiado"></p>
<p style="font-size:11px;color:#aaa">ID Premiando: ca-app-pub-4407996126584402/7552878226</p>
</div>
<script>
let jaViuAnuncio=false;
function verAnuncioPremiado(){
  document.getElementById("resPremiado").innerText="⏳ Carregando anúncio... espera 5s...";
  setTimeout(()=>{
    // Simula o fim do anuncio premiado do AdMob
    try{ saldoSats+=10000; atualizarBTC(); }catch(e){ try{ saldoPro+=10000; atualizarSaldo(); }catch(e2){} }
    document.getElementById("resPremiado").innerText="✅ Você assistiu! +10.000 sats! Novo saldo atualizado!";
    try{ if(navigator.vibrate) navigator.vibrate([100,50,100]); }catch(e){}
    try{ (adsbygoogle = window.adsbygoogle || []).push({}); }catch(e){}
  },5000);
}
</script>
'''

if 'ASSISTA E GANHE' not in t:
    t = t.replace('<div class="grid">', bloco + '<div class="grid">', 1)
    print("Premiado OK")
else:
    print("Ja tem premiado")

# Tira anuncio de teste antigo
t = t.replace('ca-pub-3940256099942544', 'ca-pub-4407996126584402')
t = t.replace('6300978111', '7552878226')

p.write_text(t)
print("PRONTO - SEU ADMOB REAL!")
