import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
import seaborn as sns

df = pd.read_csv("https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv")

novos_nomes = {
    'work_year': 'ano',
    'experience_level': 'senioridade',
    'employment_type': 'contrato',
    'job_title': 'cargo',
    'salary': 'salario',
    'salary_currency': 'moeda',
    'salary_in_usd': 'usd',
    'employee_residence': 'residencia',
    'remote_ratio': 'remoto',
    'company_location': 'empresa',
    'company_size': 'tamanho_empresa'
}

# Aplicando renomeação
df.rename(columns=novos_nomes, inplace=True)

# Verificando resultado
# print(df.head())

df_salarios = pd.DataFrame({
    'nome': ["Ana", "Bruno", "Caio", "Diana", "João"],
    'salario': [4000, np.nan, 5000, np.nan, 3000]
})

# Preencher com a média salarial
# df_salarios['salario_media'] = df_salarios['salario'].fillna(df_salarios['salario'].mean().round(2))

# Preencher com a mediana salarial
df_salarios['salario_mediana'] = df_salarios['salario'].fillna(df_salarios['salario'].median())

#print(df_salarios)

# Preencher com valor anterior. (Para preencher com o valor posterior, alterar ffill para bfill)
df_temperaturas = pd.DataFrame({
    "Dia": ["Seg", "Ter", "Qua", "Qui", "Sex"],
    "Temperatura": [30, np.nan, np.nan, 28, 27]
})

df_temperaturas['preenchido_ffill'] = df_temperaturas['Temperatura'].ffill()

#print(df_temperaturas)

# Preencher com valor fixo
df_cidades = pd.DataFrame({
    'nome': ['Ana', 'Bruno', 'Carlos', 'Diana', 'Eduardo'],
    'cidade': ['São Paulo', np.nan, 'Curitiba', np.nan, 'Salvador']
})

df_cidades['cidade_corrigida'] = df_cidades['cidade'].fillna('Não informado')

#print(df_cidades)

# Remove linhas com anos nulos
df_limpo = df.dropna()
#print(df_limpo)
#print(df_limpo.isnull().sum()) # Verifica qtd de nulos na coluna

#print(df_limpo.info()) # info das colunas

df_limpo = df_limpo.assign(ano=df_limpo['ano'].astype('Int64'))
#print(df_limpo)

# df_limpo['senioridade'].value_counts().plot(kind='bar', title="Distribuição de Senioridade")

#sns.barplot(data=df_limpo, x='senioridade', y='usd', estimator='mean')

#plt.figure(figsize=(8, 5))
#sns.barplot(data=df_limpo, x='senioridade', y='usd', estimator='mean')
#plt.title('Salário médio por nível de senioridade')
#plt.ylabel('Salário médio (USD)')
#plt.xlabel('Senioridade')

# Ordenando as categorias do maior para o menor valor:

ordem = df.groupby('senioridade')['usd'].mean().sort_values(ascending=False).index

#plt.figure(figsize=(8, 5))
#sns.barplot(data=df_limpo, x='senioridade', y='usd', estimator='mean', order=ordem)
#plt.title('Salário médio por nível de senioridade')
#plt.ylabel('Salário Médio (USD)')
#plt.xlabel('Senioridade')
#plt.show()

# Analisando a distribuição dos salários

#
# plt.figure(figsize=(8, 4))
#sns.histplot(df_limpo['usd'], bins=50, kde=True)
#plt.title('Distribuição dos Salários')
#plt.xlabel('Salário em USD')
#plt.ylabel('Frequência')
#plt.show()

# Qual país paga o maior média salarial para cientistas de dados especificamente?

df_ds = df_limpo[df_limpo['cargo'] == 'Data Scientist']
media_ds = df_ds.groupby('residencia')['usd'].mean().sort_values(ascending=False).reset_index()

plt.figure(figsize=(10, 5))
sns.barplot(x='residencia', y='usd', data=media_ds.head(5))
plt.title('Top 5 Países que com maiores médias salarias para Cientistas de Dados')
plt.xlabel('País')
plt.ylabel('Salário Médio (USD)')
plt.show()