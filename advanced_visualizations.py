#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analiza Interactivă a Energiei - Laborator 1
Advanced Visualizations Module

This module creates all the required visualizations for the energy analysis.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style and Romanian locale
plt.style.use('seaborn-v0_8')
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['figure.figsize'] = (12, 8)

def load_processed_data():
    """Load the processed data."""
    try:
        df = pd.read_csv('processed_data.csv')
        df['date'] = pd.to_datetime(df['date'])
        return df
    except FileNotFoundError:
        print("Processed data not found. Please run data_preprocessing.py first.")
        return None

def create_monthly_production_chart(df, save_path='monthly_production.png'):
    """
    Create monthly production chart by energy types.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the chart
    """
    
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    
    # Group by year-month and calculate mean
    df['year_month'] = df['date'].dt.to_period('M')
    monthly_production = df.groupby('year_month')[energy_columns].mean()
    
    # Create the plot
    fig, ax = plt.subplots(figsize=(16, 10))
    
    # Romanian labels for energy types
    energy_labels_ro = {
        'carbune': 'Cărbune',
        'hidro': 'Hidro',
        'hidrocarburi': 'Hidrocarburi',
        'nuclear': 'Nuclear',
        'eolian': 'Eolian',
        'fotovolt': 'Fotovoltaic',
        'biomasa': 'Biomasă'
    }
    
    # Create stacked area chart
    monthly_production.plot(kind='area', 
                           stacked=True, 
                           alpha=0.7, 
                           ax=ax,
                           colormap='Set3')
    
    ax.set_title('Producția Lunară pe Tipuri de Energie', fontsize=18, fontweight='bold', pad=20)
    ax.set_xlabel('Perioada', fontsize=14)
    ax.set_ylabel('Producție (MW)', fontsize=14)
    
    # Update legend with Romanian labels
    handles, labels = ax.get_legend_handles_labels()
    new_labels = [energy_labels_ro.get(label, label) for label in labels]
    ax.legend(handles, new_labels, loc='upper left', bbox_to_anchor=(1, 1))
    
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Graficul producției lunare salvat: {save_path}")

def create_daily_balance_chart(df, save_path='daily_balance.png'):
    """
    Create daily balance chart for 2024 and 2025.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the chart
    """
    
    # Group by date and calculate daily averages
    daily_data = df.groupby(df['date'].dt.date).agg({
        'sold': 'mean',
        'productie': 'mean',
        'consum': 'mean',
        'year': 'first'
    }).reset_index()
    
    daily_data['date'] = pd.to_datetime(daily_data['date'])
    
    # Create the plot
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 12))
    
    # 2024 data
    data_2024 = daily_data[daily_data['year'] == 2024]
    if len(data_2024) > 0:
        ax1.plot(data_2024['date'], data_2024['sold'], 
                color='blue', linewidth=2, label='Sold (Producție - Consum)')
        ax1.fill_between(data_2024['date'], data_2024['sold'], 
                        alpha=0.3, color='blue', 
                        where=(data_2024['sold'] >= 0), label='Surplus')
        ax1.fill_between(data_2024['date'], data_2024['sold'], 
                        alpha=0.3, color='red', 
                        where=(data_2024['sold'] < 0), label='Deficit')
        
        ax1.set_title('Soldul Zilnic - 2024', fontsize=16, fontweight='bold')
        ax1.set_ylabel('Sold (MW)', fontsize=12)
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        ax1.axhline(y=0, color='black', linestyle='--', alpha=0.5)
    
    # 2025 data
    data_2025 = daily_data[daily_data['year'] == 2025]
    if len(data_2025) > 0:
        ax2.plot(data_2025['date'], data_2025['sold'], 
                color='green', linewidth=2, label='Sold (Producție - Consum)')
        ax2.fill_between(data_2025['date'], data_2025['sold'], 
                        alpha=0.3, color='green', 
                        where=(data_2025['sold'] >= 0), label='Surplus')
        ax2.fill_between(data_2025['date'], data_2025['sold'], 
                        alpha=0.3, color='red', 
                        where=(data_2025['sold'] < 0), label='Deficit')
        
        ax2.set_title('Soldul Zilnic - 2025', fontsize=16, fontweight='bold')
        ax2.set_xlabel('Data', fontsize=12)
        ax2.set_ylabel('Sold (MW)', fontsize=12)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        ax2.axhline(y=0, color='black', linestyle='--', alpha=0.5)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Graficul soldului zilnic salvat: {save_path}")

