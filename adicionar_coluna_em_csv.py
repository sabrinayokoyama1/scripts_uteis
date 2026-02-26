import pandas as pd
import os

# Pergunta o caminho do arquivo
input_csv = input("Caminho do arquivo CSV (ex: dados.csv): ").strip().strip('"')

if not os.path.exists(input_csv):
    print("Arquivo não encontrado.")
    exit()

# Pergunta o nome da nova coluna
nova_coluna = input("Nome da nova coluna: ").strip()

# Pergunta o valor fixo
valor_fixo = input("Valor fixo da coluna: ").strip()

# Lê o CSV
df = pd.read_csv(input_csv, dtype=str)

# Adiciona a nova coluna
df[nova_coluna] = valor_fixo


# Define o caminho de saída com o mesmo nome do arquivo de entrada
output_csv = os.path.join(os.path.dirname(input_csv), os.path.basename(input_csv))

# Salva o novo CSV
df.to_csv(output_csv, index=False)

print("Arquivo gerado com sucesso!")
print("Salvo em:", output_csv)
