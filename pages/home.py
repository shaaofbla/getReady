from dash import html, dcc, register_page
import dash_mantine_components as dmc
import pages.theme as theme

register_page(__name__, path="/")

# Farben aus dem Projekt-Theme verwenden
primary_color = theme.custom_pallete['deutsch'][1]

hero = dmc.Stack(
    children=[
        dmc.Stack(
            children=[
                dmc.Group(
                    spacing="md",
                    style={"alignItems": "center"},
                    children=[
                        html.Img(
                            src="/assets/logo_400x400.png",
                            style={"height": "60px", "width": "auto"}
                        ),
                        dmc.Title("Willkommen zu Lernatlas", order=1, style={"fontSize": "clamp(1.5rem, 5vw, 2.5rem)"}),
                    ]
                ),
                dmc.Text(
                    "Interaktive Visualisierungen der Kompetenzen für verschiedene Berufsprofile — erkunde und vergleiche. Die App stellt die Daten des BKD Kompetenzrasters für Deutsch und Mathematik übersichtlich dar, um für Lernende das Lernen sichtbarer zu machen und bei der schulischen Selbsteinschätzung während der Berufswahl zu unterstützen.",
                    size="lg",
                    color="dimmed",
                ),
            ],
            spacing="md",
            justify="flex-start",
        ),
        dmc.Card(
            children=[
                dmc.Stack(
                    spacing="md",
                    children=[
                        dmc.Group(
                            spacing="md",
                            position="center",
                            style={"alignItems": "center", "justifyContent": "center"},
                            children=[
                                html.Div(
                                    dmc.Center(
                                        html.A(
                                            html.Img(
                                                src="/assets/Kompetenzraster.png",
                                                style={"width": "100%", "maxWidth": "500px", "height": "auto", "borderRadius": "6px"}
                                            ),
                                            href="https://app-p-kompetenzraster.azurewebsites.net/#/",
                                            target="_blank",
                                            style={"textDecoration": "none"}
                                        ),
                                    ),
                                    style={"flex": "1 1 300px"}
                                ),
                                html.Div(
                                    dmc.Center(
                                        dmc.Text("→", size="xl", weight=700, style={"fontSize": "3rem"}),
                                        style={"height": "100%"}
                                    ),
                                    className="arrow-right",
                                    style={"flex": "0 0 auto"}
                                ),
                                html.Div(
                                    dmc.Center(
                                        dmc.Text("↓", size="xl", weight=700, style={"fontSize": "3rem"}),
                                    ),
                                    className="arrow-down",
                                    style={"display": "none", "flex": "0 0 auto"}
                                ),
                                html.Div(
                                    dmc.Center(
                                        html.Img(
                                            src="/assets/Beispiel-Karte.png",
                                            style={"width": "100%", "maxWidth": "500px", "height": "auto", "borderRadius": "6px"}
                                        ),
                                    ),
                                    style={"flex": "1 1 300px"}
                                ),
                            ],
                        ),
                        dmc.Text("Vom Kompetenzraster zur interaktiven Visualisierung", size="sm", color="dimmed", align="center")
                    ]
                ),
            ],
            shadow="sm",
            p="lg",
        ),
        dmc.Group(
            spacing="md",
            position="center",
            style={"flexWrap": "wrap", "justifyContent": "center"},
            children=[
                
                dcc.Link(dmc.Button("Übersicht: Berufe", color=primary_color, fullWidth=True, style={"minWidth": "200px"}), href="/stats", style={"textDecoration": "none", "flex": "1 1 200px"}),
                dcc.Link(dmc.Button("Kompetenzprofile Mathematik", variant="outline", color=primary_color, fullWidth=True, style={"minWidth": "200px"}), href="/math", style={"textDecoration": "none", "flex": "1 1 200px"}),
                dcc.Link(dmc.Button("Kompetenzprofile Deutsch", variant="outline", color=primary_color, fullWidth=True, style={"minWidth": "200px"}), href="/deutsch", style={"textDecoration": "none", "flex": "1 1 200px"}),
            ],
        ),
    ],
    spacing="xl",
)

features = dmc.SimpleGrid(
    cols=3, 
    spacing="lg", 
    breakpoints=[
        {"maxWidth": 980, "cols": 2, "spacing": "md"}, 
        {"maxWidth": 600, "cols": 1, "spacing": "sm"}
    ], 
    children=[
        dmc.Card(children=[
            dmc.Text("Interaktive Visualisierung", weight=700, style={"fontSize": "clamp(0.9rem, 2.5vw, 1.1rem)"}),
            dmc.Space(h=6),
            dmc.Text("Erkunde Kompetenzen in einem interaktiven Netz und klicke auf Knoten für Details.", size="sm")
        ], shadow="xs", p="md"),
        dmc.Card(children=[
            dmc.Text("Profile vergleichen", weight=700, style={"fontSize": "clamp(0.9rem, 2.5vw, 1.1rem)"}),
            dmc.Space(h=6),
            dmc.Text("Vergleiche zwei Berufsprofile und hebe gemeinsame sowie unterschiedliche Kompetenzen hervor.", size="sm")
        ], shadow="xs", p="md"),
        dmc.Card(children=[
            dmc.Text("Export & Download", weight=700, style={"fontSize": "clamp(0.9rem, 2.5vw, 1.1rem)"}),
            dmc.Space(h=6),
            dmc.Text("Erzeuge SVG-Exports deiner Kompetenzkarte zum Teilen oder Einbinden in Berichte.", size="sm")
        ], shadow="xs", p="md"),
    ]
)

layout = dmc.Container(
    children=[
        dmc.Space(h=20),
        hero,
        dmc.Space(h=40),
        dmc.Center(dmc.Text("© Lernatlas — Interaktive Kompetenzkarten", size="sm", color="dimmed", style={"textAlign": "center", "padding": "0 1rem"})),
        dmc.Space(h=30),
    ],
    fluid=False,
    size="xl",
    px="md",
    style={"maxWidth": "1400px"},
)
