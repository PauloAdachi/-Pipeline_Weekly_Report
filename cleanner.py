import pandas as pd
import os

# Caminhos
input_path = r"C:\Users\PauloAdachi\Documents\Pipeline_Weekly_Report - Copia\Pipeline_Weekly_Report\inputs\Tarefa (project.task).xlsx"
output_dir = r"C:\Users\PauloAdachi\Documents\Pipeline_Weekly_Report - Copia\Pipeline_Weekly_Report\reports"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "Tarefa_clean.xlsx")

# Leitura da planilha
df = pd.read_excel(input_path, sheet_name="Sheet1")

# Colunas a excluir
cols_to_drop = [
    "Marco", "Cliente", "Tempo alocado", "Tempo gasto", "Dias restantes",
    "Tempo restante no SO", "Progresso", "Atividades", "Prazo da minha atividade",
    "Texto da avaliação", "Estágio pessoal", "Tarefa primária",
    "Sub-tasks/Sub-tasks Allocated Time", "Tarefa concluída", "Sub-tasks/Data de início"
]
df = df.drop(columns=[c for c in cols_to_drop if c in df.columns], errors="ignore")

# Colunas a preencher com o valor de cima
cols_to_ffill = ["ID externo", "Título", "Projeto", "Criado em", "Última atualização de estágio"]
df[cols_to_ffill] = df[cols_to_ffill].ffill()

# Preencher 'Responsáveis' por grupo de 'ID externo'
df["Responsáveis"] = df.groupby("ID externo")["Responsáveis"].transform(lambda x: x.ffill())

# Preencher colunas adicionais por grupo de 'ID externo'
cols_to_fill_by_group = ["Prazo final", "Prioridade", "Marcadores", "Situação", "Estágio"]
for col in cols_to_fill_by_group:
    if col in df.columns:
        df[col] = df.groupby("ID externo")[col].transform(lambda x: x.ffill())

# Remover linhas completamente vazias
df = df.dropna(how="all")

# Salvar resultado final
df.to_excel(output_path, index=False)

print(f"Arquivo limpo salvo em: {output_path}")