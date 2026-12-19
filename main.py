import pandas as pd

info_gen = pd.read_csv("Notas periodos anteriores.csv")
creditos_totales = 151
aprovados = info_gen["Créditos"].loc[info_gen["Notas"] >= 3.0].sum()+6

ponderados = (info_gen["Notas"]*info_gen["Créditos"]).sum()
papa = ponderados / info_gen["Créditos"].sum()
print(f"papa: {papa:.1f}")

print(f"Avance: {aprovados/creditos_totales*100:.1f}%")
print("Creditos cursados:", aprovados)
print("Creditos faltantes:", creditos_totales - aprovados)
