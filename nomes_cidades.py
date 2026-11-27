import pandas as pd

caminho_entrada = "dados_efetivo.xlsx"
caminho_saida = "contagem_por_cidade.xlsx"

df = pd.read_excel(caminho_entrada)

pd.set_option("display.max_rows", None)
resultado = df["CIDADES"].value_counts()

print(resultado)
resultado.to_excel(caminho_saida)
