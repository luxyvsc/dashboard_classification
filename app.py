from dash import Dash
import dash_bootstrap_components as dbc

app = Dash(__name__, external_stylesheets=['assets/main.scss', dbc.themes.FLATLY], suppress_callback_exceptions=True)