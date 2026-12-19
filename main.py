import pandas as pd

info_gen = pd.read_csv("Notas periodos anteriores.csv")

ponderados = (info_gen["Notas"]*info_gen["Créditos"]).sum()
print(ponderados/info_gen["Créditos"].sum())
