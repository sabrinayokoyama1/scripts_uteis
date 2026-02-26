import pandas as pd
import os

# Pergunta o caminho do arquivo no terminal
caminho_xlsx = input("Digite o caminho completo do arquivo .xlsx: ").strip().strip('"')

# Verifica se o arquivo existe
if not os.path.isfile(caminho_xlsx):
    print("Arquivo não encontrado.")
else:
    try:
        # Lê o arquivo Excel
        df = pd.read_excel(caminho_xlsx)

        # Cria o caminho do CSV no mesmo diretório
        caminho_csv = os.path.splitext(caminho_xlsx)[0] + ".csv"

        # Salva como CSV
        df.to_csv(caminho_csv, index=False)

        print(f"Arquivo gerado com sucesso em:\n{caminho_csv}")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")
