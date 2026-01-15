import pandas as pd

 
df_planilhas_moveis = pd.read_csv('./aula03/planilha_moveis.csv')
print(df_planilhas_moveis)

df_planilhas_moveis['Total Vendido'] = (
    df_planilhas_moveis['Vendidos'] * df_planilhas_moveis['Preco']
).round(2)

print(df_planilhas_moveis[['Produto', 'Total Vendido']])

total_vendas = df_planilhas_moveis['Total Vendido'].sum()
mais_vendidos = df_planilhas_moveis['Total Vendido'].max()
media_vendas = df_planilhas_moveis['Total Vendido'].mean()
menos_vendidos = df_planilhas_moveis['Total Vendido'].min()

print(50*"=")
print('\nResumo: (R$)')
print(f'Total Vendas: {total_vendas}')
print(f'Maior Venda: {mais_vendidos}')
print(f'Media: {media_vendas}')
print(f'Menor Venda: {menos_vendidos}')




