import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

st.set_page_config(
    page_title="OncoVision AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    return pd.read_csv("data/global_cancer_patients_2015_2024.csv")


df = load_data()


@st.cache_data
def get_dashboard_data(df):

    cancer_counts = (
        df["Cancer_Type"]
        .value_counts()
        .reset_index()
    )
    cancer_counts.columns = ["Cancer Type", "Patients"]

    stage_counts = (
        df["Cancer_Stage"]
        .value_counts()
        .reset_index()
    )
    stage_counts.columns = ["Cancer Stage", "Patients"]

    country_counts = (
        df["Country_Region"]
        .value_counts()
        .head(10)
        .sort_values()
        .reset_index()
    )
    country_counts.columns = ["Country", "Patients"]

    survival_data = (
        df.groupby("Cancer_Type")["Survival_Years"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )
    survival_data.columns = ["Cancer Type", "Average Survival"]

    age_counts = (
        df["Age"]
        .value_counts()
        .sort_index()
        .reset_index()
    )
    age_counts.columns = ["Age", "Patients"]

    risk_data = pd.DataFrame({
        "Risk Factor": [
            "Smoking",
            "Alcohol Use",
            "Air Pollution",
            "Genetic Risk"
        ],
        "Average Level": [
            df["Smoking"].mean(),
            df["Alcohol_Use"].mean(),
            df["Air_Pollution"].mean(),
            df["Genetic_Risk"].mean()
        ]
    }).sort_values("Average Level")

    obesity_counts = (
        df["Obesity_Level"]
        .value_counts()
        .reset_index()
    )
    obesity_counts.columns = ["Obesity Level", "Patients"]

    return (
        cancer_counts,
        stage_counts,
        country_counts,
        survival_data,
        age_counts,
        risk_data,
        obesity_counts
    )


(
    cancer_counts,
    stage_counts,
    country_counts,
    survival_data,
    age_counts,
    risk_data,
    obesity_counts
) = get_dashboard_data(df)


@st.cache_resource
def load_model():
    return joblib.load("models/cancer_severity_model.pkl")


model = load_model()

st.markdown("""
<style>


[data-testid="stAppViewContainer"] {
    background-color: #F4F6F9;
}

[data-testid="stSidebar"] {
    background-color: #20384D;
}

[data-testid="stSidebar"] * {
    color: #F5F7FA;
}

.block-container {
    padding-top: 4rem;
    padding-left: 5rem;
    padding-right: 5rem;
}

.dashboard-title {
    font-size: 42px;
    font-weight: 700;
    color: #203040;
    margin-bottom: 5px;
}

.dashboard-subtitle {
    font-size: 18px;
    color: #64748B;
    margin-bottom: 25px;
}

.metric-card {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #E2E8F0;
    box-shadow: 0px 6px 18px rgba(15, 23, 42, 0.06);
}

.metric-label {
    font-size: 15px;
    color: #64748B;
}

.metric-value {
    font-size: 28px;
    font-weight: 700;
    color: #334155;
    margin-top: 8px;
}

.section-title {
    font-size: 25px;
    font-weight: 700;
    color: #203040;
    margin-top: 45px;
    margin-bottom: 5px;
}

.section-subtitle {
    font-size: 15px;
    color: #64748B;
    margin-bottom: 20px;
}

div[data-testid="stNumberInput"] label {
    color: #1E293B !important;
    font-size: 18px !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* Prediction Result */

.prediction-card {
    background-color: #F8FAFC;
    border: 1px solid #CBD5E1;
    border-radius: 16px;
    padding: 30px;
    text-align: center;
    margin-top: 10px;
}

.prediction-label {
    color: #334155 !important;
    font-size: 18px;
    font-weight: 600;
}

.prediction-value {
    color: #2563EB !important;
    font-size: 42px;
    font-weight: 700;
    margin: 12px 0;
}

.prediction-description {
    color: #64748B !important;
    font-size: 15px;
}
</style>
""", unsafe_allow_html=True)


with st.sidebar:

    st.title("🔬 OncoVision AI")

    st.caption("Cancer Intelligence Platform")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Analytics",
            "Risk Factors",
            "AI Prediction",
            "About"
        ]
    )


