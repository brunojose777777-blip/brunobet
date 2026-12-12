import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

# 1 - Adiciona feed de apostas ao vivo no inicio
feed = '<div class="card"><h3>🔴 AO VIVO - APOSTAS AGORA</h3><div id="aoVivo" style="text-align:left;font-size:13px">🟢 Maria ganhou 500 no Slots<br>🟢 João ganhou 1200 no Crash<br>🟢 Pedro ganhou 300 na Roleta</div></div>'
if 'AO VIVO' not in t:
    t = t.replace('<div class="grid">', feed + '<div class="grid">')
    print("Feed OK")

# 2 - Adiciona grafico de saldo
graf = '<div class="card"><h3>📈 SEU SALDO - GRÁFICO</h3><canvas id="chartSaldo" width="300" height="80" style="width:100%;background:#000;border-radius:12px"></canvas><p style="font-size:12px;color:#aaa">Verde = subindo | Vermelho = descendo</p></div>'
if 'chartSaldo' not in t:
    t = t.replace('<div class="card"><h3>📊 SEU PAINEL', graf + '<div class="card"><h3>📊 SEU PAINEL')
    print("Grafico saldo OK")

# 3 - Adiciona barra de jackpot
jack = '<div style="margin:14px;background:linear-gradient(90deg,#ffd700,#ff8800);color:#000;padding:14px;border-radius:14px;text-align:center;font-weight:900">🏆 JACKPOT ACUMULADO: <span id="jackpot">999.999</span> BrunoCoin<br><small>Alguém pode ganhar a qualquer momento!</small></div>'
if 'JACKPOT ACUMULADO' not in t:
    t = t.replace('<div class="banner">', jack + '<div class="banner">')
    print("Jackpot OK")

p.write_text(t)
print("PRONTO - 3 graficos novos!")
