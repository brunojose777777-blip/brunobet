import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

# Banner profissional no topo
banner = '<div style="background:#0a0a0a;padding:12px;text-align:center;border-bottom:2px solid #00ff88">🛡️ JOGO FICTÍCIO - MOEDA VIRTUAL BRUNOCOIN - SEM DINHEIRO REAL - +18 | Jogue com responsabilidade</div>'
if 'JOGO FICTÍCIO' not in t:
    t = t.replace('<body>', '<body>' + banner)
    print("Banner OK")

# Aviso de responsabilidade no final
rodape = '<div style="text-align:center;padding:20px;color:#888;font-size:12px">BrunoBet é um jogo de demonstração com moedas fictícias.<br>Nenhum prêmio em dinheiro real. Proibido para menores de 18 anos.<br><a href="#" style="color:#00ff88">Termos de Uso</a> | <a href="#" style="color:#00ff88">Jogo Responsável</a></div>'
if 'Jogo Responsável' not in t:
    t = t.replace('</body>', rodape + '</body>')
    print("Rodape OK")

p.write_text(t)
print("PRONTO - cara de profissional!")