if page == "Overview":

    st.markdown(
        '<div class="dashboard-title">Cancer Intelligence Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">'
        'Explore global cancer patterns, risk factors, and AI-powered insights.'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Total Patients</div>
                <div class="metric-value">{len(df):,}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Average Age</div>
                <div class="metric-value">{df["Age"].mean():.1f} years</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Average Survival</div>
                <div class="metric-value">
                    {df["Survival_Years"].mean():.1f} years
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Average Treatment Cost</div>
                <div class="metric-value">
                    ${df["Treatment_Cost_USD"].mean():,.0f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    st.markdown(
        '<div class="section-title">Cancer Distribution Insights</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Explore the distribution of cancer types and stages across the dataset.'
        '</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns(2)


    with chart1:

        fig1 = px.bar(
            cancer_counts,
            x="Cancer Type",
            y="Patients",
            title="Cancer Type Distribution",
            color="Patients",
            color_continuous_scale="Blues"
        )

        fig1.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(
                color="#1E293B",
                size=14
            ),
            title_font=dict(
                color="#0F172A",
                size=20
            ),
            margin=dict(l=40, r=20, t=60, b=40),
            coloraxis_showscale=False
        )

        fig1.update_xaxes(
            title_font=dict(
                color="#1E293B",
                size=15
            ),
            tickfont=dict(
                color="#1E293B",
                size=13
            ),
            showgrid=False,
            linecolor="#64748B"
        )

        fig1.update_yaxes(
            title_font=dict(
                color="#1E293B",
                size=15
            ),
            tickfont=dict(
                color="#1E293B",
                size=13
            ),
            gridcolor="#CBD5E1",
            linecolor="#64748B"
        )

        st.plotly_chart(
            fig1,
            width="stretch"
        )


    with chart2:

        fig2 = px.pie(
            stage_counts,
            names="Cancer Stage",
            values="Patients",
            title="Cancer Stage Distribution",
            hole=0.55,
            color_discrete_sequence=[
                "#2563EB",
                "#38BDF8",
                "#0EA5E9",
                "#1E40AF",
                "#64748B"
            ]
        )

        fig2.update_traces(
            textfont=dict(
                color="#FFFFFF",
                size=14
            ),
            textinfo="percent+label"
        )

        fig2.update_layout(
            paper_bgcolor="white",
            font=dict(
                color="#1E293B",
                size=14
            ),
            title_font=dict(
                color="#0F172A",
                size=20
            ),
            margin=dict(l=20, r=20, t=60, b=20),
            legend=dict(
                font=dict(
                    color="#1E293B",
                    size=13
                )
            ),
            legend_title_font=dict(
                color="#1E293B"
            )
        )

        st.plotly_chart(
            fig2,
            width="stretch"
        )

    st.markdown(
        '<div class="section-title">Geographic & Survival Insights</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Explore patient distribution across countries and survival patterns by cancer type.'
        '</div>',
        unsafe_allow_html=True
    )

    chart3, chart4 = st.columns(2)

    with chart3:

        fig3 = px.bar(
            country_counts,
            x="Patients",
            y="Country",
            orientation="h",
            title="Top 10 Countries by Patients",
            color="Patients",
            color_continuous_scale="Blues"
        )

        fig3.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(
                color="#1E293B",
                size=14
            ),
            title_font=dict(
                color="#0F172A",
                size=20
            ),
            margin=dict(l=40, r=20, t=60, b=40),
            coloraxis_showscale=False
        )

        fig3.update_xaxes(
            title_font=dict(
                color="#1E293B",
                size=15
            ),
            tickfont=dict(
                color="#1E293B",
                size=13
            ),
            gridcolor="#CBD5E1",
            linecolor="#64748B"
        )

        fig3.update_yaxes(
            title_font=dict(
                color="#1E293B",
                size=15
            ),
            tickfont=dict(
                color="#1E293B",
                size=13
            ),
            showgrid=False,
            linecolor="#64748B"
        )

        st.plotly_chart(
            fig3,
            width="stretch"
        )

    with chart4:

        fig4 = px.bar(
            survival_data,
            x="Cancer Type",
            y="Average Survival",
            title="Average Survival by Cancer Type",
            color="Average Survival",
            color_continuous_scale="Teal"
        )

        fig4.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font=dict(
                color="#1E293B",
                size=14
            ),
            title_font=dict(
                color="#0F172A",
                size=20
            ),
            margin=dict(l=40, r=20, t=60, b=40),
            coloraxis_showscale=False
        )

        fig4.update_xaxes(
            title_font=dict(
                color="#1E293B",
                size=15
            ),
            tickfont=dict(
                color="#1E293B",
                size=13
            ),
            showgrid=False,
            linecolor="#64748B"
        )

        fig4.update_yaxes(
            title_font=dict(
                color="#1E293B",
                size=15
            ),
            tickfont=dict(
                color="#1E293B",
                size=13
            ),
            gridcolor="#CBD5E1",
            linecolor="#64748B"
        )

        st.plotly_chart(
            fig4,
            width="stretch"
        )
