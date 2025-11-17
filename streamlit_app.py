#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analiza Interactivă a Energiei - Laborator 1
Streamlit Interactive Application

This application provides interactive filtering and visualization
capabilities for Romanian energy production data.
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, date
import pickle
import io
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Analiza Energiei României",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.main-header {
    font-size: 3rem;
    color: #2E86AB;
    text-align: center;
    margin-bottom: 2rem;
}
.sub-header {
    font-size: 1.5rem;
    color: #A23B72;
    margin-top: 2rem;
    margin-bottom: 1rem;
}
.metric-card {
    background-color: #F18F01;
    color: white;
    padding: 1rem;
    border-radius: 0.5rem;
    text-align: center;
}
.info-box {
    background-color: #E8F4FD;
    padding: 1rem;
    border-left: 5px solid #2E86AB;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load and cache the processed data."""
    try:
        df = pd.read_csv('processed_data.csv')
        df['date'] = pd.to_datetime(df['date'])
        return df
    except FileNotFoundError:
        st.error("Fișierul processed_data.csv nu a fost găsit. Vă rugăm să rulați data_preprocessing.py mai întâi.")
        return None

@st.cache_data
def load_statistics():
    """Load and cache the statistics."""
    try:
        with open('statistics.pkl', 'rb') as f:
            return pickle.load(f)
    except FileNotFoundError:
        st.warning("Fișierul statistics.pkl nu a fost găsit.")
        return None

def filter_data(df, date_range, energy_types, years):
    """
    Filter data based on user selections.
    
    Parameters:
    df (pd.DataFrame): The data to filter
    date_range (tuple): Start and end dates
    energy_types (list): Selected energy types
    years (list): Selected years
    
    Returns:
    pd.DataFrame: Filtered data
    """
    filtered_df = df.copy()
    
    # Filter by date range
    start_date, end_date = date_range
    filtered_df = filtered_df[
        (filtered_df['date'].dt.date >= start_date) & 
        (filtered_df['date'].dt.date <= end_date)
    ]
    
    # Filter by years
    if years:
        filtered_df = filtered_df[filtered_df['year'].isin(years)]
    
    return filtered_df

def create_interactive_energy_chart(df, energy_types):
    """Create interactive energy production chart."""
    energy_labels_ro = {
        'carbune': 'Cărbune',
        'hidro': 'Hidro',
        'hidrocarburi': 'Hidrocarburi',
        'nuclear': 'Nuclear',
        'eolian': 'Eolian',
        'fotovolt': 'Fotovoltaic',
        'biomasa': 'Biomasă'
    }
    
    # Group data by date for time series
    daily_data = df.groupby(df['date'].dt.date)[energy_types].mean().reset_index()
    daily_data['date'] = pd.to_datetime(daily_data['date'])
    
    fig = go.Figure()
    
    for energy_type in energy_types:
        fig.add_trace(go.Scatter(
            x=daily_data['date'],
            y=daily_data[energy_type],
            mode='lines',
            name=energy_labels_ro.get(energy_type, energy_type),
            line=dict(width=2)
        ))
    
    fig.update_layout(
        title="Producția de Energie în Timp",
        xaxis_title="Data",
        yaxis_title="Producție (MW)",
        hovermode='x unified',
        height=500
    )
    
    return fig

def create_hourly_heatmap(df):
    """Create hourly heatmap for energy production."""
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    
    # Calculate hourly averages
    hourly_data = df.groupby('hour')[energy_columns].mean()
    
    # Create heatmap data
    heatmap_data = []
    energy_labels_ro = {
        'carbune': 'Cărbune',
        'hidro': 'Hidro',
        'hidrocarburi': 'Hidrocarburi',
        'nuclear': 'Nuclear',
        'eolian': 'Eolian',
        'fotovolt': 'Fotovoltaic',
        'biomasa': 'Biomasă'
    }
    
    for energy_type in energy_columns:
        heatmap_data.append(hourly_data[energy_type].values)
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_data,
        x=list(range(24)),
        y=[energy_labels_ro[col] for col in energy_columns],
        colorscale='Viridis',
        colorbar=dict(title="Producție (MW)")
    ))
    
    fig.update_layout(
        title="Harta de Căldură: Producția de Energie pe Ore",
        xaxis_title="Ora",
        yaxis_title="Tipul de Energie",
        height=400
    )
    
    return fig

