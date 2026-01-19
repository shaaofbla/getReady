from dash import html, dcc, Input, Output, State, callback, register_page
import dash_mantine_components as dmc
import json
import pandas as pd
import plotly.express as px
import os

register_page(__name__, path="/stats")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

file_path = os.path.join(BASE_DIR, 'data', 'statData.json')
with open(file_path, 'r') as file:
    data = json.load(file)
file.close()

df = pd.DataFrame(data)

# Load job profiles for select dropdown
job_file_path = os.path.join(BASE_DIR, 'data', 'jobIdsToJobNames.json')
with open(job_file_path, 'r') as file:
    profilesLabels = json.load(file)
file.close()

# Create select data with all jobs
profilesLabelsSelectData = [{"value": "all", "label": "Alle Berufe anzeigen"}]
for value in profilesLabels:
    profilesLabelsSelectData.append({
        "value": value,
        "label": profilesLabels[value]
    })

fig_scatter = px.scatter(
    df,
    x="nTargetsGerman",
    y="nTargetsMath",
    hover_data=["jobName"],
    color="Level",
    title="Scatter Plot: Deutsch vs Mathematik",
)
fig_scatter.update_layout(
    xaxis_title="Anzahl Kompetenzen Deutsch",
    yaxis_title="Anzahl Kompetenzen Mathematik",
    height=600,
)

# Create empty initial figure for detail plot
fig_detail = {
    "data": [],
    "layout": {
        "title": "Wähle einen Beruf, um Details anzusehen",
        "xaxis": {"visible": False},
        "yaxis": {"visible": False},
        "height": 400
    }
}


layout = html.Div([
    dmc.Grid(
        grow=True,
        children=[
            dmc.Col(
                dmc.Card(
                    children=[
                        dcc.Graph(
                            id="scatter-plot",
                            figure=fig_scatter,
                            config={"displaylogo": False}
                        ),
                    ],
                    shadow="sm",
                    radius="md",
                    withBorder=True,
                    style={"height": "100%"}
                ),
                span=8
            ),
            dmc.Col(
                [
                    dmc.Select(
                        label="Wähle einen Beruf",
                        placeholder="Wähle einen Beruf",
                        id="search-input-stats",
                        value="all",
                        searchable=True,
                        data=profilesLabelsSelectData,
                        style={"marginBottom": "20px"}
                    ),
                    dmc.Card(
                        children=[
                            dcc.Graph(
                                id="detail-plot",
                                figure=fig_detail,
                                config={"displaylogo": False}
                            ),
                        ],
                        shadow="sm",
                        radius="md",
                        withBorder=True,
                        style={"height": "400px"}
                    )
                ],
                span=4
            )
        ]
    )
])


@callback(
    Output("scatter-plot", "figure"),
    Input("search-input-stats", "value"),
)
def filter_scatter_plot(selected_value):
    """Highlight matching jobs while keeping all data visible with Level colors"""
    # Create a copy of the dataframe
    plot_df = df.copy()
    print("Selected value:", selected_value) 
    # Add a column to mark matches based on jobID
    if selected_value != "all":
        plot_df["is_match"] = plot_df["jobId"] == selected_value
    else:
        plot_df["is_match"] = False
    
    # Create scatter plot with Level colors
    fig = px.scatter(
        plot_df,
        x="nTargetsGerman",
        y="nTargetsMath",
        hover_data=["jobName"],
        color="Level",
        title="Scatter Plot: Deutsch vs Mathematik",
    )
    
    # Adjust marker sizes and opacity based on match
    for trace in fig.data:
        # Get the level for this trace
        level_name = trace.name
        
        # Filter dataframe to only points in this trace
        trace_df = plot_df[plot_df["Level"] == level_name]
        
        # Create size and opacity arrays for only this trace's points
        sizes = [15 if match else 8 for match in trace_df["is_match"]]
        opacities = [1.0 if match else 0.4 for match in trace_df["is_match"]]
        
        trace.marker.size = sizes
        trace.marker.opacity = opacities
    
    fig.update_layout(
        xaxis_title="Anzahl Kompetenzen Deutsch",
        yaxis_title="Anzahl Kompetenzen Mathematik",
        height=600,
    )
    
    return fig


@callback(
    Output("detail-plot", "figure"),
    Input("search-input-stats", "value"),
)
def create_spider_plot(selected_value):
    """Create a spider/radar plot for the selected job"""
    # If no job selected, return empty figure
    if selected_value == "all" or not selected_value:
        return {
            "data": [],
            "layout": {
                "title": "Wähle einen Beruf, um Details anzusehen",
                "xaxis": {"visible": False},
                "yaxis": {"visible": False}
            }
        }
    
    # Find the row for this job
    job_row = df[df["jobId"] == selected_value]
    
    if job_row.empty:
        return {
            "data": [],
            "layout": {
                "title": "Beruf nicht gefunden",
                "xaxis": {"visible": False},
                "yaxis": {"visible": False}
            }
        }
    
    job_row = job_row.iloc[0]
    job_name = job_row["jobName"]
    
    # Prepare data for spider plot
    categories = [
        "Sprechen",
        "Schreiben",
        "Hören",
        "Lesen",
        "Zahlen & Variablen",
        "Form & Raum",
        "Grössen, Funktionen, Daten & Zufall"
    ]
    
    # Use already normalized values from statData.json (convert to percentage 0-100)
    values_deutsch = [
        job_row.get("nTargetsGerman_Sprechen_relativ", 0) * 100,
        job_row.get("nTargetsGerman_Schreiben_relativ", 0) * 100,
        job_row.get("nTargetsGerman_Hören_relativ", 0) * 100,
        job_row.get("nTargetsGerman_Lesen_relativ", 0) * 100,
        0,  # Placeholder für Mathe
        0,  # Placeholder für Mathe
        0,  # Placeholder für Mathe
    ]
    
    values_math = [
        0,  # Placeholder für Deutsch
        0,  # Placeholder für Deutsch
        0,  # Placeholder für Deutsch
        0,  # Placeholder für Deutsch
        job_row.get("nTargetsMath_ZuV_relativ", 0) * 100,
        job_row.get("nTargetsMath_FuR_relativ", 0) * 100,
        job_row.get("nTargetsMath_GFDuZ_relativ", 0) * 100,
    ]
    print("Values Deutsch:", values_deutsch)
    print("Values Math:", values_math)
    # Create spider plot using plotly graph_objects
    import plotly.graph_objects as go
    
    fig = go.Figure()
    
    # Add Deutsch trace
    fig.add_trace(go.Scatterpolar(
        r=values_deutsch,
        theta=categories,
        fill='toself',
        name='Deutsch',
        line=dict(color='blue'),
        marker=dict(color='blue')
    ))
    
    # Add Mathematik trace
    fig.add_trace(go.Scatterpolar(
        r=values_math,
        theta=categories,
        fill='toself',
        name='Mathematik',
        line=dict(color='red'),
        marker=dict(color='red')
    ))
    
    fig.update_layout(
        title=f"Kompetenzen: {job_name}",
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                ticksuffix="%"
            )
        ),
        showlegend=True,
        height=400
    )
    
    return fig
