from ucimlrepo import fetch_ucirepo
import plotly.express as px
from dash import dcc, html
import dash_bootstrap_components as dbc

heart_disease = fetch_ucirepo(id=45)
dados = heart_disease.data.features

figure_hist = px.histogram(dados, x='age', title='histograma de idades')
div_hist = html.Div([
        dcc.Graph(
            id='grafico-histograma',
            figure=figure_hist
        )
    ])

dados['doenca'] = (heart_disease.data.targets > 0) * 1
figure_box = px.box(dados, x='doenca', y='age', color='doenca', title='Boxplot de Idades com Doença')
div_box = html.Div([
        dcc.Graph(
            id='grafico-boxplot',
            figure=figure_box
        )
    ])

figura_boxplot_chol = px.box(dados, x='doenca', y='chol', color='doenca', title='Boxplot de Colesterol Sérico')
div_do_boxplot_chol = html.Div([
            dcc.Graph(figure=figura_boxplot_chol)
        ])

figura_boxplot_trestbps = px.box(dados, x='doenca', y='trestbps', color='doenca', title='Boxplot de Pressão Arterial em Repouso')
div_do_boxplot_trestbps = html.Div([
            dcc.Graph(figure=figura_boxplot_trestbps)
        ])

layout = html.Div(children=[
    html.H1(children='Análise de Dados - UCI Repository Heart Disease', className='text-center mt-4 mb-4'),
    dbc.Container([
        dbc.Row([
            dbc.Col([div_hist, div_do_boxplot_chol], md=6),
            dbc.Col([div_box, div_do_boxplot_trestbps], md=6)
        ]),
    ])
])
