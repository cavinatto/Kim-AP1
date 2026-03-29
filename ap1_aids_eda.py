"""AP1 - Análise Exploratória de Dados (AIDS_Classification.csv)

Script pensado para Google Colab.
Ele cobre todos os desafios solicitados:
1) Limpeza e engenharia de atributos.
2) Box plots (idade e peso por desfecho infected).
3) Barras de média de cd420 por tratamento.
4) Scatter plot cd40 x cd420 com hue por symptom + correlação.
5) Probabilidades frequentista e condicionais + gráfico de barras.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


# ------------------------------
# Configurações visuais
# ------------------------------
sns.set_theme(style="whitegrid", context="talk")
plt.rcParams["figure.figsize"] = (10, 6)


# ------------------------------
# 1) Carga e limpeza dos dados
# ------------------------------
df = pd.read_csv("AIDS_Classification.csv")
print("Dimensão inicial:", df.shape)

# Verificação de nulos
missing_counts = df.isna().sum()
print("\nValores ausentes por coluna:\n", missing_counts)

# Estratégia de limpeza:
# - Como o dataset original não possui nulos, apenas deixamos a rotina preparada.
# - Se surgirem nulos em colunas numéricas, fazemos imputação pela mediana.
num_candidates = ["age", "wtkg", "cd40", "cd420"]
for col in num_candidates:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
        if df[col].isna().any():
            df[col] = df[col].fillna(df[col].median())

# Garantia de tipos numéricos solicitados
print("\nTipos após conversão:\n", df[["age", "wtkg", "cd40", "cd420"]].dtypes)

# Nova coluna: variação absoluta de CD4
# (diferença absoluta entre baseline e semana 20)
df["cd4_delta"] = (df["cd420"] - df["cd40"]).abs()
print("\nResumo cd4_delta:\n", df["cd4_delta"].describe())


# ------------------------------
# 2) Box plots (wtkg e age por infected)
# ------------------------------
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

sns.boxplot(data=df, x="infected", y="wtkg", ax=axes[0], palette="Set2")
axes[0].set_title("Distribuição de wtkg por infected")
axes[0].set_xlabel("infected (0=Não, 1=Sim)")
axes[0].set_ylabel("Peso (kg)")

sns.boxplot(data=df, x="infected", y="age", ax=axes[1], palette="Set3")
axes[1].set_title("Distribuição de age por infected")
axes[1].set_xlabel("infected (0=Não, 1=Sim)")
axes[1].set_ylabel("Idade (anos)")

plt.tight_layout()
plt.savefig("desafio2_boxplots.png", dpi=150)
plt.show()


# ------------------------------
# 3) Barras: média de cd420 por tratamento
# ------------------------------
cd420_by_trt = (
    df.groupby("trt", as_index=False)["cd420"]
    .mean()
    .sort_values("cd420", ascending=False)
)
print("\nMédia de cd420 por tratamento:\n", cd420_by_trt)

best_trt = cd420_by_trt.iloc[0]["trt"]
colors = ["#2ca02c" if trt == best_trt else "#9ecae1" for trt in cd420_by_trt["trt"]]

plt.figure(figsize=(10, 6))
sns.barplot(data=cd420_by_trt, x="trt", y="cd420", palette=colors)
plt.title("Média de CD4 na semana 20 (cd420) por tratamento")
plt.xlabel("Tratamento (trt)")
plt.ylabel("Média cd420")

for i, row in cd420_by_trt.reset_index(drop=True).iterrows():
    plt.text(i, row["cd420"] + 2, f"{row['cd420']:.1f}", ha="center", fontsize=11)

plt.tight_layout()
plt.savefig("desafio3_barras_cd420.png", dpi=150)
plt.show()


# ------------------------------
# 4) Scatter + correlação
# ------------------------------
plt.figure(figsize=(10, 7))
sns.scatterplot(
    data=df,
    x="cd40",
    y="cd420",
    hue="symptom",
    alpha=0.7,
    palette="coolwarm",
)
plt.title("Relação entre CD4 inicial (cd40) e CD4 semana 20 (cd420)")
plt.xlabel("cd40 (início)")
plt.ylabel("cd420 (semana 20)")
plt.legend(title="symptom")
plt.tight_layout()
plt.savefig("desafio4_scatter_cd4.png", dpi=150)
plt.show()

corr_cd4 = df["cd40"].corr(df["cd420"])
print(f"\nCorrelação de Pearson entre cd40 e cd420: {corr_cd4:.3f}")


# ------------------------------
# 5) Probabilidades
# ------------------------------
p_infected = df["infected"].mean()
p_infected_given_symptom_1 = df.loc[df["symptom"] == 1, "infected"].mean()
p_infected_given_symptom_0 = df.loc[df["symptom"] == 0, "infected"].mean()

print("\n--- Probabilidades ---")
print(f"P(Infectado): {p_infected:.4f} ({p_infected*100:.2f}%)")
print(
    "P(Infectado | Symptom=1): "
    f"{p_infected_given_symptom_1:.4f} ({p_infected_given_symptom_1*100:.2f}%)"
)
print(
    "P(Infectado | Symptom=0): "
    f"{p_infected_given_symptom_0:.4f} ({p_infected_given_symptom_0*100:.2f}%)"
)

plt.figure(figsize=(8, 6))
prob_df = pd.DataFrame(
    {
        "Grupo": ["Symptom = 1", "Symptom = 0"],
        "Probabilidade": [p_infected_given_symptom_1, p_infected_given_symptom_0],
    }
)
sns.barplot(data=prob_df, x="Grupo", y="Probabilidade", palette=["#d62728", "#1f77b4"])
plt.title("Comparação de risco: P(Infected | Symptom)")
plt.ylim(0, max(prob_df["Probabilidade"]) * 1.25)

for i, v in enumerate(prob_df["Probabilidade"]):
    plt.text(i, v + 0.01, f"{v*100:.1f}%", ha="center", fontsize=12)

plt.tight_layout()
plt.savefig("exercicio_probabilidades_sintomas.png", dpi=150)
plt.show()


# ------------------------------
# Apoio rápido para storytelling (estatísticas de resumo)
# ------------------------------
print("\nResumo wtkg por infected:\n", df.groupby("infected")["wtkg"].describe())
print("\nResumo age por infected:\n", df.groupby("infected")["age"].describe())

print("\nScript finalizado. Arquivos de imagem salvos no diretório atual.")
