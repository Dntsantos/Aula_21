import polars as pl
import pandas as pd
from datetime import datetime

ENDERECO_DADOS = './../DADOS/'


try:
    inicio = datetime.now()
    print('Obtendo os dados...')

    df_bolsa_familia = None
    lista_arquivos = ['202501_NovoBolsaFamilia.csv','202502_NovoBolsaFamilia.csv']

    for arquivo in lista_arquivos:
        print(f'Lendo o mês: {arquivo}')
        # df = pd.read_csv(ENDERECO_DADOS + arquivo, sep=';', encoding='iso-8859-1') PANDAS
        df = pl.read_csv(ENDERECO_DADOS + arquivo, separator=';', encoding='iso-8859-1') # POLARS
        
        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])
            print(df.head())
    del df

    print(df_bolsa_familia)

    fim = datetime.now()
    print(f'Tempo total de Execução: {fim - inicio}')
     # Tempo total de Execução: 0:00:23.211356



except Exception as e:
    print(f'Erro ao obter dados: {e}')