elif page == "Analytics":

    st.markdown(
        '<div class="dashboard-title">Analytics</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">'
        'Explore detailed patterns in patient age, survival, treatment, and cancer severity.'
        '</div>',
        unsafe_allow_html=True
    )

    age_fig = px.line(
        age_counts,
        x="Age",
        y="Patients",
        title="Patient Age Distribution",
        markers=True
    )

    age_fig.update_traces(
        line_color="#2563EB",
        line_width=3,
        marker=dict(size=6)
    )

    age_fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(
            color="#1E293B",
            size=14
        ),
        title_font=dict(
            color="#0F172A",
            size=20
        ),
        margin=dict(l=40, r=20, t=60, b=40),
        xaxis_title="Age",
        yaxis_title="Number of Patients"
    )

    age_fig.update_xaxes(
        tickfont=dict(
            color="#1E293B",
            size=13
        ),
        title_font=dict(
            color="#1E293B",
            size=15
        ),
        linecolor="#64748B",
        showgrid=False
    )

    age_fig.update_yaxes(
        tickfont=dict(
            color="#1E293B",
            size=13
        ),
        title_font=dict(
            color="#1E293B",
            size=15
        ),
        gridcolor="#CBD5E1",
        linecolor="#64748B"
    )

    st.plotly_chart(
        age_fig,
        width="stretch"
    )

    st.markdown(
        '<div class="section-title">Treatment & Survival Analysis</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Compare survival patterns across different cancer types.'
        '</div>',
        unsafe_allow_html=True
    )

    survival_fig = px.box(
        df,
        x="Cancer_Type",
        y="Survival_Years",
        color="Cancer_Type",
        title="Survival Years by Cancer Type",
        labels={
            "Cancer_Type": "Cancer Type",
            "Survival_Years": "Survival Years"
        },
        color_discrete_sequence=[
            "#2563EB",
            "#38BDF8",
            "#0EA5E9",
            "#1E40AF",
            "#0891B2"
        ]
    )

    survival_fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(
            color="#1E293B",
            size=14
        ),
        title_font=dict(
            color="#0F172A",
            size=20
        ),
        margin=dict(l=40, r=20, t=60, b=40),
        showlegend=False
    )

    survival_fig.update_xaxes(
        tickfont=dict(
            color="#1E293B",
            size=13
        ),
        title_font=dict(
            color="#1E293B",
            size=15
        ),
        linecolor="#64748B",
        showgrid=False
    )

    survival_fig.update_yaxes(
        tickfont=dict(
            color="#1E293B",
            size=13
        ),
        title_font=dict(
            color="#1E293B",
            size=15
        ),
        gridcolor="#CBD5E1",
        linecolor="#64748B"
    )

    st.plotly_chart(
        survival_fig,
        width="stretch"
    )


