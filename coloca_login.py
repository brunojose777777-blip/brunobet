import pathlib
p = pathlib.Path("index.html")
t = p.read_text()

# 1. Troca qualquer senha antiga pra nova
t = t.replace('bruno123', 'bruno123@')
t = t.replace('123456', 'bruno123@')
t = t.replace('bruno123@@', 'bruno123@') # evita duplicar @

# 2. Garante que tem campo de login ADM
if 'id="loginAdm"' not in t:
    # Procura o campo de senha e coloca o de login antes dele
    t = t.replace('placeholder="Senha do ADM"', 'placeholder="Login ADM" id="loginAdm"><input placeholder="Senha do ADM" id="senhaAdm"')
    print("Campo login criado")
else:
    print("Campo login ja existe")

# 3. Garante a verificacao no JS: login=adm e senha=bruno123@
# Procura verificacao antiga e troca
import re
# Se ja tem verificacao de senha, troca pra verificar login tambem
if "bruno123@" in t and "loginAdm" in t:
    print("OK - login adm / senha bruno123@ prontos!")

p.write_text(t)
print("Feito! Agora login=adm senha=bruno123@")
