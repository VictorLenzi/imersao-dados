import pandas as pd

df = pd.read_csv("https://raw.githubusercontent.com/guilhermeonrails/data-jobs/refs/heads/main/salaries.csv")

# Mostra as 5 primeiras linhas do df
#print(df.head())

# infos gerais, colunas, valores'=""
#print(df.info())

# exibe estatisticas, min, media, max
#print(df.describe())

#formato, qtd linhas e cols
#print(df.shape)

# seta variaveis com qtd de linhas e cols
#linhas, colunas = df.shape[0], df.shape[1]
#print(f"Quantidade de linhas:", {linhas})
#print(f"Quantidade de colunas:", {colunas})

# exibe nome das colunas
#print(df.columns)

# conta qts vezes aparece experience level 
#print(df["experience_level"].value_counts())

# conta qts vezes aparece employment type
#print(df["employment_type"].value_counts())

# traducao da coluna citada e replace para novo nome
experience_level = {
    "SE": "senior",
    "MI": "pleno",
    "EN": "junior",
    "EX": "executivo"
}
df["experience_level"] = df["experience_level"].replace(experience_level)
#print(df['experience_level'].value_counts())

employment_type = {
    'FT': 'integral',
    'PT': 'parcial',
    'CT': 'contrato',
    'FL': 'freelancer'
}
df['employment_type'] = df['employment_type'].replace(employment_type)
#print(df['employment_type'].value_counts())

company_size = {
    'L': 'grande',
    'S': 'pequena',
    'M':	'media'

}
df['company_size'] = df['company_size'].replace(company_size)
#print(df['company_size'].value_counts())

remote_ratio = {
    0: 'presencial',
    100: 'remoto',
    50: 'hibrido'
}

df['remote_ratio'] = df['remote_ratio'].replace(remote_ratio)
#print(df['remote_ratio'].value_counts())

# exibe estatisticas, min, media, max
#print(df.describe(include=object))

# exibe True onde há nulos
#print(df.isnull())

# mostra qtd de valores nulos em cada coluna
#print(df.isnull().sum())

# mostra os valores unicos da coluna especificada
#print(df["work_year"].unique())

# exibe as linhas q contenham ao menos 1 valor nulo
#print(df[df.isnull().any(axis=1)])