def create_time_series_balance(df, save_path='time_series_balance.png'):
    """
    Create time series chart for balance over time.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the chart
    """
    
    # Create rolling average for smoother visualization
    df_sorted = df.sort_values('date').copy()
    df_sorted['sold_ma'] = df_sorted['sold'].rolling(window=24, center=True).mean()  # 24-hour moving average
    
    plt.figure(figsize=(16, 10))
    
    # Plot raw data
    plt.subplot(2, 1, 1)
    plt.plot(df_sorted['date'], df_sorted['sold'], alpha=0.3, color='gray', label='Date brute')
    plt.plot(df_sorted['date'], df_sorted['sold_ma'], color='red', linewidth=2, label='Media mobilă (24h)')
    plt.fill_between(df_sorted['date'], df_sorted['sold'], alpha=0.1, color='blue')
    plt.axhline(y=0, color='black', linestyle='--', alpha=0.5)
    plt.title('Seria Temporală - Soldul Energetic', fontsize=16, fontweight='bold')
    plt.ylabel('Sold (MW)', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Plot distribution
    plt.subplot(2, 1, 2)
    plt.hist(df['sold'], bins=50, alpha=0.7, color='skyblue', edgecolor='black')
    plt.axvline(df['sold'].mean(), color='red', linestyle='--', linewidth=2, 
               label=f'Media: {df["sold"].mean():.1f} MW')
    plt.axvline(df['sold'].median(), color='green', linestyle='--', linewidth=2, 
               label=f'Mediana: {df["sold"].median():.1f} MW')
    plt.title('Distribuția Soldului Energetic', fontsize=16, fontweight='bold')
    plt.xlabel('Sold (MW)', fontsize=12)
    plt.ylabel('Frecvența', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Seria temporală salvată: {save_path}")

def create_peak_hours_chart(df, save_path='peak_hours.png'):
    """
    Create peak production hours chart.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the chart
    """
    
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    
    # Calculate hourly averages
    hourly_production = df.groupby('hour')[energy_columns + ['consum', 'productie']].mean()
    
    # Create the plot
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(16, 12))
    
    # Energy types by hour
    energy_labels_ro = {
        'carbune': 'Cărbune',
        'hidro': 'Hidro',
        'hidrocarburi': 'Hidrocarburi',
        'nuclear': 'Nuclear',
        'eolian': 'Eolian',
        'fotovolt': 'Fotovoltaic',
        'biomasa': 'Biomasă'
    }
    
    for i, energy_type in enumerate(energy_columns):
        ax1.plot(hourly_production.index, hourly_production[energy_type], 
                marker='o', linewidth=2, label=energy_labels_ro[energy_type])
    
    ax1.set_title('Vârful Producției pe Ore - Tipuri de Energie', fontsize=16, fontweight='bold')
    ax1.set_xlabel('Ora', fontsize=12)
    ax1.set_ylabel('Producție Medie (MW)', fontsize=12)
    ax1.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    ax1.grid(True, alpha=0.3)
    ax1.set_xticks(range(0, 24, 2))
    
    # Consumption vs Production
    ax2.plot(hourly_production.index, hourly_production['consum'], 
            marker='s', linewidth=3, color='red', label='Consum')
    ax2.plot(hourly_production.index, hourly_production['productie'], 
            marker='o', linewidth=3, color='blue', label='Producție')
    
    ax2.fill_between(hourly_production.index, hourly_production['consum'], 
                    hourly_production['productie'], 
                    where=(hourly_production['productie'] >= hourly_production['consum']),
                    alpha=0.3, color='green', label='Surplus')
    ax2.fill_between(hourly_production.index, hourly_production['consum'], 
                    hourly_production['productie'], 
                    where=(hourly_production['productie'] < hourly_production['consum']),
                    alpha=0.3, color='red', label='Deficit')
    
    ax2.set_title('Consum vs Producție pe Ore', fontsize=16, fontweight='bold')
    ax2.set_xlabel('Ora', fontsize=12)
    ax2.set_ylabel('Energie (MW)', fontsize=12)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_xticks(range(0, 24, 2))
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Graficul vârfului pe ore salvat: {save_path}")

def create_weekly_consumption_chart(df, save_path='weekly_consumption.png'):
    """
    Create average weekly consumption chart.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the chart
    """
    
    # Calculate weekly averages
    weekly_data = df.groupby('day_name_ro').agg({
        'consum': 'mean',
        'productie': 'mean',
        'renewable_total': 'mean',
        'non_renewable_total': 'mean'
    })
    
    # Order by weekday
    day_order = ['Luni', 'Marți', 'Miercuri', 'Joi', 'Vineri', 'Sâmbătă', 'Duminică']
    weekly_data = weekly_data.reindex(day_order)
    
    # Create the plot
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
    
    # Consumption and production by day
    x = np.arange(len(day_order))
    width = 0.35
    
    ax1.bar(x - width/2, weekly_data['consum'], width, 
           label='Consum', color='red', alpha=0.7)
    ax1.bar(x + width/2, weekly_data['productie'], width, 
           label='Producție', color='blue', alpha=0.7)
    
    ax1.set_title('Consumul și Producția Medie pe Zilele Săptămânii', 
                 fontsize=14, fontweight='bold')
    ax1.set_xlabel('Ziua Săptămânii', fontsize=12)
    ax1.set_ylabel('Energie (MW)', fontsize=12)
    ax1.set_xticks(x)
    ax1.set_xticklabels(day_order, rotation=45)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Renewable vs Non-renewable
    ax2.bar(x - width/2, weekly_data['renewable_total'], width, 
           label='Energie Regenerabilă', color='green', alpha=0.7)
    ax2.bar(x + width/2, weekly_data['non_renewable_total'], width, 
           label='Energie Non-regenerabilă', color='orange', alpha=0.7)
    
    ax2.set_title('Energia Regenerabilă vs Non-regenerabilă pe Săptămână', 
                 fontsize=14, fontweight='bold')
    ax2.set_xlabel('Ziua Săptămânii', fontsize=12)
    ax2.set_ylabel('Energie (MW)', fontsize=12)
    ax2.set_xticks(x)
    ax2.set_xticklabels(day_order, rotation=45)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Graficul consumului săptămânal salvat: {save_path}")

def create_monthly_yearly_comparison(df, save_path='monthly_yearly_comparison.png'):
    """
    Create monthly production comparison for 2024 and 2025.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the chart
    """
    
    # Calculate monthly averages by year
    monthly_comparison = df.groupby(['year', 'month']).agg({
        'productie': 'mean',
        'consum': 'mean',
        'renewable_total': 'mean',
        'fotovolt': 'mean'
    }).reset_index()
    
    # Create the plot
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(18, 14))
    
    # Production comparison
    data_2024 = monthly_comparison[monthly_comparison['year'] == 2024]
    data_2025 = monthly_comparison[monthly_comparison['year'] == 2025]
    
    if len(data_2024) > 0:
        ax1.plot(data_2024['month'], data_2024['productie'], 
                marker='o', linewidth=3, color='blue', label='2024')
    if len(data_2025) > 0:
        ax1.plot(data_2025['month'], data_2025['productie'], 
                marker='s', linewidth=3, color='red', label='2025')
    
    ax1.set_title('Comparația Producției Lunare: 2024 vs 2025', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Luna', fontsize=12)
    ax1.set_ylabel('Producție Medie (MW)', fontsize=12)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_xticks(range(1, 13))
    
    # Consumption comparison
    if len(data_2024) > 0:
        ax2.plot(data_2024['month'], data_2024['consum'], 
                marker='o', linewidth=3, color='blue', label='2024')
    if len(data_2025) > 0:
        ax2.plot(data_2025['month'], data_2025['consum'], 
                marker='s', linewidth=3, color='red', label='2025')
    
    ax2.set_title('Comparația Consumului Lunar: 2024 vs 2025', fontsize=14, fontweight='bold')
    ax2.set_xlabel('Luna', fontsize=12)
    ax2.set_ylabel('Consum Mediu (MW)', fontsize=12)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_xticks(range(1, 13))
    
    # Renewable energy comparison
    if len(data_2024) > 0:
        ax3.plot(data_2024['month'], data_2024['renewable_total'], 
                marker='o', linewidth=3, color='green', label='2024')
    if len(data_2025) > 0:
        ax3.plot(data_2025['month'], data_2025['renewable_total'], 
                marker='s', linewidth=3, color='darkgreen', label='2025')
    
    ax3.set_title('Comparația Energiei Regenerabile: 2024 vs 2025', fontsize=14, fontweight='bold')
    ax3.set_xlabel('Luna', fontsize=12)
    ax3.set_ylabel('Energie Regenerabilă (MW)', fontsize=12)
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    ax3.set_xticks(range(1, 13))
    
    # Photovoltaic comparison
    if len(data_2024) > 0:
        ax4.plot(data_2024['month'], data_2024['fotovolt'], 
                marker='o', linewidth=3, color='orange', label='2024')
    if len(data_2025) > 0:
        ax4.plot(data_2025['month'], data_2025['fotovolt'], 
                marker='s', linewidth=3, color='darkorange', label='2025')
    
    ax4.set_title('Comparația Energiei Fotovoltaice: 2024 vs 2025', fontsize=14, fontweight='bold')
    ax4.set_xlabel('Luna', fontsize=12)
    ax4.set_ylabel('Energie Fotovoltaică (MW)', fontsize=12)
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    ax4.set_xticks(range(1, 13))
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Comparația anuală salvată: {save_path}")

def create_comprehensive_dashboard(df, save_path='comprehensive_dashboard.png'):
    """
    Create a comprehensive dashboard with multiple visualizations.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the dashboard
    """
    
    fig = plt.figure(figsize=(20, 16))
    
    # Energy mix pie chart
    ax1 = plt.subplot(3, 3, 1)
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
    plt.pie(energy_totals.values, labels=labels_ro, autopct='%1.1f%%', startangle=90)
    plt.title('Mix Energetic Mediu', fontweight='bold')
    
    # Hourly consumption pattern
    ax2 = plt.subplot(3, 3, 2)
    hourly_consumption = df.groupby('hour')['consum'].mean()
    plt.plot(hourly_consumption.index, hourly_consumption.values, marker='o', color='red', linewidth=2)
    plt.title('Tiparul Orar al Consumului', fontweight='bold')
    plt.xlabel('Ora')
    plt.ylabel('Consum (MW)')
    plt.grid(True, alpha=0.3)
    
    # Monthly renewable percentage
    ax3 = plt.subplot(3, 3, 3)
    monthly_renewable = df.groupby('month')['renewable_percentage'].mean()
    plt.bar(monthly_renewable.index, monthly_renewable.values, color='green', alpha=0.7)
    plt.title('% Energie Regenerabilă Lunară', fontweight='bold')
    plt.xlabel('Luna')
    plt.ylabel('Procent (%)')
    plt.grid(True, alpha=0.3)
    
    # Seasonal production
    ax4 = plt.subplot(3, 3, 4)
    seasonal_data = df.groupby('season')[['renewable_total', 'non_renewable_total']].mean()
    seasonal_data.plot(kind='bar', ax=ax4, color=['green', 'orange'], alpha=0.7)
    plt.title('Producția Sezonieră', fontweight='bold')
    plt.xlabel('Sezon')
    plt.ylabel('Energie (MW)')
    plt.legend(['Regenerabilă', 'Non-regenerabilă'])
    plt.xticks(rotation=45)
    
    # Daily balance distribution
    ax5 = plt.subplot(3, 3, 5)
    plt.hist(df['sold'], bins=30, color='skyblue', alpha=0.7, edgecolor='black')
    plt.axvline(df['sold'].mean(), color='red', linestyle='--', linewidth=2)
    plt.title('Distribuția Soldului', fontweight='bold')
    plt.xlabel('Sold (MW)')
    plt.ylabel('Frecvența')
    
    # Weekend vs weekday comparison
    ax6 = plt.subplot(3, 3, 6)
    weekend_data = df.groupby('is_weekend')[['consum', 'productie']].mean()
    weekend_data.index = ['Zilele săptămânii', 'Weekend']
    weekend_data.plot(kind='bar', ax=ax6, color=['red', 'blue'], alpha=0.7)
    plt.title('Weekend vs Zilele Săptămânii', fontweight='bold')
    plt.ylabel('Energie (MW)')
    plt.legend(['Consum', 'Producție'])
    plt.xticks(rotation=0)
    
    # Time period analysis
    ax7 = plt.subplot(3, 3, 7)
    period_data = df.groupby('time_period')['fotovolt'].mean()
    period_order = ['Noapte', 'Dimineață', 'Amiază', 'Seară']
    period_data = period_data.reindex(period_order)
    plt.bar(period_data.index, period_data.values, color='orange', alpha=0.7)
    plt.title('Fotovoltaic pe Perioade', fontweight='bold')
    plt.ylabel('Energie (MW)')
    plt.xticks(rotation=45)
    
    # Monthly coal vs renewable
    ax8 = plt.subplot(3, 3, 8)
    monthly_comparison = df.groupby('month')[['carbune', 'renewable_total']].mean()
    monthly_comparison.plot(ax=ax8, marker='o', linewidth=2)
    plt.title('Cărbune vs Regenerabil', fontweight='bold')
    plt.xlabel('Luna')
    plt.ylabel('Energie (MW)')
    plt.legend(['Cărbune', 'Regenerabil'])
    plt.grid(True, alpha=0.3)
    
    # Efficiency ratio over time
    ax9 = plt.subplot(3, 3, 9)
    monthly_efficiency = df.groupby('month')['efficiency_ratio'].mean()
    plt.plot(monthly_efficiency.index, monthly_efficiency.values, 
             marker='s', color='purple', linewidth=2)
    plt.title('Raportul de Eficiență', fontweight='bold')
    plt.xlabel('Luna')
    plt.ylabel('Producție/Consum')
    plt.grid(True, alpha=0.3)
    
    plt.suptitle('Dashboard Complet - Analiza Energiei Românești', 
                fontsize=20, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.subplots_adjust(top=0.93)
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Dashboard complet salvat: {save_path}")

if __name__ == "__main__":
    # Load processed data
    df = load_processed_data()
    
    if df is not None:
        print("Creating advanced visualizations...")
        
        # Create all required visualizations
        create_monthly_production_chart(df)
        create_daily_balance_chart(df)
        create_time_series_balance(df)
        create_peak_hours_chart(df)
        create_weekly_consumption_chart(df)
        create_monthly_yearly_comparison(df)
        create_comprehensive_dashboard(df)
        
        print("\\nToate vizualizările au fost create cu succes!")
    else:
        print("Nu s-au putut încărca datele procesate.")