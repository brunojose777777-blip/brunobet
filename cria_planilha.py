import csv
# Cria a planilha pronta com todos os 8 jogos
with open('planilha_banca.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter=';')
    w.writerow(['Data','Jogo','Mercado','Odd','Valor','Resultado','Lucro','Saldo Acumulado'])
    w.writerow(['12/12/2026','BrunoBet - Crash','Crash','1,90','100','green','90','1090'])
    w.writerow(['12/12/2026','BrunoBet - Roleta','Vermelho','2,00','50','red','-50','1040'])
    w.writerow(['12/12/2026','BrunoBet - Dado','Par','1,90','100','green','90','1130'])
    w.writerow(['12/12/2026','BrunoBet - Mines','Mines','2,50','100','red','-100','1030'])
    w.writerow(['12/12/2026','BrunoBet - Blackjack','21','2,00','100','green','100','1130'])
    w.writerow(['12/12/2026','BrunoBet - Moeda','Cara','2,00','50','red','-50','1080'])
    w.writerow(['12/12/2026','BrunoBet - Slots','Slots','3,00','50','green','100','1180'])
    w.writerow(['12/12/2026','BrunoBet - Roleta Numero','Numero 7','9,00','20','red','-20','1160'])
print("Planilha criada! Arquivo: planilha_banca.csv")
