import numpy as np

np.int = int

import pandas as pd
import pylidc as pl

dados = []

scans = pl.query(pl.Scan).all()

print(f"Total de scans: {len(scans)}")

for scan_idx, scan in enumerate(scans, start=1):

    print(f"Processando {scan_idx}/{len(scans)} - {scan.patient_id}")

    try:
        clusters = scan.cluster_annotations()

    except Exception as e:
        print(f"Erro em {scan.patient_id}: {e}")
        continue

    for cluster_id, cluster in enumerate(clusters, start=1):

        if len(cluster) > 4:
            continue

        malignidades = []

        for ann in cluster:

            if ann.malignancy == 3:
                continue

            malignidades.append(ann.malignancy)

        if len(malignidades) < 2:
            continue

        benignos = sum(1 for m in malignidades if m in [1, 2])
        malignos = sum(1 for m in malignidades if m in [4, 5])

        if benignos < 2 and malignos < 2:
            continue

        if benignos > malignos:
            classe_final = "benigno"
        elif malignos > benignos:
            classe_final = "maligno"
        else:
            continue

        dados.append({
            "patient_id": scan.patient_id,
            "cluster_id": cluster_id,
            "num_anotacoes": len(cluster),
            "votos_benignos": benignos,
            "votos_malignos": malignos,
            "classe_final": classe_final
        })

df = pd.DataFrame(dados)

print()
print("Total de nódulos válidos:", len(df))

print()
print(df["classe_final"].value_counts())

df.to_csv(
    "cenario_concordancia_2_medicos.csv",
    index=False,
    encoding="utf-8"
)

print()
print("Arquivo salvo:")
print("cenario_concordancia_2_medicos.csv")
