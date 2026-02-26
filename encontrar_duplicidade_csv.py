import pandas as pd
import os

# Perguntar o caminho do arquivo
arquivo_csv = input("Caminho do arquivo CSV: ").strip().strip('"')

if not os.path.exists(arquivo_csv):
    print("Arquivo não encontrado.")
    exit()

# Perguntar a coluna
coluna = input("Nome da coluna para verificar duplicados: ").strip()

# Ler o arquivo
df = pd.read_csv(arquivo_csv, sep=";", dtype=str)

# Verificar se a coluna existe
if coluna not in df.columns:
    print(f"A coluna '{coluna}' não existe no arquivo.")
    exit()

# Remover espaços
df[coluna] = df[coluna].str.strip()

# Procura duplicatas
duplicados = df[df.duplicated(subset=coluna, keep=False)]

if duplicados.empty:
    print("Nenhum duplicado encontrado.")
else:
    print("Duplicados encontrados:")
    print(duplicados[coluna].value_counts())

    # SALVAR ARQUIVO NO MESMO DIRETORIO
    caminho_saida = os.path.join(os.path.dirname(arquivo_csv), "duplicados.csv")
    duplicados.to_csv(caminho_saida, sep=";", index=False)

    print("Arquivo 'duplicados.csv' criado no mesmo diretório.")
