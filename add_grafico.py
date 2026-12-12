import pathlib
p = pathlib.Path("index.html")
t = p.read_text()
# Adiciona canvas do gráfico no Crash
t = t.replace('<div class="slot" id="cbox">1.00x</div>', '<div class="slot" id="cbox">1.00x</div><canvas id="chartCrash" width="300" height="100" style="width:100%;background:#000;border-radius:12px"></canvas>')
# Adiciona painel de lógica no inicio
t = t.replace('<div class="card"><h3>🏆 Ranking Global</h3>', '<div class="card"><h3>📊 SEU PAINEL</h3><p>Jogadas: <b id="sJogadas">0</b> | Vitórias: <b id="sVitorias">0</b> | Win: <b id="sWin">0%</b></p></div><div class="card"><h3>🏆 Ranking Global</h3>')
p.write_text(t)
print("OK - grafico adicionado!")
