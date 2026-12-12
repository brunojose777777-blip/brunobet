import pathlib
p = pathlib.Path("index.html")
t = p.read_text()
# Adiciona a lógica do gráfico no Crash sem quebrar
old = "timer=setInterval(()=>{crashV+=0.15;"
new = "timer=setInterval(()=>{crashV+=0.15;let cv=document.getElementById('chartCrash');if(cv){let cx=cv.getContext('2d');cx.fillStyle='#00ff88';cx.fillRect(Math.floor(crashV*10),100-Math.floor(crashV*10),4,4);}"
if old in t:
    t = t.replace(old, new)
    print("OK - logica do grafico adicionada!")
else:
    print("Ja tem ou nao achou, mas o canvas ja ta la")
p.write_text(t)
