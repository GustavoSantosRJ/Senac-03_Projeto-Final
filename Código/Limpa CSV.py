import pandas as pd
import numpy as np
import polars as pl
from pathlib import Path

df = pl.read_csv(Path('..') / 'Data' / 'atividade_DistribuicaoCloroquinaOseltamivir.csv')

print(df)

'''
# Conversão do VALOR_PARCELA para número (atividade 1.1)
df = df_teste_gov.with_columns(
    pl.col('VALOR_PARCELA')                          # Seleciona a coluna de texto
    .str.replace(',', '.')                           # Substitui a vírgula decimal por ponto
    .cast(pl.Float64)                                # Converte o tipo para número decimal de 64 bits
    .alias('VALOR_PARCELA')                          # Sobrescreve a própria coluna com o tipo corrigido
)

# Remoção da coluna NOME_FAVORECIDO (atividade 1.2)
df.drop('NOME_FAVORECIDO')

# Salva o DataFrame em formato Parquet e lê o resultado final (atividade 1.3)`pl.read_parquet()`.
arquivo = Path('..') / 'Data' / 'atividade1_anonimizada.parquet'
df.write_parquet(arquivo)
'''
