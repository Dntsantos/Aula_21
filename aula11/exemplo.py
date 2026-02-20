import polars as pl
import pandas as pd
from datetime import datetime

ENDERECO_DADOS = './../DADOS/202501_NovoBolsaFamilia.csv'

try:
    inicio = datetime.now()
    print('Obtendo os dados...')

    # PANDAS
    # df_bolsa_familia = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    # print(df_bolsa_familia.head())

    # POLARS
    df_bolsa_familia = pl.read_csv(ENDERECO_DADOS, separator=';', encoding='iso-8859-1')
    print(df_bolsa_familia.head())


    fim = datetime.now()
    print(f'Tempo total de Execução: {fim - inicio}')
     # Tempo total de Execução: 0:00:23.211356



except Exception as e:
    print(f'Erro ao obter dados: {e}')

