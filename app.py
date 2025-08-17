# importando as bibliotecas
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px

#acertando a pagina
st.set_page_config(page_title="Dashboard de Carros", page_icon=":car:", layout="wide")


# importando os dados
@st.cache_data
def get_data():    
    df = pd.read_csv('C:\\Users\\SAMSUNG\\Desktop\\app\\cars.csv', sep=",", on_bad_lines="skip")
    
    # padronizando nomes das colunas
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_")
        .str.replace("/", "_")
        .str.lower()
    )
    return df

df = get_data()

# criando o sidebar 
st.sidebar.header("Filtros")

manufacture = st.sidebar.multiselect(
    "Selecione o Fabricante",
    options=df['manufacturer'].unique(),
    default=df['manufacturer'].unique()
)   

automation = st.sidebar.radio(
    "Selecione o Cambio",
    options=df['automation'].unique()
)
    
use_category = st.sidebar.radio(
    "Usados nacionais ou importados",
    options=df['foreign_local_used'].unique()
)    

# criando a página principal com os gráficos e KPI
df_select = df.query(
    "manufacturer in @manufacture and automation == @automation and foreign_local_used == @use_category"
)
# adicionando um titulo

st.title("🚗 Dashboard de Carros em Estoque")
st.markdown('##')

# Mensagem se não houver dados
if df_select.empty:
    st.warning("⚠️ Nenhum carro encontrado com os filtros selecionados.")
    st.stop()

#criando os KPIs e graficos 

average_price = int(df_select['price'].mean()/1000 )
car_count = df_select.shape[0]
earliest_make_year = df_select['make-year'].min()

first_column, second_column, third_column = st.columns(3)
with first_column:
    st.subheader("Preço Médio")
    st.subheader(f"R$ {average_price:,} mil")
with second_column:
    st.subheader("Total de Carros ")
    st.subheader(f"{car_count:,} Cars")
with third_column:
    st.subheader("Ano de Fabricação Mais Antigo")
    st.subheader(f"{earliest_make_year}")

#grafico de barras preco por modelo

price_per_color= df_select.groupby(by=['color'])[['price']].sum().sort_values(by='price', ascending=False)

price_per_color = (
    df_select.groupby(by=['color'])[['price']]
    .sum()
    .sort_values(by='price', ascending=False)
)

# Preço por fabricante
price_per_make = (
    df_select.groupby(by=['manufacturer'])[['price']]
    .sum()
    .sort_values(by='price', ascending=False)
)

# Top 4 fabricantes por valor
top4_makes = price_per_make.head(4)


# Gráficos


# Gráfico de barras - Preço por cor
fig_color_price = px.bar(
    price_per_color/1000,
    x="price",
    y=price_per_color.index,
    orientation='h',
    title="<b>Preço por cor</b>",
    color_discrete_sequence=["#0083B8"] * len(price_per_color),
    template="plotly_white"
)
fig_color_price.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(showgrid=False, zeroline=False),
    yaxis=dict(showgrid=False, zeroline=False)
)

# Gráfico de barras - Preço por fabricante
make_price_fig = px.bar(
    price_per_make/1000,
    x=price_per_make.index,
    y="price",
    orientation='v',
    title="<b>Preço por fabricante</b>",
    color_discrete_sequence=["#0083B8"] * len(price_per_make),
    template="plotly_white"
)
make_price_fig.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(showgrid=False, zeroline=False),
    yaxis=dict(showgrid=False, zeroline=False)
)

# Gráfico de pizza - Top 4 fabricantes
fig_pie_top4 = px.pie(
    top4_makes,
    values="price",
    names=top4_makes.index,
    title="<b>Top 4 fabricantes por valor</b>",
    hole=0.4
)

# graficos layout 

col1, col2, col3 = st.columns(3)

with col1:
    st.plotly_chart(fig_color_price, use_container_width=True)

with col2:
    st.plotly_chart(make_price_fig, use_container_width=True)

with col3:
    st.plotly_chart(fig_pie_top4, use_container_width=True)

   #st.dataframe(df_select)

# lotti <!=>
