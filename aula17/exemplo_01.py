# CRIANDO AMBIENTE VIRTUAL (VENV)
# python -m venv venv
# source ./venv/Scripts/activate

# INSTALANDO BIBLIOTECAS DO "requirements.txt"
# pip install -r./requirements.txt

from sqlalchemy import create_engine
import pandas as pd

# variaveis de conexão, serve para definir as credenciais para se obter a conexão com um banco de dados
host = 'localhost'
user = 'root'
password = ''
database = 'bd_biblioteca02'

# URL de conexão com o banco, estabelece conexão com o banco de dados
engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

# obtendo os dados do banco, dentro de um "try" para contornar erro
try:
    # lendo as tabelas, criando novos dataframes de cada tabela dentro do python
    df_usuarios = pd.read_sql('tb_usuarios', engine)
    df_livros = pd.read_sql('tb_livros', engine)
    df_itens_alugados = pd.read_sql('tb_itens_alugados', engine)
    df_alugados = pd.read_sql('tb_alugados', engine)

except Exception as e:
    print(f"Erro na conexão: {e}")

# relacionando dados do banco de dados
try:
    # relacionando tabela livros com a tabela itens alugados
    df_merge01 = pd.merge(df_livros, df_itens_alugados, on = 'id_livro')
    # print(df_merge01)

    # quando as séries forem de nomes diferentes, sendo elas chaves primarias/estrangeiras
    # df_merge01 = pd.merge(df_livros, df_itens_alugados, left_on = 'codigo_livro', right_on = "livro_código")
    # left_on define a série do data frame definido na esquerda (df_livros), right_on define a série do data frame definido na direita(df_itens_alugados)

    # relacionando o resultado de "df_merge01" com a tabela alugados
    df_merge02 = pd.merge(df_merge01, df_alugados, on = 'id_aluguel')
    # print(df_merge02)

    # resultado final, relacionando segundo resultado (merge_01 e alugados) com a tabela usuarios
    df_dados = pd.merge(df_merge02, df_usuarios, on = 'id_usuario')
    # print(df_dados)

    # para os filtros em pandas, usar & para 'and' e | para "or"
    filtro = (
        (df_dados['data_devolucao'] >= '2024-11-01') & (df_dados['data_devolucao'] <= '2024-11-30')
    )
    # print(filtro)

    df_novembro = df_dados[filtro]
    print('\nRelatório de livros alugados em Novembro: ')
    # formato do print a seguir só para separar cada tabela por linha, tudo na mesma linha também funciona
    print(
        df_novembro[
            [
                'id_usuario', 'nome', 'cidade',
                'data_aluguel', 'data_devolucao', 'valor',
                'titulo'
            ]
        ]
    )

    # exemplo de filtro usando como base uma query(sql)
    # df_novembro_query = df_dados.query(
    #     'data_devolucao >= "2024-11-01" and data_devolucao <= "2024-11-30"'
    # )

    # print(df_novembro_query)

except Exception as e:
    print(f'Erro ao relacionar os dados: {e}')