import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

# Troca qualquer senha antiga pra 123456
t = t.replace('bruno123', '123456')
t = t.replace("'bruno123'", "'123456'")
t = t.replace('"bruno123"', '"123456"')

# Se nao achou nenhuma, mostra onde ta a senha
if '123456' in t:
    print("OK - senha trocada pra 123456!")
else:
    print("Nao achei bruno123, vou procurar...")
    for i, linha in enumerate(t.splitlines(), 1):
        if 'senha' in linha.lower() or 'adm' in linha.lower() and '==' in linha:
            print(i, linha[:120])

p.write_text(t)
