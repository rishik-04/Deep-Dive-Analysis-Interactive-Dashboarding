from dash import Dash, Input, Output, dcc, html
import plotly.express as px
import pandas as pd
app = Dash(__name__)
df = pd.read_csv('business_kpi_dataset.csv')
# Funnel chart
fig_funnel = px.funnel(
    df['FunnelStage'].value_counts().reset_index(),
    x='count',
    y='FunnelStage'
)

# Segment pie chart
fig_seg = px.pie(
    df,
    names='Segment',
    values='OrderValue',
    title='Revenue by Segment'
)
app.layout = html.Div([

    html.H1('Business KPI Dashboard'),

    html.Div([
        html.Div([
            html.H3('Conversion Rate'),
            html.P('67.5%')
        ]),

        html.Div([
            html.H3('Churn Rate'),
            html.P('25%')
        ]),

        html.Div([
            html.H3('Avg Order Value'),
            html.P('$342')
        ])

    ], style={'display':'flex','gap':'20px'}),

    dcc.Dropdown(
        id='chart-type',
        options=['Bar','Line','Scatter'],
        value='Bar'
    ),

    # Main interactive chart
    dcc.Graph(id='main-chart'),

    # Funnel chart
    dcc.Graph(figure=fig_funnel),

    # Pie chart
    dcc.Graph(figure=fig_seg)

])  
@app.callback(
    Output('main-chart', 'figure'),
    Input('chart-type', 'value')
)

def update_chart(chart_type):

    if chart_type == 'Bar':
        fig = px.bar(df, x='Segment', y='OrderValue')

    elif chart_type == 'Line':
        fig = px.line(df, x='Segment', y='OrderValue')

    else:
        fig = px.scatter(df, x='Segment', y='OrderValue')

    return fig
if __name__ == '__main__':
    app.run(debug=True)
    

