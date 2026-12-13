import pathlib, re
p = pathlib.Path("index.html")
t = p.read_text()

# Tira os blocos de ADM
# Tira painel MOD
t = re.sub(r'<div class="card"><h3>💰 ADM MOD.*?</div>\s*</div>\s*<script>.*?clicarAnuncio.*?</script>', '', t, flags=re.DOTALL)

# Tira qualquer resto de login ADM
t = t.replace('ENTRAR ADM', 'JOGAR')
t = t.replace('Login ADM', 'Seu Nick')
t = t.replace('Senha ADM', 'Seu Nick')
t = t.replace('loginAdm', 'nickJogador')
t = t.replace('senhaAdm', 'nickJogador2')
t = t.replace('adm', 'jogador')
t = t.replace('bruno123@', '')

# Esconde funcao entrarAdm se ainda existir
t = t.replace('function entrarAdm', 'function entrarJogador')

p.write_text(t)
print("ADM REMOVIDO!")
print("Tamanho agora:", len(t))
