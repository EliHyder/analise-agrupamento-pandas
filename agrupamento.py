import pandas as pd

df_vendas = pd.DataFrame({
    'Categoria': ['Eletrônicos', 'Móveis', 'Eletrônicos', 'Decoração', 'Móveis', 'Eletrônicos'],
    'Produto': ['TV', 'Mesa', 'Celular', 'Vaso', 'Cadeira', 'Tablet'],
    'Quantidade_Vendida': [10, 5, 20, 15, 8, 30],
    'Preco_Unitario': [1500, 400, 3000, 50, 200, 1200]
})
df_vendas["Receita_Total"] = df_vendas["Quantidade_Vendida"] * df_vendas["Preco_Unitario"]

# Agrupando por Categoria e somando a Receita Total
df_resumo = df_vendas.groupby('Categoria').agg({'Receita_Total': 'sum', 'Quantidade_Vendida': 'mean', 'Preco_Unitario': 'std'}).reset_index()
print(df_resumo)