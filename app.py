from dash import Dash, dcc, html, Input, Output
from charts import cars, classes, locations, overview, make_charts

app = Dash(__name__)
app.layout = html.Div([
    html.H1('Car Observation Dashboard'),
    html.P('Compare visible car mods, estimated car age and car class across locations.'),
    html.H4('Car classes'),
    dcc.Checklist(classes, classes, id='class-filter', inline=True),
    html.H4('Locations'),
    dcc.Checklist(locations, locations, id='location-filter', inline=True),
    html.H4('Location chart display'),
    dcc.RadioItems(['Count', 'Percent'], 'Count', id='mode', inline=True),
    html.H3(id='summary'),
    html.Div([
        dcc.Graph(figure=overview),
        dcc.Graph(id='matrix'),
        dcc.Graph(id='counts'),
        dcc.Graph(id='locations')
    ], style={'display':'grid', 'gridTemplateColumns':'repeat(auto-fit, minmax(420px, 1fr))'}),
    html.P('* = fewer than 3 observations'),
    html.P('The sunburst diagram always shows all observations. The other three charts use the selected classes and locations.')
], style={'maxWidth':'1250px', 'margin':'auto', 'fontFamily':'Arial', 'padding':'20px'})


@app.callback(
    Output('summary', 'children'),
    Output('matrix', 'figure'),
    Output('counts', 'figure'),
    Output('locations', 'figure'),
    Input('class-filter', 'value'),
    Input('location-filter', 'value'),
    Input('mode', 'value')
)
def update_dashboard(selected_classes, selected_locations, mode):
    data, matrix, bars, location_chart = make_charts(selected_classes, selected_locations, mode)
    total = len(data)
    modified = int(data['Is Modified'].sum())
    rate = f'{100 * modified / total:.1f}%' if total else 'N/A'
    summary = f'Selected: {total}/{len(cars)} cars | Modded: {modified} ({rate})'
    return summary, matrix, bars, location_chart


if __name__ == '__main__':
    app.run(debug=False)
