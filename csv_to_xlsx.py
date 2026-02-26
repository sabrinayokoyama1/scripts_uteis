import os
import pandas as pd

# Definir caminho da pasta Downloads do usuário
pasta_downloads = os.path.join(os.path.expanduser("~"), "Downloads")

# Solicitar o nome do arquivo
nome_arquivo = input("Digite o nome do arquivo CSV (ex: dados.csv): ").strip()

# Caminho completo do arquivo dentro da pasta Downloads
caminho_arquivo = os.path.join(pasta_downloads, nome_arquivo)

# Verificar se o arquivo existe
if not os.path.isfile(caminho_arquivo):
    print("Arquivo não encontrado na pasta Downloads.")
    exit()

# Garantir que é um arquivo CSV
if not nome_arquivo.lower().endswith(".csv"):
    print("O arquivo informado não é um CSV.")
    exit()

# Definir nome do arquivo Excel na mesma pasta Downloads
nome_excel = os.path.splitext(nome_arquivo)[0] + ".xlsx"
caminho_excel = os.path.join(pasta_downloads, nome_excel)

try:
    # Ler o CSV
    df = pd.read_csv(caminho_arquivo)

    # Salvar como Excel
    df.to_excel(caminho_excel, index=False)

    print(f"Arquivo convertido com sucesso: {caminho_excel}")

except Exception as e:
    print(f"Erro ao converter o arquivo: {e}")