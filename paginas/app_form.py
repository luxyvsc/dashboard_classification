from app import app
from dash import html
from dash.dependencies import Input, Output, State
import pandas as pd
import dash_bootstrap_components as dbc
import joblib

modelo = joblib.load('modelo_xgboost.pkl')
medianas = joblib.load('medians.pkl')

formulario = dbc.Container([
    html.H1("Previsão de doença cardiaca", className='text-center mt-4'),
    html.P("Preencha o formulário abaixo com suas informações para prever a presença de doença cardíaca.", className='text-center mb-4'),
    dbc.Row([
        dbc.Col([
            dbc.CardGroup([
                dbc.Label('Idade'),
                dbc.Input(id='idade', type='number', value=0, placeholder='Digite sua idade'),
                ], className='mb-3'),
                
                dbc.CardGroup([
                    dbc.Label('Sexo Biológico'),
                    dbc.Select(
                        id='sexo',
                        options=[
                            {'label': 'Masculino', 'value': 1},
                            {'label': 'Feminino', 'value': 0}
                        ],
                        value=1
                    ),
                ], className='mb-3'),
                
                #tipo de dor no peito
                dbc.CardGroup([
                    dbc.Label('Tipo de Dor no Peito'),
                    dbc.Select(
                        id='cp',
                        options=[
                            {'label': 'Angina típica', 'value': 1},
                            {'label': 'Angina atípica', 'value': 2},
                            {'label': 'Dor não angina', 'value': 3},
                            {'label': 'Assintomático', 'value': 4}
                        ],
                        value=1
                    ),
                ], className='mb-3'),
                
                #trestbps
                dbc.CardGroup([
                    dbc.Label('Pressão Arterial em Repouso (mm Hg)'),
                    dbc.Input(id='trestbps', type='number', value=0, placeholder='Digite sua pressão arterial em repouso'),
                ], className='mb-3'),
                
                #colesterol
                dbc.CardGroup([
                    dbc.Label('Colesterol Sérico'),
                    dbc.Input(id='chol', type='number', value=0, placeholder='Digite seu colesterol sérico'),
                ], className='mb-3'),
                
                #fbs
                dbc.CardGroup([
                    dbc.Label('Açúcar no Sangue em Jejum > 120 mg/dl'),
                    dbc.Select(
                        id='fbs',
                        options=[
                            {'label': 'Sim', 'value': 1},
                            {'label': 'Não', 'value': 0}
                        ],
                        value=0
                    ),
                ], className='mb-3'),
                
                
                # restecg
                dbc.CardGroup([
                    dbc.Label('Resultados Eletrocardiográficos em Repouso'),
                    dbc.Select(
                        id='restecg',
                        options=[
                            {'label': 'Normal', 'value': 0},
                            {'label': 'Anormalidade de ST-T', 'value': 1},
                            {'label': 'Hipertrofia ventricular esquerda', 'value': 2}
                        ],
                        value=0
                    ),
                ], className='mb-3'),
            ]),
            
            dbc.Col([
                #thalach
                dbc.CardGroup([
                    dbc.Label('Frequência Cardíaca Máxima Alcançada'),
                    dbc.Input(id='thalach', type='number', value=0, placeholder='Digite sua frequência cardíaca máxima alcançada'),
                ], className='mb-3'),
                
                #exang
                dbc.CardGroup([
                    dbc.Label('Angina Induzida por Exercício'),
                    dbc.Select(
                        id='exang',
                        options=[
                            {'label': 'Sim', 'value': 1},
                            {'label': 'Não', 'value': 0}
                        ],
                        value=0
                    ),
                ], className='mb-3'),
                
                #oldpeak
                dbc.CardGroup([
                    dbc.Label('Depressão ST Induzida por Exercício'),
                    dbc.Input(id='oldpeak', type='number', value=0, placeholder='Digite a depressão ST induzida por exercício'),
                ], className='mb-3'),
                
                #slope
                dbc.CardGroup([
                    dbc.Label('Inclinação do Segmento ST do Pico do Exercício'),
                    dbc.Select(
                        id='slope',
                        options=[
                            {'label': 'Inclinação Positiva', 'value': 1},
                            {'label': 'Plano', 'value': 2},
                            {'label': 'Inclinação Negativa', 'value': 3}
                        ],
                        value=1
                    ),
                ], className='mb-3'),
                
                #ca
                dbc.CardGroup([
                    dbc.Label('Número de Vasos Principais (0-3) Coloridos por Fluoroscopia'),
                    # 0, 1, 2 or 3
                    dbc.Select(
                        id='ca',
                        options=[
                            {'label': '0', 'value': 0},
                            {'label': '1', 'value': 1},
                            {'label': '2', 'value': 2},
                            {'label': '3', 'value': 3}
                        ],
                        value=0
                    ),
                ], className='mb-3'),
                
                #thal
                dbc.CardGroup([
                    dbc.Label('Cintilografia do miocárdio'),
                    dbc.Select(
                        id='thal',
                        options=[
                            {'label': 'Normal', 'value': 3},
                            {'label': 'Defeito Fixo', 'value': 6},
                            {'label': 'Defeito Reversível', 'value': 7}
                        ],
                        value=3
                    ),
                ], className='mb-3'),
                
                #botao previsao
                dbc.Button('Prever Doença Cardíaca', id='botao_prever', n_clicks=0, color='primary', style={'margin-top': '2rem'}),
            ]),
        ])
    ], fluid=True)

layout = html.Div([
    formulario,
    html.Div(id='previsao')
])


@app.callback(
    output=Output('previsao', 'children'),
    inputs=[Input('botao_prever', 'n_clicks')],
    state=[
        State('idade', 'value'),
        State('sexo', 'value'),
        State('cp', 'value'),
        State('trestbps', 'value'),
        State('chol', 'value'),
        State('fbs', 'value'),
        State('restecg', 'value'),
        State('thalach', 'value'),
        State('exang', 'value'),
        State('oldpeak', 'value'),
        State('slope', 'value'),
        State('ca', 'value'),
        State('thal', 'value')
    ],
)
def prever_doenca(n_clicks, idade, sexo, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal):
    if n_clicks == 0:
        return ''
    else:
        modelo = joblib.load('modelo_xgboost.pkl')
        entrada_usuario = pd.DataFrame(
            data = [[idade, sexo, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]],
            columns = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        )
        
        entrada_usuario.fillna(medianas, inplace=True)

        # oldpeak para float
        entrada_usuario['oldpeak'] = entrada_usuario['oldpeak'].astype(float)
        
        #os outros como int
        for col in entrada_usuario.columns:
            if col != 'oldpeak':
                entrada_usuario[col] = entrada_usuario[col].astype(int)
        predicao = modelo.predict(entrada_usuario)[0]
        if predicao == 1:
            mensagem = 'Você tem alta probabilidade de doença cardíaca. Consulte um médico.'
            cor_do_alerta = 'danger'
        else:
            mensagem = 'Você tem baixa probabilidade de doença cardíaca. Mantenha um estilo de vida saudável.'
            cor_do_alerta = 'success'

    alerta = dbc.Alert(mensagem, color=cor_do_alerta, className='mt-4 text')
    return alerta
