import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='Dashboard', page_icon='📊', layout='wide')


@st.cache_data
def load_data():
    df = pd.read_csv('titanic.csv')
    df['survived_label'] = df['survived'].map({0: 'died', 1: 'survived'})
    df['class_label'] = df['pclass'].map({1: '1st', 2: '2nd', 3: '3rd'})
    return df


df = load_data()

st.title('📊 Passenger Dashboard')

st.sidebar.header('Filters')

st.subheader('Fare by class')
fig = px.box(
    df,
    x='class_label',
    y='fare',
    color='sex',
    labels={'class_label': 'Class', 'fare': 'Fare'},
)
st.plotly_chart(fig, use_container_width=True)


st.title('Survival by class')

sexes = st.multiselect(
    'Sex', sorted(df['sex'].unique()), default=sorted(df['sex'].unique())
)

filtered = df[df['sex'].isin(sexes)]
rates = filtered.groupby('pclass')['survived'].mean()

st.bar_chart(rates)
st.caption(f'{len(filtered)} passengers')
