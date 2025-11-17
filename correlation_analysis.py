#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analiza Interactivă a Energiei - Laborator 1
Correlation Analysis and Exploratory Data Analysis Module

This module handles correlation analysis and creates heatmaps for energy data.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set Romanian locale for better display
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans', 'Liberation Sans']
plt.rcParams['axes.unicode_minus'] = False

def load_processed_data():
    """Load the processed data."""
    try:
        df = pd.read_csv('processed_data.csv')
        df['date'] = pd.to_datetime(df['date'])
        return df
    except FileNotFoundError:
        print("Processed data not found. Please run data_preprocessing.py first.")
        return None

def analyze_photovoltaic_correlations(df):
    """
    Analyze correlations between time variables and photovoltaic energy.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    
    Returns:
    dict: Correlation analysis results
    """
    
    print("="*50)
    print("ANALIZA CORELAȚIILOR - ENERGIA FOTOVOLTAICĂ")
    print("="*50)
    
    # Correlation between hour and photovoltaic energy
    hour_fotovolt_corr = df['hour'].corr(df['fotovolt'])
    print(f"Corelația între oră și energia fotovoltaică: {hour_fotovolt_corr:.4f}")
    
    # Correlation between month and photovoltaic energy
    month_fotovolt_corr = df['month'].corr(df['fotovolt'])
    print(f"Corelația între lună și energia fotovoltaică: {month_fotovolt_corr:.4f}")
    
    # Daily pattern analysis
    hourly_fotovolt = df.groupby('hour')['fotovolt'].mean()
    print(f"\\nOra cu cea mai mare producție fotovoltaică: {hourly_fotovolt.idxmax()}:00 ({hourly_fotovolt.max():.1f} MW)")
    print(f"Ora cu cea mai mică producție fotovoltaică: {hourly_fotovolt.idxmin()}:00 ({hourly_fotovolt.min():.1f} MW)")
    
    # Monthly pattern analysis
    monthly_fotovolt = df.groupby('month')['fotovolt'].mean()
    print(f"\\nLuna cu cea mai mare producție fotovoltaică: {monthly_fotovolt.idxmax()} ({monthly_fotovolt.max():.1f} MW)")
    print(f"Luna cu cea mai mică producție fotovoltaică: {monthly_fotovolt.idxmin()} ({monthly_fotovolt.min():.1f} MW)")
    
    # Seasonal analysis
    seasonal_fotovolt = df.groupby('season')['fotovolt'].mean()
    print(f"\\nProducția fotovoltaică pe sezoane:")
    for season, value in seasonal_fotovolt.items():
        print(f"{season}: {value:.1f} MW")
    
    return {
        'hour_correlation': hour_fotovolt_corr,
        'month_correlation': month_fotovolt_corr,
        'hourly_pattern': hourly_fotovolt,
        'monthly_pattern': monthly_fotovolt,
        'seasonal_pattern': seasonal_fotovolt
    }

