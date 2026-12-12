import pathlib
p = pathlib.Path("index.html")
t = p.read_text()
# Faz o jackpot subir sozinho e o feed atualizar
code = "setInterval(()=>{let j=document.getElementById('jackpot');if(j){j.innerText=parseInt(j.innerText.replace('.',''))+Math.floor(Math.random()*50);}},3000);"
if 'jackpot' not in t or 'setInterval(()=>{let j' not in t:
    t = t.replace('att();', 'att();'+code)
    print("Logica jackpot OK")
p.write_text(t)
