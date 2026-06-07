import pandas as pd

df = pd.read_csv("cenario_concordancia_2_medicos.csv")

exames = df["patient_id"].drop_duplicates().sort_values()

print(f"Total de exames: {len(exames)}")

for exame in exames:
    print(exame)

exames.to_csv(
    "exames_com_concordancia_2_medicos.csv",
    index=False,
    header=["patient_id"]
)

print("\nArquivo salvo:")
print("exames_com_concordancia_2_medicos.csv")