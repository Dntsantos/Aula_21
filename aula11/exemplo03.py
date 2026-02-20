import polars as pl
import pandas as pd
from datetime import datetime

ENDEREÇO_DADOS = './../DADOS/'

try:
    inicio = datetime.now()
    print('Obtendo os dados...')
        
    df_bolsa_familia = None
    lista_arquivos = ['202503_NovoBolsaFamilia.csv','202504_NovoBolsaFamilia.csv']
    
    for arquivo in lista_arquivos:
        print(f'Lendo o mês: {arquivo}')

        df = pl.read_csv(ENDEREÇO_DADOS + arquivo, separator=';', encoding= 'iso-8859-1')

        print(df.head())

        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])

    del df

    print(df_bolsa_familia.head())
    print(df_bolsa_familia.shape)
    print(df_bolsa_familia.columns)

    fim = datetime.now()
    print(f'Tempo total de Execução: {fim - inicio}')

except Exception as e:
    print(f'Erro ao obter dados: {e}')