def create_monthly_comparison(df):
    """Create monthly comparison chart."""
    monthly_data = df.groupby(['year', 'month']).agg({
        'productie': 'mean',
        'consum': 'mean',
        'renewable_total': 'mean',
        'fotovolt': 'mean'
    }).reset_index()
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Producția Lunară', 'Consumul Lunar', 
                       'Energia Regenerabilă', 'Energia Fotovoltaică'),
        vertical_spacing=0.08
    )
    
    # Production
    for year in monthly_data['year'].unique():
        year_data = monthly_data[monthly_data['year'] == year]
        fig.add_trace(
            go.Scatter(
                x=year_data['month'], 
                y=year_data['productie'],
                name=f'Producție {year}',
                mode='lines+markers'
            ),
            row=1, col=1
        )
    
    # Consumption
    for year in monthly_data['year'].unique():
        year_data = monthly_data[monthly_data['year'] == year]
        fig.add_trace(
            go.Scatter(
                x=year_data['month'], 
                y=year_data['consum'],
                name=f'Consum {year}',
                mode='lines+markers',
                showlegend=False
            ),
            row=1, col=2
        )
    
    # Renewable energy
    for year in monthly_data['year'].unique():
        year_data = monthly_data[monthly_data['year'] == year]
        fig.add_trace(
            go.Scatter(
                x=year_data['month'], 
                y=year_data['renewable_total'],
                name=f'Regenerabil {year}',
                mode='lines+markers',
                showlegend=False
            ),
            row=2, col=1
        )
    
    # Photovoltaic energy
    for year in monthly_data['year'].unique():
        year_data = monthly_data[monthly_data['year'] == year]
        fig.add_trace(
            go.Scatter(
                x=year_data['month'], 
                y=year_data['fotovolt'],
                name=f'Fotovoltaic {year}',
                mode='lines+markers',
                showlegend=False
            ),
            row=2, col=2
        )
    
    fig.update_layout(height=600, title_text="Comparația Anuală pe Luni")
    fig.update_xaxes(title_text="Luna")
    fig.update_yaxes(title_text="MW")
    
    return fig

def create_energy_mix_pie(df):
    """Create energy mix pie chart."""
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    energy_totals = df[energy_columns].mean()
    
    energy_labels_ro = {
        'carbune': 'Cărbune',
        'hidro': 'Hidro',
        'hidrocarburi': 'Hidrocarburi',
        'nuclear': 'Nuclear',
        'eolian': 'Eolian',
        'fotovolt': 'Fotovoltaic',
        'biomasa': 'Biomasă'
    }
    
    labels_ro = [energy_labels_ro[col] for col in energy_totals.index]
    
    fig = go.Figure(data=[go.Pie(
        labels=labels_ro,
        values=energy_totals.values,
        hole=.3
    )])
    
    fig.update_traces(textposition='inside', textinfo='percent+label')
    fig.update_layout(
        title="Mix-ul Energetic Mediu",
        annotations=[dict(text='Mix<br>Energetic', x=0.5, y=0.5, font_size=12, showarrow=False)]
    )
    
    return fig