elif page == "Risk Factors":

    st.markdown(
        '<div class="dashboard-title">Risk Factor Analysis</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">'
        'Explore lifestyle, environmental, and genetic factors across the patient population.'
        '</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Average Smoking Level</div>
                <div class="metric-value">
                    {df["Smoking"].mean():.1f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Average Alcohol Use</div>
                <div class="metric-value">
                    {df["Alcohol_Use"].mean():.1f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Average Genetic Risk</div>
                <div class="metric-value">
                    {df["Genetic_Risk"].mean():.1f}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        '<div class="section-title">Average Risk Factor Levels</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Compare the average levels of major lifestyle, environmental, and genetic risk factors.'
        '</div>',
        unsafe_allow_html=True
    )

    risk_data = pd.DataFrame({
        "Risk Factor": [
            "Smoking",
            "Alcohol Use",
            "Air Pollution",
            "Genetic Risk"
        ],
        "Average Level": [
            df["Smoking"].mean(),
            df["Alcohol_Use"].mean(),
            df["Air_Pollution"].mean(),
            df["Genetic_Risk"].mean()
        ]
    })

    risk_data = risk_data.sort_values(
        "Average Level"
    )

    risk_fig = px.bar(
        risk_data,
        x="Average Level",
        y="Risk Factor",
        orientation="h",
        title="Average Risk Factor Levels",
        text="Average Level",
        color="Average Level",
        color_continuous_scale="Blues"
    )

    risk_fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )

    risk_fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_color="#334155",
        title_font_color="#203040",
        margin=dict(l=10, r=40, t=60, b=20),
        coloraxis_showscale=False
    )

    risk_fig.update_xaxes(
        tickfont=dict(color="#64748B", size=12),
        title_font=dict(color="#475569", size=14)
    )

    risk_fig.update_yaxes(
        tickfont=dict(color="#475569", size=13),
        title_font=dict(color="#475569", size=14)
    )

    st.plotly_chart(
        risk_fig,
        width="stretch"
    )

    st.markdown(
        '<div class="section-title">Obesity Level Distribution</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Explore the distribution of obesity levels across the patient population.'
        '</div>',
        unsafe_allow_html=True
    )

    obesity_counts = (
        df["Obesity_Level"]
        .value_counts()
        .reset_index()
    )

    obesity_counts.columns = ["Obesity Level", "Patients"]

    obesity_fig = px.pie(
        obesity_counts,
        names="Obesity Level",
        values="Patients",
        title="Patient Distribution by Obesity Level",
        hole=0.55,
        color_discrete_sequence=[
            "#2563EB",
            "#38BDF8",
            "#0EA5E9",
            "#1E40AF"
        ]
    )

    obesity_fig.update_layout(
        paper_bgcolor="white",
        font_color="#334155",
        title_font_color="#203040",
        margin=dict(l=10, r=10, t=60, b=20),
        legend_title_text=""
    )

    obesity_fig.update_traces(
        textinfo="percent+label"
    )

    st.plotly_chart(
        obesity_fig,
        width="stretch"
    )