def create_energy_hour_heatmap(df, save_path='heatmap_energy_hours.png'):
    """
    Create heatmap showing energy types vs hours.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the heatmap
    """
    
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    
    # Calculate mean energy production by hour
    hourly_energy = df.groupby('hour')[energy_columns].mean()
    
    # Create the heatmap
    plt.figure(figsize=(14, 8))
    sns.heatmap(hourly_energy.T, 
                annot=True, 
                fmt='.0f', 
                cmap='YlOrRd', 
                cbar_kws={'label': 'Producție Medie (MW)'},
                linewidths=0.5)
    
    plt.title('Heatmap: Tipuri de Energie vs Ore', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Ora', fontsize=12)
    plt.ylabel('Tipuri de Energie', fontsize=12)
    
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
    
    plt.gca().set_yticklabels([energy_labels_ro.get(col, col) for col in energy_columns])
    plt.xticks(range(0, 24, 2))
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Heatmap energie vs ore salvat: {save_path}")

def create_energy_month_heatmap(df, save_path='heatmap_energy_months.png'):
    """
    Create heatmap showing energy types vs months.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the heatmap
    """
    
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    
    # Calculate mean energy production by month
    monthly_energy = df.groupby('month')[energy_columns].mean()
    
    # Create the heatmap
    plt.figure(figsize=(14, 8))
    sns.heatmap(monthly_energy.T, 
                annot=True, 
                fmt='.0f', 
                cmap='viridis', 
                cbar_kws={'label': 'Producție Medie (MW)'},
                linewidths=0.5)
    
    plt.title('Heatmap: Tipuri de Energie vs Luni', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Luna', fontsize=12)
    plt.ylabel('Tipuri de Energie', fontsize=12)
    
    # Romanian labels
    energy_labels_ro = {
        'carbune': 'Cărbune',
        'hidro': 'Hidro',
        'hidrocarburi': 'Hidrocarburi',
        'nuclear': 'Nuclear',
        'eolian': 'Eolian',
        'fotovolt': 'Fotovoltaic',
        'biomasa': 'Biomasă'
    }
    
    month_labels_ro = ['Ian', 'Feb', 'Mar', 'Apr', 'Mai', 'Iun', 
                       'Iul', 'Aug', 'Sep', 'Oct', 'Noi', 'Dec']
    
    plt.gca().set_yticklabels([energy_labels_ro.get(col, col) for col in energy_columns])
    plt.gca().set_xticklabels(month_labels_ro[:len(monthly_energy)])
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Heatmap energie vs luni salvat: {save_path}")

def create_detailed_correlation_matrix(df, save_path='correlation_matrix.png'):
    """
    Create detailed correlation matrix for all energy types and key metrics.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    save_path (str): Path to save the correlation matrix
    """
    
    # Select relevant columns for correlation
    corr_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa',
                   'consum', 'productie', 'sold', 'hour', 'month', 'renewable_percentage']
    
    # Calculate correlation matrix
    correlation_matrix = df[corr_columns].corr()
    
    # Create the heatmap
    plt.figure(figsize=(16, 12))
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
    
    sns.heatmap(correlation_matrix, 
                annot=True, 
                fmt='.2f', 
                cmap='RdBu_r', 
                center=0,
                square=True,
                mask=mask,
                cbar_kws={'label': 'Coeficient de Corelație'},
                linewidths=0.5)
    
    plt.title('Matricea Corelațiilor - Energia și Variabilele Temporale', 
              fontsize=16, fontweight='bold', pad=20)
    
    # Romanian labels
    labels_ro = {
        'carbune': 'Cărbune',
        'hidro': 'Hidro', 
        'hidrocarburi': 'Hidrocarburi',
        'nuclear': 'Nuclear',
        'eolian': 'Eolian',
        'fotovolt': 'Fotovoltaic',
        'biomasa': 'Biomasă',
        'consum': 'Consum',
        'productie': 'Producție',
        'sold': 'Sold',
        'hour': 'Ora',
        'month': 'Luna',
        'renewable_percentage': '% Regenerabil'
    }
    
    tick_labels = [labels_ro.get(col, col) for col in corr_columns]
    plt.gca().set_xticklabels(tick_labels, rotation=45, ha='right')
    plt.gca().set_yticklabels(tick_labels, rotation=0)
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.show()
    
    print(f"Matricea corelațiilor salvată: {save_path}")
    
    return correlation_matrix

def analyze_peak_hours_and_patterns(df):
    """
    Analyze peak production hours and consumption patterns.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    
    Returns:
    dict: Analysis results
    """
    
    print("\\n" + "="*50)
    print("ANALIZA TIPARELOR DE VÂRF")
    print("="*50)
    
    # Peak hours analysis
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    
    results = {}
    
    for energy_type in energy_columns:
        hourly_avg = df.groupby('hour')[energy_type].mean()
        peak_hour = hourly_avg.idxmax()
        peak_value = hourly_avg.max()
        low_hour = hourly_avg.idxmin()
        low_value = hourly_avg.min()
        
        results[energy_type] = {
            'peak_hour': peak_hour,
            'peak_value': peak_value,
            'low_hour': low_hour,
            'low_value': low_value
        }
        
        print(f"{energy_type.upper()}: Vârf la {peak_hour}:00 ({peak_value:.1f} MW), " +
              f"Minim la {low_hour}:00 ({low_value:.1f} MW)")
    
    # Consumption patterns
    consumption_hourly = df.groupby('hour')['consum'].mean()
    consumption_peak = consumption_hourly.idxmax()
    consumption_low = consumption_hourly.idxmin()
    
    print(f"\\nCONSUM: Vârf la {consumption_peak}:00 ({consumption_hourly.max():.1f} MW), " +
          f"Minim la {consumption_low}:00 ({consumption_hourly.min():.1f} MW)")
    
    # Weekly patterns
    weekly_consumption = df.groupby('day_name_ro')['consum'].mean()
    weekly_production = df.groupby('day_name_ro')['productie'].mean()
    
    print(f"\\nTipare săptămânale:")
    print(f"Consumul cel mai mare: {weekly_consumption.idxmax()} ({weekly_consumption.max():.1f} MW)")
    print(f"Consumul cel mai mic: {weekly_consumption.idxmin()} ({weekly_consumption.min():.1f} MW)")
    print(f"Producția cea mai mare: {weekly_production.idxmax()} ({weekly_production.max():.1f} MW)")
    print(f"Producția cea mai mică: {weekly_production.idxmin()} ({weekly_production.min():.1f} MW)")
    
    results['consumption'] = {
        'peak_hour': consumption_peak,
        'peak_value': consumption_hourly.max(),
        'low_hour': consumption_low,
        'low_value': consumption_hourly.min(),
        'weekly_pattern': weekly_consumption
    }
    
    return results

if __name__ == "__main__":
    # Load processed data
    df = load_processed_data()
    
    if df is not None:
        # Analyze photovoltaic correlations
        fotovolt_analysis = analyze_photovoltaic_correlations(df)
        
        # Create heatmaps
        create_energy_hour_heatmap(df)
        create_energy_month_heatmap(df)
        
        # Create correlation matrix
        correlation_matrix = create_detailed_correlation_matrix(df)
        
        # Analyze peak patterns
        peak_analysis = analyze_peak_hours_and_patterns(df)
        
        # Save analysis results
        analysis_results = {
            'photovoltaic_analysis': fotovolt_analysis,
            'correlation_matrix': correlation_matrix,
            'peak_analysis': peak_analysis
        }
        
        import pickle
        with open('correlation_analysis.pkl', 'wb') as f:
            pickle.dump(analysis_results, f)
        
        print(f"\\nAnaliza corelațiilor salvată în 'correlation_analysis.pkl'")
    else:
        print("Nu s-au putut încărca datele procesate.")