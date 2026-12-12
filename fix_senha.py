import pathlib
p = pathlib.Path("index.html")
t = p.read_text()
t = t.replace('placeholder="Senha: bruno123"', 'placeholder="Senha do ADM"')
t = t.replace('Senha: bruno123', 'Senha do ADM')
p.write_text(t)
print("OK - senha escondida!")
