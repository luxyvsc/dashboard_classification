# Projeto Dash de Machine Learning

Este projeto é uma aplicação web interativa desenvolvida com Python para análise e visualização de dados utilizando machine learning. O objetivo é facilitar o uso de modelos preditivos e gráficos dinâmicos em um ambiente acessível via navegador.

## Estrutura do Projeto

- `app.py` / `main.py`: Arquivos principais para inicialização da aplicação Dash.
- `Dockerfile`: Permite a criação de um container Docker para facilitar o deploy.
- `requirements.txt`: Lista de dependências Python necessárias para rodar o projeto.
- `treina_modelo.py`: Script para treinamento do modelo de machine learning.
- `modelo_xgboost.pkl`: Arquivo serializado do modelo treinado (XGBoost).
- `medians.pkl`: Arquivo com valores medianos utilizados no processamento dos dados.
- `assets/`: Pasta para arquivos estáticos (ex: estilos SCSS).
- `paginas/`: Módulos Python com páginas e componentes da aplicação Dash.

## Como Executar

1. **Instale as dependências:**
   ```powershell
   pip install -r requirements.txt
   ```
2. **Execute a aplicação:**
   ```powershell
   python app.py
   ```
   ou
   ```powershell
   python main.py
   ```
3. **Acesse no navegador:**
   Normalmente em `http://localhost:8050`.

## Treinamento do Modelo

Execute o script `treina_modelo.py` para treinar e salvar o modelo em `modelo_xgboost.pkl`.

## Estrutura de Páginas

- `paginas/app_form.py`: Página de formulário para entrada de dados.
- `paginas/app_graficos.py`: Página de gráficos e visualizações.
