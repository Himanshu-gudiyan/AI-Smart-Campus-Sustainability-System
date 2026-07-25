import plotly.express as px


def pie_chart(data):

    fig = px.pie(
        values=data.values(),
        names=data.keys(),
        hole=0.5
    )

    fig.update_layout(
        height=350
    )

    return fig


def bar_chart(df, x, y, title):

    fig = px.bar(
        df,
        x=x,
        y=y,
        title=title
    )

    fig.update_layout(
        height=400
    )

    return fig


def line_chart(df, x, y, title):

    fig = px.line(
        df,
        x=x,
        y=y,
        title=title
    )

    fig.update_layout(
        height=400
    )

    return fig

import plotly.graph_objects as go


def sustainability_gauge(score):

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=score,

        title={"text": "Sustainability Score"},

        gauge={

            "axis": {"range": [0, 100]},

            "bar": {"color": "#16a34a"},

            "steps": [

                {"range": [0, 40], "color": "#fecaca"},
                {"range": [40, 70], "color": "#fde68a"},
                {"range": [70, 100], "color": "#bbf7d0"}

            ]

        }

    ))

    fig.update_layout(height=350)

    return fig
def electricity_distribution():

    data = {

        "Lighting": 25,

        "Cooling": 40,

        "Computers": 20,

        "Others": 15

    }

    return pie_chart(data)


import plotly.graph_objects as go


# =====================================================
# SUSTAINABILITY GAUGE
# =====================================================

def sustainability_gauge(score):

    fig = go.Figure(go.Indicator(

        mode = "gauge+number",

        value = score,

        title = {"text": "🌍 Campus Sustainability Score"},

        number = {"suffix": "%"},

        gauge = {

            "axis": {"range": [0, 100]},

            "bar": {"color": "#14B8A6"},

            "steps": [

                {"range": [0, 40], "color": "#7F1D1D"},

                {"range": [40, 70], "color": "#92400E"},

                {"range": [70, 100], "color": "#064E3B"}

            ],

            "threshold": {

                "line": {"color": "white", "width": 4},

                "value": score

            }

        }

    ))

    fig.update_layout(

        height=350,

        paper_bgcolor="rgba(0,0,0,0)",

        font_color="white"

    )

    return fig


# =====================================================
# RESOURCE DISTRIBUTION
# =====================================================

def resource_distribution(waste, electricity, water):

    fig = go.Figure(data=[go.Pie(

        labels=[

            "Waste AI",

            "Electricity AI",

            "Water AI"

        ],

        values=[waste, electricity, water],

        hole=.55,

        marker=dict(

            colors=[

                "#14B8A6",

                "#F59E0B",

                "#2563EB"

            ]

        )

    )])

    fig.update_layout(

        title="🥧 Resource Distribution",

        height=350,

        paper_bgcolor="rgba(0,0,0,0)",

        font_color="white",

        showlegend=True

    )

    return fig