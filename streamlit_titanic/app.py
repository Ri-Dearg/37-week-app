"""Streamlit Titanic Dashboard."""

import pandas as pd
import streamlit as st

st.set_page_config(page_title='Titanic Dataset', page_icon='🚢', layout='wide')


@st.cache_data
def load_data():
    df = pd.read_csv('titanic.csv')
    df['survived_label'] = df['survived'].map({0: 'died', 1: 'survived'})
    df['class_label'] = df['pclass'].map({1: '1st', 2: '2nd', 3: '3rd'})
    return df


df = load_data()

st.title('🚢 Titanic Explorer')
st.write('Explore the Titanic passenger survival dataset.')

col1, col2, col3 = st.columns(3)
col1.metric('Passengers', len(df))
col2.metric('Survivors', int(df['survived'].sum()))
col3.metric('Survival rate', f'{df["survived"].mean():.1%}')

st.divider()

st.subheader('What are we looking at?')

with st.expander('Look at the raw data'):
    st.dataframe(df)
