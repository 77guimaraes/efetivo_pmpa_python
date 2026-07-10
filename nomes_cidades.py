import pandas as pd

df = pd.read_excel("C:\\Users\\acspr\\PycharmProjects\\PythonExercicios\\ame_pa\\quantidade_pm_rr_max.xlsx")

#print(df.columns)

pd.set_option('display.max_rows', None)
#print(df["LOCALIDADE"].value_counts())

resultado = df["CIDADES"].value_counts()
print(resultado)
resultado.to_excel("Associados_Que_Saíram_2025-2026.xlsx")