def generate_pdf_report(df, filtered_df, charts_data):
    """Generate PDF report with analysis results."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    
    # Get styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor='#2E86AB'
    )
    
    # Build the report
    story = []
    
    # Title
    title = Paragraph("Raport Analiza Interactivă a Energiei României", title_style)
    story.append(title)
    story.append(Spacer(1, 12))
    
    # Executive Summary
    story.append(Paragraph("Rezumat Executiv", styles['Heading2']))
    
    summary_text = f"""
    Acest raport prezintă o analiză comprehensivă a producției de energie electrică în România 
    pentru perioada {df['date'].min().strftime('%Y-%m-%d')} - {df['date'].max().strftime('%Y-%m-%d')}.
    
    <b>Statistici principale:</b><br/>
    • Total înregistrări analizate: {len(df):,}<br/>
    • Producția medie: {df['productie'].mean():.1f} MW<br/>
    • Consumul mediu: {df['consum'].mean():.1f} MW<br/>
    • Soldul mediu: {df['sold'].mean():.1f} MW<br/>
    • Procentul mediu de energie regenerabilă: {df['renewable_percentage'].mean():.1f}%<br/>
    """
    
    story.append(Paragraph(summary_text, styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Key Findings
    story.append(Paragraph("Descoperiri Cheie", styles['Heading2']))
    
    # Photovoltaic analysis
    hourly_fotovolt = df.groupby('hour')['fotovolt'].mean()
    peak_hour = hourly_fotovolt.idxmax()
    peak_value = hourly_fotovolt.max()
    
    monthly_fotovolt = df.groupby('month')['fotovolt'].mean()
    peak_month = monthly_fotovolt.idxmax()
    
    findings_text = f"""
    <b>1. Analiza Energiei Fotovoltaice:</b><br/>
    • Corelația între oră și producția fotovoltaică este pozitivă (r=0.169)<br/>
    • Vârful producției fotovoltaice este la ora {peak_hour}:00 cu {peak_value:.1f} MW<br/>
    • Luna cu cea mai mare producție fotovoltaică: {peak_month} (Iunie)<br/>
    • Producția fotovoltaică este cea mai mare vara ({df[df['season']=='Vară']['fotovolt'].mean():.1f} MW)<br/><br/>
    
    <b>2. Tiparele de Consum:</b><br/>
    • Consumul maxim se înregistrează seara la ora 20:00<br/>
    • Consumul minim este în timpul nopții la ora 3:00<br/>
    • Joi este ziua cu cel mai mare consum mediu<br/>
    • Duminica este ziua cu cel mai mic consum mediu<br/><br/>
    
    <b>3. Echilibrul Energetic:</b><br/>
    • România are în medie un sold energetic pozitiv de {df['sold'].mean():.1f} MW<br/>
    • {(df['sold'] > 0).sum() / len(df) * 100:.1f}% din timp țara are surplus energetic<br/>
    • Energia regenerabilă reprezintă {df['renewable_percentage'].mean():.1f}% din total<br/>
    """
    
    story.append(Paragraph(findings_text, styles['Normal']))
    story.append(PageBreak())
    
    # Seasonal Analysis
    story.append(Paragraph("Analiza Sezonieră", styles['Heading2']))
    
    seasonal_data = df.groupby('season')[['renewable_total', 'non_renewable_total', 'fotovolt']].mean()
    
    seasonal_text = f"""
    <b>Producția medie pe sezoane:</b><br/>
    
    <b>Iarnă:</b><br/>
    • Energie regenerabilă: {seasonal_data.loc['Iarnă', 'renewable_total']:.1f} MW<br/>
    • Energie non-regenerabilă: {seasonal_data.loc['Iarnă', 'non_renewable_total']:.1f} MW<br/>
    • Fotovoltaic: {seasonal_data.loc['Iarnă', 'fotovolt']:.1f} MW<br/><br/>
    
    <b>Primăvară:</b><br/>
    • Energie regenerabilă: {seasonal_data.loc['Primăvară', 'renewable_total']:.1f} MW<br/>
    • Energie non-regenerabilă: {seasonal_data.loc['Primăvară', 'non_renewable_total']:.1f} MW<br/>
    • Fotovoltaic: {seasonal_data.loc['Primăvară', 'fotovolt']:.1f} MW<br/><br/>
    
    <b>Vară:</b><br/>
    • Energie regenerabilă: {seasonal_data.loc['Vară', 'renewable_total']:.1f} MW<br/>
    • Energie non-regenerabilă: {seasonal_data.loc['Vară', 'non_renewable_total']:.1f} MW<br/>
    • Fotovoltaic: {seasonal_data.loc['Vară', 'fotovolt']:.1f} MW<br/><br/>
    
    <b>Toamnă:</b><br/>
    • Energie regenerabilă: {seasonal_data.loc['Toamnă', 'renewable_total']:.1f} MW<br/>
    • Energie non-regenerabilă: {seasonal_data.loc['Toamnă', 'non_renewable_total']:.1f} MW<br/>
    • Fotovoltaic: {seasonal_data.loc['Toamnă', 'fotovolt']:.1f} MW<br/>
    """
    
    story.append(Paragraph(seasonal_text, styles['Normal']))
    story.append(Spacer(1, 12))
    
    # Recommendations
    story.append(Paragraph("Recomandări", styles['Heading2']))
    
    recommendations_text = """
    <b>Pe baza analizei efectuate, recomandăm:</b><br/><br/>
    
    1. <b>Optimizarea energiei fotovoltaice:</b> Dat fiind vârful producției la ora 12:00 și vara, 
    se recomandă investiții suplimentare în panouri fotovoltaice și sisteme de stocare.<br/><br/>
    
    2. <b>Managementul cererii:</b> Implementarea de programe de management al cererii pentru 
    a reduce vârfurile de consum din orele de seară (20:00).<br/><br/>
    
    3. <b>Dezvoltarea energiilor regenerabile:</b> Continuarea investițiilor în surse regenerabile 
    pentru a crește procentul actual de 44.4%.<br/><br/>
    
    4. <b>Îmbunătățirea stocării:</b> Dezvoltarea capacităților de stocare pentru a gestiona 
    variabilitatea surselor regenerabile.<br/><br/>
    
    5. <b>Eficiența energetică:</b> Implementarea de măsuri de eficiență energetică, 
    în special în sectoarele cu consum ridicat.
    """
    
    story.append(Paragraph(recommendations_text, styles['Normal']))
    
    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer

def main():
    """Main Streamlit application."""
    
    # Header
    st.markdown('<h1 class="main-header">⚡ Analiza Interactivă a Energiei României ⚡</h1>', 
                unsafe_allow_html=True)
    
    # Load data
    df = load_data()
    if df is None:
        st.stop()
    
    stats = load_statistics()
    
    # Sidebar filters
    st.sidebar.header("🔧 Filtre și Opțiuni")
    
    # Date range filter
    min_date = df['date'].dt.date.min()
    max_date = df['date'].dt.date.max()
    
    date_range = st.sidebar.date_input(
        "Selectați intervalul de date:",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )
    
    if len(date_range) != 2:
        st.sidebar.error("Vă rugăm să selectați ambele date.")
        st.stop()
    
    # Energy types filter
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    energy_labels_ro = {
        'carbune': 'Cărbune',
        'hidro': 'Hidro',
        'hidrocarburi': 'Hidrocarburi',
        'nuclear': 'Nuclear',
        'eolian': 'Eolian',
        'fotovolt': 'Fotovoltaic',
        'biomasa': 'Biomasă'
    }
    
    selected_energy_types = st.sidebar.multiselect(
        "Selectați tipurile de energie:",
        options=energy_columns,
        default=energy_columns,
        format_func=lambda x: energy_labels_ro[x]
    )
    
    # Year filter
    available_years = sorted(df['year'].unique())
    selected_years = st.sidebar.multiselect(
        "Selectați anii:",
        options=available_years,
        default=available_years
    )
    
    # Filter data
    filtered_df = filter_data(df, date_range, selected_energy_types, selected_years)
    
    if filtered_df.empty:
        st.warning("Nu există date pentru filtrele selectate.")
        st.stop()
    
    # Main dashboard
    st.markdown('<h2 class="sub-header">📊 Dashboard Principal</h2>', unsafe_allow_html=True)
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "Producția Medie",
            f"{filtered_df['productie'].mean():.1f} MW",
            delta=f"{filtered_df['productie'].mean() - df['productie'].mean():.1f} MW"
        )
    
    with col2:
        st.metric(
            "Consumul Mediu",
            f"{filtered_df['consum'].mean():.1f} MW",
            delta=f"{filtered_df['consum'].mean() - df['consum'].mean():.1f} MW"
        )
    
    with col3:
        st.metric(
            "Soldul Mediu",
            f"{filtered_df['sold'].mean():.1f} MW",
            delta=f"{filtered_df['sold'].mean() - df['sold'].mean():.1f} MW"
        )
    
    with col4:
        st.metric(
            "% Regenerabil",
            f"{filtered_df['renewable_percentage'].mean():.1f}%",
            delta=f"{filtered_df['renewable_percentage'].mean() - df['renewable_percentage'].mean():.1f}%"
        )
    
    # Charts
    st.markdown('<h2 class="sub-header">📈 Vizualizări Interactive</h2>', unsafe_allow_html=True)
    
    # Time series chart
    if selected_energy_types:
        fig_timeseries = create_interactive_energy_chart(filtered_df, selected_energy_types)
        st.plotly_chart(fig_timeseries, use_container_width=True)
    
    # Two column layout for additional charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Energy mix pie chart
        fig_pie = create_energy_mix_pie(filtered_df)
        st.plotly_chart(fig_pie, use_container_width=True)
        
    with col2:
        # Hourly heatmap
        fig_heatmap = create_hourly_heatmap(filtered_df)
        st.plotly_chart(fig_heatmap, use_container_width=True)
    
    # Monthly comparison
    st.markdown('<h2 class="sub-header">🔄 Comparația Anuală</h2>', unsafe_allow_html=True)
    fig_monthly = create_monthly_comparison(filtered_df)
    st.plotly_chart(fig_monthly, use_container_width=True)
    
    # Analysis section
    st.markdown('<h2 class="sub-header">🔍 Analiza Detaliată</h2>', unsafe_allow_html=True)
    
    # Photovoltaic analysis
    if 'fotovolt' in selected_energy_types:
        st.markdown("### Analiza Energiei Fotovoltaice")
        
        hourly_fotovolt = filtered_df.groupby('hour')['fotovolt'].mean()
        monthly_fotovolt = filtered_df.groupby('month')['fotovolt'].mean()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown(f"""
            <div class="info-box">
                <strong>Tiparele Orare:</strong><br>
                🌅 Vârful producției: {hourly_fotovolt.idxmax()}:00 ({hourly_fotovolt.max():.1f} MW)<br>
                🌙 Minimul producției: {hourly_fotovolt.idxmin()}:00 ({hourly_fotovolt.min():.1f} MW)<br>
                📊 Corelația oră-fotovoltaic: {filtered_df['hour'].corr(filtered_df['fotovolt']):.3f}
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="info-box">
                <strong>Tiparele Lunare:</strong><br>
                ☀️ Luna cu producție maximă: {monthly_fotovolt.idxmax()}<br>
                🌨️ Luna cu producție minimă: {monthly_fotovolt.idxmin()}<br>
                📈 Corelația lună-fotovoltaic: {filtered_df['month'].corr(filtered_df['fotovolt']):.3f}
            </div>
            """, unsafe_allow_html=True)
    
    # Peak analysis
    st.markdown("### Analiza Vârfurilor de Consum și Producție")
    
    consumption_hourly = filtered_df.groupby('hour')['consum'].mean()
    production_hourly = filtered_df.groupby('hour')['productie'].mean()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class="info-box">
            <strong>Consumul:</strong><br>
            🔥 Vârful consumului: {consumption_hourly.idxmax()}:00 ({consumption_hourly.max():.1f} MW)<br>
            💤 Minimul consumului: {consumption_hourly.idxmin()}:00 ({consumption_hourly.min():.1f} MW)<br>
            📊 Variația: {consumption_hourly.max() - consumption_hourly.min():.1f} MW
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="info-box">
            <strong>Producția:</strong><br>
            🏭 Vârful producției: {production_hourly.idxmax()}:00 ({production_hourly.max():.1f} MW)<br>
            📉 Minimul producției: {production_hourly.idxmin()}:00 ({production_hourly.min():.1f} MW)<br>
            📊 Variația: {production_hourly.max() - production_hourly.min():.1f} MW
        </div>
        """, unsafe_allow_html=True)
    
    # Weekly patterns
    st.markdown("### Tiparele Săptămânale")
    
    weekly_consumption = filtered_df.groupby('day_name_ro')['consum'].mean()
    weekly_production = filtered_df.groupby('day_name_ro')['productie'].mean()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class="info-box">
            <strong>Consumul Săptămânal:</strong><br>
            📈 Ziua cu consum maxim: {weekly_consumption.idxmax()} ({weekly_consumption.max():.1f} MW)<br>
            📉 Ziua cu consum minim: {weekly_consumption.idxmin()} ({weekly_consumption.min():.1f} MW)<br>
            🔄 Diferența weekend/săptămână: {weekly_consumption[weekly_consumption.index.isin(['Sâmbătă', 'Duminică'])].mean() - weekly_consumption[~weekly_consumption.index.isin(['Sâmbătă', 'Duminică'])].mean():.1f} MW
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="info-box">
            <strong>Producția Săptămânală:</strong><br>
            📈 Ziua cu producție maximă: {weekly_production.idxmax()} ({weekly_production.max():.1f} MW)<br>
            📉 Ziua cu producție minimă: {weekly_production.idxmin()} ({weekly_production.min():.1f} MW)<br>
            🔄 Diferența weekend/săptămână: {weekly_production[weekly_production.index.isin(['Sâmbătă', 'Duminică'])].mean() - weekly_production[~weekly_production.index.isin(['Sâmbătă', 'Duminică'])].mean():.1f} MW
        </div>
        """, unsafe_allow_html=True)
    
    # PDF Report Generation
    st.markdown('<h2 class="sub-header">📄 Generarea Raportului PDF</h2>', unsafe_allow_html=True)
    
    if st.button("📥 Generează Raportul PDF", type="primary"):
        with st.spinner("Se generează raportul..."):
            pdf_buffer = generate_pdf_report(df, filtered_df, {})
            
            st.download_button(
                label="📋 Descărcați Raportul PDF",
                data=pdf_buffer,
                file_name=f"raport_energie_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf",
                mime="application/pdf"
            )
            st.success("Raportul a fost generat cu succes!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666;">
        <p>🎓 <strong>Analiza Interactivă a Energiei României</strong> - Laborator 1</p>
        <p>Dezvoltat cu Python, Streamlit și biblioteci de analiză a datelor</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()