elif page == "AI Prediction":

    st.markdown(
        '<div class="dashboard-title">AI Prediction</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">'
        'Enter patient risk-factor values to generate an AI-powered cancer severity prediction.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        '<div class="section-title">🔬 Patient Risk Data</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Use values from 0 to 10. The guide below helps you understand the risk ranges.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        """
<div style="
background-color: #DBEAFE;
border: 1px solid #BFDBFE;
border-radius: 10px;
padding: 16px 20px;
margin-bottom: 25px;
color: #1E3A5F;
font-size: 16px;
font-weight: 600;
">
🟢 Low: 0–3 &nbsp;&nbsp;&nbsp;
🟡 Moderate: 4–6 &nbsp;&nbsp;&nbsp;
🔴 High: 7–10
</div>
""",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            '<div style="color:#1E293B; font-size:17px; font-weight:600; margin-bottom:6px;">🧬 Genetic Risk</div>',
            unsafe_allow_html=True
        )

        genetic_risk = st.number_input(
            "Genetic Risk",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.1,
            key="genetic_risk_input",
            label_visibility="collapsed"
        )

        st.write("")

        st.markdown(
            '<div style="color:#1E293B; font-size:17px; font-weight:600; margin-bottom:6px;">🍷 Alcohol Use</div>',
            unsafe_allow_html=True
        )

        alcohol_use = st.number_input(
            "Alcohol Use",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.1,
            key="alcohol_use_input",
            label_visibility="collapsed"
        )

        st.write("")

        st.markdown(
            '<div style="color:#1E293B; font-size:17px; font-weight:600; margin-bottom:6px;">⚖️ Obesity Level</div>',
            unsafe_allow_html=True
        )

        obesity_level = st.number_input(
            "Obesity Level",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.1,
            key="obesity_level_input",
            label_visibility="collapsed"
        )

    with col2:

        st.markdown(
            '<div style="color:#1E293B; font-size:17px; font-weight:600; margin-bottom:6px;">🌫️ Air Pollution Exposure</div>',
            unsafe_allow_html=True
        )

        air_pollution = st.number_input(
            "Air Pollution",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.1,
            key="air_pollution_input",
            label_visibility="collapsed"
        )

        st.write("")

        st.markdown(
            '<div style="color:#1E293B; font-size:17px; font-weight:600; margin-bottom:6px;">🚬 Smoking Level</div>',
            unsafe_allow_html=True
        )

        smoking = st.number_input(
            "Smoking Level",
            min_value=0.0,
            max_value=10.0,
            value=5.0,
            step=0.1,
            key="smoking_input",
            label_visibility="collapsed"
        )

    st.write("")
    st.write("")

    predict_button = st.button(
        "🔬 Generate AI Prediction",
        width="stretch",
        key="generate_prediction"
    )

    if predict_button:

        input_data = pd.DataFrame(
            [[
                genetic_risk,
                air_pollution,
                alcohol_use,
                smoking,
                obesity_level
            ]],
            columns=[
                "Genetic_Risk",
                "Air_Pollution",
                "Alcohol_Use",
                "Smoking",
                "Obesity_Level"
            ]
        )

        prediction = model.predict(input_data)[0]

        prediction = max(0, min(10, prediction))

        if prediction <= 3:

            severity_level = "🟢 Low Predicted Severity"
            severity_color = "#16A34A"

            guidance_title = "Your Risk Profile Appears Relatively Low"

            guidance_text = (
                "The entered risk-factor values resulted in a low predicted "
                "severity score. Continue maintaining healthy lifestyle habits "
                "and monitor your overall health."
            )

            precautions = [
                "Maintain a balanced and nutritious diet.",
                "Stay physically active regularly.",
                "Avoid smoking and tobacco exposure.",
                "Limit alcohol consumption.",
                "Maintain a healthy body weight.",
                "Attend regular health check-ups when appropriate."
            ]

        elif prediction <= 6:

            severity_level = "🟡 Moderate Predicted Severity"
            severity_color = "#D97706"

            guidance_title = "Consider Improving Some Lifestyle Factors"

            guidance_text = (
                "The entered risk-factor values resulted in a moderate predicted "
                "severity score. Some lifestyle or environmental factors may "
                "benefit from additional attention."
            )

            precautions = [
                "Consider reducing smoking exposure.",
                "Limit alcohol consumption.",
                "Maintain a healthy body weight.",
                "Exercise regularly.",
                "Follow a balanced and nutritious diet.",
                "Reduce exposure to air pollution where possible.",
                "Discuss personal health concerns with a qualified healthcare professional."
            ]

        else:

            severity_level = "🔴 High Predicted Severity"
            severity_color = "#DC2626"

            guidance_title = "Several Risk Factors May Need Attention"

            guidance_text = (
                "The entered risk-factor values resulted in a high predicted "
                "severity score. Multiple lifestyle or environmental risk factors "
                "may require attention."
            )

            precautions = [
                "Consider stopping or reducing smoking.",
                "Reduce alcohol consumption.",
                "Maintain a healthy body weight.",
                "Follow a balanced and nutritious diet.",
                "Stay physically active according to your health condition.",
                "Reduce exposure to air pollution where possible.",
                "Consider discussing your health concerns with a qualified healthcare professional."
            ]

        st.write("")
        st.write("")

        st.markdown(
            '<div class="section-title">Prediction Result</div>',
            unsafe_allow_html=True
        )

        st.markdown(
f"""<div style="background-color:#243244;border-radius:16px;padding:35px;text-align:center;margin-bottom:40px;">

<div style="color:#E2E8F0;font-size:18px;margin-bottom:15px;">
Predicted Cancer Severity Score
</div>

<div style="color:#FFFFFF;font-size:48px;font-weight:700;margin-bottom:12px;">
{prediction:.2f} / 10
</div>

<div style="color:{severity_color};font-size:20px;font-weight:600;">
{severity_level}
</div>

</div>""",
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-title">Personalized Health Guidance</div>',
            unsafe_allow_html=True
        )

        st.markdown(
f"""<div style="background-color:#FFFFFF;border:1px solid #CBD5E1;border-radius:14px;padding:28px;margin-bottom:25px;">

<div style="color:#1E293B;font-size:21px;font-weight:700;margin-bottom:10px;">
{guidance_title}
</div>

<div style="color:#334155;font-size:16px;line-height:1.7;">
{guidance_text}
</div>

</div>""",
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-title">Suggested Precautions</div>',
            unsafe_allow_html=True
        )

        for precaution in precautions:

            st.markdown(
f"""<div style="background-color:#FFFFFF;border:1px solid #CBD5E1;border-radius:10px;padding:14px 18px;margin-bottom:10px;color:#334155;font-size:16px;">
✓ {precaution}
</div>""",
                unsafe_allow_html=True
            )

        st.write("")

        st.markdown(
"""<div style="background-color:#EFF6FF;border-left:4px solid #2563EB;border-radius:8px;padding:18px;color:#1E3A5F;font-size:15px;line-height:1.6;margin-top:25px;">
<b>Important Note:</b> This AI prediction is based on the dataset and trained machine learning model. It is intended for educational and informational purposes only and does not diagnose cancer or replace professional medical advice.
</div>""",
            unsafe_allow_html=True
        )

                    
