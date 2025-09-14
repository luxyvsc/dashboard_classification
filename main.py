from dash import dcc, html, Dash
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc
import paginas
from app import app

navegacao = dbc.NavbarSimple(
    children=[
        dbc.NavItem(dbc.NavLink("Gráficos", href="/graficos")),
        dbc.NavItem(dbc.NavLink("Formulário de Previsão", href="/form")),
    ],
    brand="Dashboard de Doença Cardíaca",
    brand_href="#",
    color="primary",
    dark=True,
)

app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    navegacao,
    html.Div(id='page-content')
])

@app.callback(
    output=Output('page-content', 'children'),
    inputs=[Input('url', 'pathname')]
)
def render_page_content(pathname):
    if pathname == '/form':
        return paginas.app_form.layout
    elif pathname == '/graficos':
        return paginas.app_graficos.layout
    else:
        return html.H1('404: Página não encontrada', className='text-center mt-4')

app.run_server(debug=False, port=8080, host='0.0.0.0')