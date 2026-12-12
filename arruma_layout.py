import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

# 1. Garante que tem o CSS base no head
css = """
<style>
*{box-sizing:border-box}
body{margin:0;background:#0a0a0a;color:#fff;font-family:Arial,sans-serif}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;padding:12px}
.card{background:#1a1a1a;border-radius:16px;padding:14px;text-align:center;border:1px solid #333}
button{padding:12px 16px;border-radius:10px;border:none;background:#00ff88;color:#000;font-weight:900;cursor:pointer;width:100%;margin:4px 0}
input{padding:12px;border-radius:10px;border:1px solid #333;background:#111;color:#fff;width:100%}
.banner{background:linear-gradient(90deg,#00ff88,#00ccff);color:#000;padding:14px;border-radius:14px;margin:12px;text-align:center;font-weight:900}
</style>
"""
if '<style>' not in t:
    t = t.replace('</head>', css + '</head>')
    print("CSS criado")
else:
    # Se ja tem style mas ta quebrado, adiciona o nosso no final do head
    t = t.replace('</head>', css + '</head>')
    print("CSS reforçado")

# 2. Arruma o saldo no topo
t = t.replace('SALDO: 1000', 'SALDO: 1000')

p.write_text(t)
print("PRONTO - layout arrumado!")
