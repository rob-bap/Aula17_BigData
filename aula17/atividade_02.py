from sqlalchemy import create_engine
import pandas as pd 

# usando biblioteca .env para esconder variaveis de conexão de um código
from dotenv import load_dotenv # importando "load_dotenv" para relizar a conexão com o arquivo ".env"
import os # biblioteca que uiliza informações do sistema

# load_dotenv()

def conecta_banco():
    # trocando variaveis de conexão para as que estão escritos no arquivo ".env", utilizando a biblioteca "dotenv"
    host = os.getenv('DB_HOST')
    user = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    database = os.getenv('DB_DATABASE')

    engine = create_engine (
        f'mysql+pymysql://{user}:{password}@{host}/{database}'
    )

    return engine
    # fim da função

load_dotenv()

engine = conecta_banco()

try:
    df_clientes = pd.read_sql('tb_clientes', engine)
    df_itens = pd.read_sql('tb_itens', engine)
    df_pedidos = pd.read_sql('tb_pedidos', engine)
    df_produtos = pd.read_sql('tb_produtos', engine)

except Exception as e:
    print(f'Erro durante a conexão : {e}')

try:
    df_merge01 = pd.merge(df_clientes, df_pedidos, on = "codigo_cliente")
    df_merge02 = pd.merge(df_merge01,df_itens, on = "codigo_pedido" )
    df_dados = pd.merge(df_merge02, df_produtos, on = "codigo_produto")
    filtro = ( (df_dados['cidade'] == 'Sao Paulo') | (df_dados['cidade'] == 'Curitiba'))
    df_resultado = df_dados[filtro]
    print('\nRelatório de pedidos realizados na cidade de São Paulo')
    print(
        df_resultado[
            [
                'nome','sobrenome', 'cidade',
                'codigo_pedido', 'data_pedido', 'valor',
                'produto'

            ]
        ]   
    )

except Exception as e:
    print(f'Erro ao relacionar os dados: {e}')