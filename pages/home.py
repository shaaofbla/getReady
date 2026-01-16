from dash import html, dcc, register_page
import dash_mantine_components as dmc
import pages.theme as theme

register_page(__name__, path="/")

# Farben aus dem Projekt-Theme verwenden
primary_color = theme.custom_pallete['deutsch'][1]

hero = dmc.Grid(
    children=[
        dmc.Col(
            dmc.Stack(
                children=[
                    dmc.Title("Willkommen zur Lernlandkarte", order=1),
                    dmc.Text(
                        "Interaktive Visualisierungen der Berufsprofile und Kompetenzen — erkunde, vergleiche und exportiere Kompetenzkarten für Berufe.",
                        size="lg",
                        color="dimmed",
                    ),
                    dmc.Group(
                        spacing="md",
                        children=[
                            dcc.Link(dmc.Button("Deutsch-Profile betrachten", color=primary_color), href="/deutsch"),
                            dcc.Link(dmc.Button("Mathematik-Profile", variant="outline", color=primary_color), href="/math"),
                        ],
                    ),
                    dmc.Space(h=10),
                    dmc.Text("Schnellzugriff:", weight=700),
                    dmc.Group(
                        spacing="sm",
                        children=[
                            dmc.Badge("Interaktiv", color=primary_color),
                            dmc.Badge("Export (SVG)", color=primary_color),
                            dmc.Badge("Vergleichen", color=primary_color),
                        ],
                    ),
                ],
                spacing="md",
                justify="flex-start",
            ),
            span=7,
        ),
        dmc.Col(
            dmc.Card(
                children=[
                    dmc.Center(dmc.Text("Grafikvorschau", weight=700)),
                    dmc.Space(h=10),
                    dmc.Center(
                        dmc.Paper(
                            dmc.Center(html.Div("Cytoscape Vorschau", style={"color": "white", "fontWeight": 700})),
                            style={"width": "100%", "height": "220px", "background": "linear-gradient(135deg, #f9c74f 0%, #f3722c 100%)", "borderRadius": "8px"},
                            p="md",
                        )
                    ),
                    dmc.Space(h=10),
                    dmc.Text("Öffne die Seiten für Deutsch oder Mathematik, um interaktive Kompetenzkarten zu sehen.", size="sm", color="dimmed")
                ],
                shadow="sm",
                p="lg",
            ),
            span=5,
        )
    ],
    align="center",
    gutter="xl",
)

features = dmc.SimpleGrid(cols=3, spacing="lg", breakpoints=[{"maxWidth": 980, "cols": 2}, {"maxWidth": 600, "cols": 1}], children=[
    dmc.Card(children=[
        dmc.Text("Interaktive Visualisierung", weight=700),
        dmc.Space(h=6),
        dmc.Text("Erkunde Kompetenzen in einem interaktiven Netz und klicke auf Knoten für Details.")
    ], shadow="xs", p="md"),
    dmc.Card(children=[
        dmc.Text("Profile vergleichen", weight=700),
        dmc.Space(h=6),
        dmc.Text("Vergleiche zwei Berufsprofile und hebe gemeinsame sowie unterschiedliche Kompetenzen hervor.")
    ], shadow="xs", p="md"),
    dmc.Card(children=[
        dmc.Text("Export & Download", weight=700),
        dmc.Space(h=6),
        dmc.Text("Erzeuge SVG-Exports deiner Kompetenzkarte zum Teilen oder Einbinden in Berichte.")
    ], shadow="xs", p="md"),
])

layout = dmc.Container(
    children=[
        dmc.Space(h=20),
        hero,
        dmc.Space(h=30),
        dmc.Title("Was Sie hier finden", order=2),
        dmc.Space(h=10),
        features,
        dmc.Space(h=40),
        dmc.Center(dmc.Text("© Lernlandkarte — Interaktive Kompetenzkarten", size="sm", color="dimmed")),
        dmc.Space(h=30),
    ],
    fluid=True,
)
