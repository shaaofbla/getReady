from dash import html, register_page

# Register this file as a page
#register_page(__name__, path="/about")

#layout = html.Div("Welcome to the About Page!")

#from dash import html, register_page

# Register this file as a separate page
register_page(__name__, path="/about")

layout = html.Div(
    style={
        "maxWidth": "900px",
        "margin": "0 auto",
        "padding": "40px 20px",
        "fontFamily": "Arial, sans-serif",
        "lineHeight": "1.6",
    },
    children=[
        # Header
        html.H1(
            "Get Ready - Kompetenz mit Übersicht",
            style={
                "fontSize": "42px",
                "fontWeight": "700",
                "marginBottom": "10px",
                "color": "#2A3F5F",
            },
        ),

        html.P(
            "GetReady ist eine Anwendung um den Kompetenzraster der BKD für SCH als Übersicht darzustellen  ",
            style={"fontSize": "18px", "color": "#444"},
        ),

        html.Hr(style={"margin": "40px 0"}),

        # Section 1
        html.H2(
            "Our Mission",
            style={"fontSize": "28px", "marginBottom": "10px", "color": "#2A3F5F"},
        ),
        html.P(
            "We aim to deliver clear, interactive data insights that empower "
            "users to explore information intuitively. This project "
            "emphasizes transparency, usability, and thoughtful design.",
            style={"fontSize": "17px"},
        ),

        html.Br(),

        # Section 2
        html.H2(
            "What This App Includes",
            style={"fontSize": "28px", "marginBottom": "10px", "color": "#2A3F5F"},
        ),
        html.Ul(
            children=[
                html.Li("Clean, responsive layout built entirely in Python"),
                html.Li("Interactive visualizations using Plotly"),
                html.Li("Multi-page routing powered by Dash Pages"),
                html.Li("Reusable components and consistent styling"),
            ],
            style={"fontSize": "17px", "marginLeft": "20px"},
        ),

        html.Br(),

        # Section 3
        html.H2(
            "About the Developer",
            style={"fontSize": "28px", "marginBottom": "10px", "color": "#2A3F5F"},
        ),
        html.P(
            "This application was created by a data enthusiast passionate about "
            "building beautiful tools that turn complex information into "
            "clear stories. If you have feedback or ideas for improvements, "
            "feel free to reach out!",
            style={"fontSize": "17px"},
        ),

        html.Br(),

        # Footer area
        html.Div(
            "Thank you for exploring this dashboard!",
            style={
                "fontSize": "16px",
                "marginTop": "40px",
                "paddingTop": "20px",
                "borderTop": "1px solid #ddd",
                "color": "#666",
                "textAlign": "center",
            },
        ),
    ],
)
