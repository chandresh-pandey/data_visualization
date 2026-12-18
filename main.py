
from dash import Dash, html

app = Dash(__name__)

# Expose the Flask server to Gunicorn
server = app.server

# Define dashboard layout
app.layout = html.Div([
    html.H1("Welcome to Python Dash"),
    html.P("My first Interactive Dashboard"),
    html.H2("Learning Dash Framework")
])

# Run locally
if __name__ == "__main__":
    app.run(debug=True)
