import pandas as pd

dia = input("Digite o dia atual: ")
mesatual = input("Digite o mês atual : ")
contadeagua = float(input("Digite o valor da conta de água(+ esgoto): "))
contadeluz = float(input("Digite o valor da conta de luz: "))
aluguel = 850.0
condominio = 131.0
iptu = 42.0 


planilha = {

"Data de Registro": ["Dia" + "_" + dia + "_de_" + mesatual,None, None, None, None], #Coluna 1
"Serviço/Produto" : ["Aluguel","Condomínio", "Conta de Água", "Conta de Luz", "IPTU"], #Coluna 2
"Preço (R$)" : [aluguel, condominio, contadeagua, contadeluz, iptu], #Coluna 3
"Valor Enviado para o Carlos" : [None, None, None, None,round(aluguel+condominio+contadeagua+contadeluz+iptu-50.85, 2)] #Coluna 4

}

#Todas as colunas devem ter o mesmo número de elementos

df = pd.DataFrame(planilha)

soma = df["Preço (R$)"].sum()
total = soma - 50.85 #Divisão Internet
Total = round(total, 2)


print(" Enviar para o Carlos: R$", Total, ".")

nome_arquivo = "Financeiro_" + mesatual + "_2026.csv"

df.to_csv(nome_arquivo, index=False, sep=";", encoding="utf-8-sig")

print("Planejamento financeiro para 2026 salvo em '" + nome_arquivo + "'")




