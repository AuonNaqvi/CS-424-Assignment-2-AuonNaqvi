from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

cars = pd.read_csv(Path(__file__).parent / 'CarsCleaned.csv')
years = ['Pre 05', '05-09', '10-14', '15-19', '20-26']
classes = ['Economy', 'Luxury', 'Performance']
locations = sorted(cars['Location'].unique())


def make_charts(selected_classes, selected_locations, mode):
    # All charts have same filters applied except sunburst
    data = cars[cars['Class'].isin(selected_classes) &
                cars['Location'].isin(selected_locations)]
    # slightly different logic than the original matrix stuff cuz I wanted to try smthn new. Works the same tho
    rates = data.groupby(['Year_Range', 'Class'])['Is Modified'].agg(['sum', 'count'])
    percentages, labels = [], []
    for year in years:
        row, text = [], []
        for car_class in classes:
            if (year, car_class) in rates.index:
                modified, total = rates.loc[(year, car_class)]
                row.append(100 * modified / total)
                warning = '*' if total < 3 else ''
                text.append(f'{100 * modified / total:.1f}%{warning}<br>{modified}/{total}')
            else:
                row.append(None)
                text.append('No cars')
        percentages.append(row)
        labels.append(text)
    matrix = go.Figure(go.Heatmap(x=classes, y=years, z=percentages, text=labels, texttemplate='%{text}', hoverongaps=False, colorscale='Blues', zmin=0, zmax=100, colorbar=dict(title='Mod %')))
    matrix.update_layout(title='Modded rate by year and class', xaxis_type='category', yaxis_type='category')

    counts = data.groupby('Year_Range')['Is Modified'].agg(['sum', 'count']).reindex(years, fill_value=0)

    if mode == 'Percent':
        values = (counts['sum'] / counts['count']) * 100
        values = values.round(1)
        ylabel = 'Percentage of modded cars'
    else:
        values = counts['sum']
        ylabel = 'Modded cars'

    bars = px.bar(x=years, y=values, text=values,
                labels={'x':'Estimated year range', 'y':ylabel},
                title='Modded cars by year')

    bars.update_xaxes(type='category')

    if mode == 'Percent':
        bars.update_yaxes(range=[0, 100], ticksuffix='%')
        bars.update_traces(texttemplate='%{y:.1f}%')


    composition = pd.crosstab(data['Location'], data['Class']).reindex(index=locations, columns=classes, fill_value=0)
    if mode == 'Percent':
        composition = composition.div(composition.sum(axis=1).replace(0, float('nan')), axis=0) * 100
    location_chart = px.bar(composition, barmode='stack', title='Car class by location',
                            labels={'value': 'Percent of cars' if mode == 'Percent' else 'Cars', 'variable':'Class', 'Location':'Location'})
    if mode == 'Percent':
        location_chart.update_yaxes(range=[0,100], ticksuffix='%')
    return data, matrix, bars, location_chart

#For some reason I couldnt get the filtering to work with the sunburst so I honestly just gave up lol
overview = px.sunburst(cars, path=['Modified','Year_Range'], color='Modified', color_discrete_map={'Yes':'forestgreen','No':'darkblue'}, title='Full dataset: modifications by year')
