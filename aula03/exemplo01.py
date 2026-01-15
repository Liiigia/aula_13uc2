import pandas as pd
import numpy as np
import os

os.system('cls')      # comando para li,par a tela, o que já foi impresso antes
df_planilhas_custos = pd.read_csv('./aula03/planilha_de_custos.csv')
# print(df_planilhas_custos)

df_planilhas_custos['Custo Total (R$)'] = (
    df_planilhas_custos['Preco de Compra (R$)'] +
    (df_planilhas_custos['Preco de Compra (R$)'] * df_planilhas_custos['Imposto (%)']) / 100 +
    df_planilhas_custos['Frete (R$)'] + 
    df_planilhas_custos['Taxa Operacional (R$)'] 
).round(2)

# print(df_planilhas_custos.head())       # executo este comando para ve se funcionou
print(df_planilhas_custos[['Produto', 'Custo Total (R$)']].head())

total_custos = df_planilhas_custos['Custo Total (R$)'].sum()
media_custos= df_planilhas_custos['Custo Total (R$)'].mean()
menor_custo = df_planilhas_custos['Custo Total (R$)'].min()
maior_custo = df_planilhas_custos['Custo Total (R$)'].max()

print(50*"=")
print('\nResumo: (R$)')
print(f'Total: {total_custos}')
print(f'Media de Custo: {media_custos}')
print(f'Menor: {menor_custo}')
print(f'Maior: {maior_custo}')

#--------------------- Medidas Estatísticas - Biblioteca Numpy
array_custo_total = np.array(df_planilhas_custos['Custo Total (R$)'])
# print(array_custo_total)

media = np.mean(array_custo_total)
mediana = np.median(array_custo_total)

# Calculando os Quartis
q1 = np.quantile(array_custo_total, 0.25)
q2 = np.quantile(array_custo_total, 0.50)
q3 = np.quantile(array_custo_total, 0.75)

print('\nMedidas Estatísticas')
print(30*"=")
print(f'Media: {media}')
print(f'Meidana: {mediana}')
print(f'Q1: {q1}')
print(f'Q2: {q2}')
print(f'Q3: {q3}')


print(df_planilhas_custos[df_planilhas_custos['Custo Total (R$)'] > q3])