elif page == "About":

    st.markdown(
        '<div class="dashboard-title">About OncoVision AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="dashboard-subtitle">'
        'An AI-powered cancer intelligence platform designed to transform complex cancer data into meaningful insights through analytics, visualization, risk-factor analysis, and machine learning.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        '<div class="section-title">🧬 About OncoVision AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="metric-card" style="padding:25px;">
            <div style="font-size:17px; line-height:1.8; color:#334155;">
                OncoVision AI is an AI-powered cancer intelligence platform that transforms cancer data into meaningful insights through data analytics, interactive visualizations, risk-factor analysis, and machine learning-based severity prediction.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        '<div class="section-title">🎯 Our Mission</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'Our mission is to make complex cancer data easier to understand and explore.'
        '</div>',
        unsafe_allow_html=True
    )

    mission_col1, mission_col2 = st.columns(2)

    with mission_col1:

        st.markdown(
            """
            <div class="metric-card" style="padding:22px;">
                <div style="font-size:18px; font-weight:600; color:#1E293B;">
                    📊 Data Analytics
                </div>
                <div style="margin-top:8px; color:#475569;">
                    Transform complex patient and cancer data into understandable insights.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            """
            <div class="metric-card" style="padding:22px;">
                <div style="font-size:18px; font-weight:600; color:#1E293B;">
                    🤖 Machine Learning
                </div>
                <div style="margin-top:8px; color:#475569;">
                    Use machine learning to generate data-driven severity predictions.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with mission_col2:

        st.markdown(
            """
            <div class="metric-card" style="padding:22px;">
                <div style="font-size:18px; font-weight:600; color:#1E293B;">
                    🔍 Risk Factor Analysis
                </div>
                <div style="margin-top:8px; color:#475569;">
                    Explore lifestyle, environmental, and genetic risk factors.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            """
            <div class="metric-card" style="padding:22px;">
                <div style="font-size:18px; font-weight:600; color:#1E293B;">
                    💡 AI-Powered Insights
                </div>
                <div style="margin-top:8px; color:#475569;">
                    Present predictions and insights in a clear and understandable way.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    st.markdown(
        '<div class="section-title">⚙️ Platform Features</div>',
        unsafe_allow_html=True
    )

    feature1, feature2, feature3, feature4 = st.columns(4)

    with feature1:

        st.markdown(
            """
            <div class="metric-card" style="padding:20px; text-align:center;">
                <div style="font-size:30px;">📊</div>
                <div style="font-size:16px; font-weight:600; color:#1E293B; margin-top:8px;">
                    Interactive Analytics
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with feature2:

        st.markdown(
            """
            <div class="metric-card" style="padding:20px; text-align:center;">
                <div style="font-size:30px;">⚠️</div>
                <div style="font-size:16px; font-weight:600; color:#1E293B; margin-top:8px;">
                    Risk Factor Analysis
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with feature3:

        st.markdown(
            """
            <div class="metric-card" style="padding:20px; text-align:center;">
                <div style="font-size:30px;">🤖</div>
                <div style="font-size:16px; font-weight:600; color:#1E293B; margin-top:8px;">
                    AI Severity Prediction
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with feature4:

        st.markdown(
            """
            <div class="metric-card" style="padding:20px; text-align:center;">
                <div style="font-size:30px;">💡</div>
                <div style="font-size:16px; font-weight:600; color:#1E293B; margin-top:8px;">
                    Personalized Guidance
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    st.markdown(
        '<div class="section-title">🔬 How It Works</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="metric-card" style="padding:28px; text-align:center;">
            <div style="font-size:18px; font-weight:600; color:#2563EB; line-height:2;">
                Cancer Dataset
                &nbsp; → &nbsp;
                Data Analysis
                &nbsp; → &nbsp;
                Risk Factor Analysis
                &nbsp; → &nbsp;
                Machine Learning Model
                &nbsp; → &nbsp;
                Severity Prediction
                &nbsp; → &nbsp;
                Personalized Guidance
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    st.markdown(
        '<div class="section-title">💻 Technologies Used</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">'
        'The technologies used to build the data analysis, machine learning, visualization, and web application components of OncoVision AI.'
        '</div>',
        unsafe_allow_html=True
    )

    tech_col1, tech_col2 = st.columns(2)

    with tech_col1:

        st.markdown(
            """
            <div class="metric-card" style="padding:25px;">
                <div style="font-size:20px; font-weight:700; color:#1E293B;">
                    🐍 Python, Pandas & NumPy
                </div>
                <div style="margin-top:12px; color:#475569; line-height:1.7;">
                    These technologies form the foundation of the project's data workflow.
                    Python is used for application development and machine learning integration,
                    while Pandas and NumPy handle data processing, analysis, and numerical operations.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            """
            <div class="metric-card" style="padding:25px;">
                <div style="font-size:20px; font-weight:700; color:#1E293B;">
                    📊 Plotly
                </div>
                <div style="margin-top:12px; color:#475569; line-height:1.7;">
                    Plotly is used to create interactive visualizations throughout the platform,
                    including cancer distributions, patient trends, survival analysis,
                    treatment insights, and risk-factor analysis.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            """
            <div class="metric-card" style="padding:25px;">
                <div style="font-size:20px; font-weight:700; color:#1E293B;">
                    🎨 HTML & CSS
                </div>
                <div style="margin-top:12px; color:#475569; line-height:1.7;">
                    HTML and CSS are used to customize the application's user interface
                    and visual design, including structured sections, dashboard cards,
                    typography, colors, spacing, borders, and prediction and guidance components.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with tech_col2:

        st.markdown(
            """
            <div class="metric-card" style="padding:25px;">
                <div style="font-size:20px; font-weight:700; color:#1E293B;">
                    🤖 Scikit-learn & Gradient Boosting
                </div>
                <div style="margin-top:12px; color:#475569; line-height:1.7;">
                    Scikit-learn is used to develop and integrate the machine learning workflow.
                    The Gradient Boosting Regressor model generates the cancer severity prediction
                    using genetic risk, air pollution, alcohol use, smoking, and obesity level.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            """
            <div class="metric-card" style="padding:25px;">
                <div style="font-size:20px; font-weight:700; color:#1E293B;">
                    🌐 Streamlit
                </div>
                <div style="margin-top:12px; color:#475569; line-height:1.7;">
                    Streamlit powers the interactive web application, including page navigation,
                    dashboards, user inputs, visualizations, and the AI prediction interface.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            """
            <div class="metric-card" style="padding:25px;">
                <div style="font-size:20px; font-weight:700; color:#1E293B;">
                    🛠️ Development Tools
                </div>
                <div style="margin-top:12px; color:#475569; line-height:1.7;">
                    Jupyter Notebook was used for data exploration, analysis, and machine learning experimentation.
                    VS Code was used for application development, while Git and GitHub support version control
                    and project management. A Python virtual environment (venv) manages project dependencies.
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    st.markdown(
        '<div class="section-title">⚠️ Important Disclaimer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div style="
            background-color:#EFF6FF;
            border-left:4px solid #2563EB;
            border-radius:10px;
            padding:22px;
            color:#1E3A5F;
            font-size:16px;
            line-height:1.7;
        ">
            <b>Educational & Informational Purpose:</b>
            OncoVision AI is an educational and analytical project. The predictions generated by
            the platform are based on the available dataset and trained machine learning model and
            should not be considered a medical diagnosis or a replacement for professional healthcare advice.
        </div>
        """,
        unsafe_allow_html=True
    )