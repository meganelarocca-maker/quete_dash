#Bloc 1-import
 
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output
import dash_bootstrap_components as dbc

#Bloc 2-chargement et preparation 

#lecture du csv 

url = "https://raw.githubusercontent.com/chriszapp/datasets/main/books.csv"

df= pd.read_csv(
    url,
    engine="python",
    on_bad_lines="skip",
    skipinitialspace=True
)

#création de parenthesis

df['parenthesis'] = df['title'].str.extract(r'\((.*?)\)')

# Création de title_display
df['title_display'] = df.apply(
    lambda row: row['parenthesis'] if isinstance(row['parenthesis'], str) and '#' in row['parenthesis'] else row['title'],
    axis=1
)

#création de df_top_10

df_top_10=df[['title_display','authors','num_pages']].sort_values(by="num_pages", ascending=False).head(10)

#Bloc 3-figure

fig = px.bar(
    data_frame=df_top_10,
    x='num_pages',
    y='title_display',
    orientation='h',
    title='Top 10 des livres avec le plus de pages',
    labels={
        'num_pages': 'Nombre de pages',
        'title_display': 'Titre'
    }
)

fig.update_layout(
    xaxis=dict(range=[0, 7000]),
    yaxis=dict(autorange='reversed'),
    plot_bgcolor="#fdfcf9",   # fond du graph
    paper_bgcolor="#fdfcf9",  # fond global
    font=dict(color="#2f3e2f"), #texte vert 
)

fig.update_traces(marker_color="#7a9e7e")

#Bloc 4-préparation du dropdown auteurs

authors_option = [
    {"label": author, "value": author}
    for author in sorted(df_top_10['authors'].dropna().unique())]

#Bloc 5 - Layout Dash

#Bootstrap

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = dbc.Container(
    [
        dbc.Row(
            dbc.Col(
                html.Div(
                    [
                        html.H1(
                            "Bibliothèque des Géants",
                            className="app-title"
                        ),
                        html.P(
                            "Explore les ouvrages les plus imposants dans une ambiance de forêt ancienne.",
                            className="app-subtitle"
                        ),
                    ],
                    className="hero-block"
                ),
                width=12
            )
        ),

        dbc.Row(
            [
                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                html.H4("Filtres", className="section-title"),

                                html.Label("Auteur", className="field-label"),
                                dcc.Dropdown(
                                    id="dropdown-author",
                                    options=authors_option,
                                    placeholder="Choisir un auteur",
                                    className="custom-dropdown"
                                ),

                                html.Label("Nombre de pages max", className="field-label mt-4"),
                                dcc.Input(
                                    id="input-pages",
                                    type="number",
                                    placeholder="Ex : 500",
                                    className="custom-input"
                                ),
                            ]
                        ),
                        className="forest-card filter-card fade-in"
                    ),
                    md=4
                ),

                dbc.Col(
                    dbc.Card(
                        dbc.CardBody(
                            [
                                dcc.Graph(
                                    id="graph-books",
                                    figure=fig,
                                    config={"displayModeBar": False}
                                )
                            ]
                        ),
                        className="forest-card graph-card fade-in"
                    ),
                    md=8
                ),
            ],
            className="g-4"
        ),
    ],
    fluid=True,
    className="app-shell"
)
#Bloc 6-callback

@app.callback(
    Output("graph-books", "figure"),
    Input("dropdown-author", "value"),
    Input("input-pages", "value")
)
def update_graph(author, pages):
    
    df_filtered = df.copy()

    if author:
        df_filtered = df_filtered[df_filtered['authors'] == author]

    if pages:
        df_filtered = df_filtered[df_filtered['num_pages'] <= pages]

    df_filtered = df_filtered.sort_values(by='num_pages',ascending=False).head(10)

    fig_filtered = px.bar(
        data_frame=df_filtered,
        x='num_pages',
        y='title_display',
        orientation='h',
        title='Top 10 des livres avec le plus de pages',
        labels={
            'num_pages': 'Nombre de pages',
            'title_display': 'Titre'
        }
    )

    fig_filtered.update_layout(
        xaxis=dict(range=[0, 7000]),
        yaxis=dict(autorange='reversed'),
        plot_bgcolor="#fdfcf9",   # fond du graph
        paper_bgcolor="#fdfcf9",  # fond global
        font=dict(color="#2f3e2f"),  # texte vert foncé
    )

    fig_filtered.update_traces(
    marker_color="#7a9e7e"
)

    # refaire graphique

    return fig_filtered

#Bloc 7-lancement

if __name__ == "__main__":
    app.run(debug=True)