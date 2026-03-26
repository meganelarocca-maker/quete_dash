#Bloc 1-import
 
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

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
    yaxis=dict(autorange='reversed')
)

#Bloc 4-préparation du dropdown auteurs

authors_option = [
    {"label": author, "value": author}
    for author in sorted(df_top_10['authors'].dropna().unique())]

#Bloc 5 - Layout Dash

app = Dash(__name__)

app.layout = html.Div(
    [
        html.H1(
            "Top 10 des livres contenant le plus de pages",
            style={
                "textAlign": "center",
                "marginBottom": "30px"
            }
        ),

        html.Div(
            [
                dcc.Graph(id="graph-books" , figure=fig)
            ],
            style={
                "backgroundColor": "white",
                "padding": "20px",
                "borderRadius": "12px",
                "boxShadow": "0 2px 8px rgba(0,0,0,0.08)",
                "marginBottom": "30px"
            }
        ),

        html.Div(
            [
                html.H3("Filtres", style={"marginBottom": "15px"}),

                html.Label("Choisir un auteur"),
                dcc.Dropdown(
                    id= "dropdown-author",
                    options=  authors_option,
                    placeholder="Sélectionner un auteur",
                    style={"marginBottom": "20px"}
                ),

                html.Label("Nombre maximum de pages"),
                dcc.Input(
                    id="input-pages",
                    type="number",
                    placeholder="Entrer un nombre",
                    style={
                        "width": "100%",
                        "padding": "10px"
                    }
                ),
            ],
            style={
                "backgroundColor": "white",
                "padding": "20px",
                "borderRadius": "12px",
                "boxShadow": "0 2px 8px rgba(0,0,0,0.08)"
            }
        ),
    ],
    style={
        "maxWidth": "1200px",
        "margin": "0 auto",
        "padding": "30px",
        "backgroundColor": "#f5f7fb",
        "minHeight": "100vh"
    }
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
        yaxis=dict(autorange='reversed')
    )

    # refaire graphique

    return fig_filtered

#Bloc 7-lancement 

if __name__ == "__main__":
    app.run(debug=True)