#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Analiza Interactivă a Energiei - Laborator 1
Data Preprocessing Module

This module handles the preprocessing of Romanian energy production data.
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def load_and_preprocess_data(filepath='data.csv'):
    """
    Load and preprocess the energy data.
    
    Parameters:
    filepath (str): Path to the CSV file
    
    Returns:
    pd.DataFrame: Processed dataframe
    """
    
    print("Loading data...")
    # Load the data
    df = pd.read_csv(filepath)
    
    print(f"Initial data shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
    
    # Convert date column to datetime
    df['date'] = pd.to_datetime(df['date'])
    
    # Check for missing values
    print("\nMissing values per column:")
    missing_values = df.isnull().sum()
    print(missing_values[missing_values > 0])
    
    if missing_values.sum() > 0:
        # Handle missing values - for numeric columns, fill with median
        numeric_columns = df.select_dtypes(include=[np.number]).columns
        for col in numeric_columns:
            if df[col].isnull().sum() > 0:
                median_val = df[col].median()
                df[col].fillna(median_val, inplace=True)
                print(f"Filled {col} missing values with median: {median_val}")
    
    # Check for duplicates
    duplicates = df.duplicated().sum()
    print(f"\nDuplicates found: {duplicates}")
    
    if duplicates > 0:
        df = df.drop_duplicates()
        print(f"Removed {duplicates} duplicates. New shape: {df.shape}")
    
    # Date transformations - decompose date into components
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute
    df['day_of_week'] = df['date'].dt.dayofweek  # 0=Monday, 6=Sunday
    df['day_name'] = df['date'].dt.day_name()
    df['month_name'] = df['date'].dt.month_name()
    df['quarter'] = df['date'].dt.quarter
    
    # Add Romanian day names for better localization
    day_names_ro = {
        'Monday': 'Luni', 'Tuesday': 'Marți', 'Wednesday': 'Miercuri',
        'Thursday': 'Joi', 'Friday': 'Vineri', 'Saturday': 'Sâmbătă', 'Sunday': 'Duminică'
    }
    df['day_name_ro'] = df['day_name'].map(day_names_ro)
    
    # Add Romanian month names
    month_names_ro = {
        'January': 'Ianuarie', 'February': 'Februarie', 'March': 'Martie',
        'April': 'Aprilie', 'May': 'Mai', 'June': 'Iunie',
        'July': 'Iulie', 'August': 'August', 'September': 'Septembrie',
        'October': 'Octombrie', 'November': 'Noiembrie', 'December': 'Decembrie'
    }
    df['month_name_ro'] = df['month_name'].map(month_names_ro)
    
    # Create additional time-based features
    df['is_weekend'] = df['day_of_week'].isin([5, 6])  # Saturday, Sunday
    df['is_business_hours'] = df['hour'].between(8, 17)
    
    # Time period categories
    def get_time_period(hour):
        if 6 <= hour < 12:
            return 'Dimineață'
        elif 12 <= hour < 18:
            return 'Amiază'
        elif 18 <= hour < 22:
            return 'Seară'
        else:
            return 'Noapte'
    
    df['time_period'] = df['hour'].apply(get_time_period)
    
    # Season based on month
    def get_season(month):
        if month in [12, 1, 2]:
            return 'Iarnă'
        elif month in [3, 4, 5]:
            return 'Primăvară'
        elif month in [6, 7, 8]:
            return 'Vară'
        else:
            return 'Toamnă'
    
    df['season'] = df['month'].apply(get_season)
    
    # Ensure all numeric columns are properly typed
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    other_numeric = ['consum', 'productie', 'stocare', 'sold']
    
    for col in energy_columns + other_numeric:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Create efficiency/ratio variables as requested
    # Price/Quality ratio (using production vs consumption as a quality metric)
    df['efficiency_ratio'] = np.where(df['consum'] > 0, df['productie'] / df['consum'], 0)
    
    # Renewable energy percentage
    renewable_cols = ['hidro', 'eolian', 'fotovolt', 'biomasa']
    df['renewable_total'] = df[renewable_cols].sum(axis=1)
    df['renewable_percentage'] = np.where(df['productie'] > 0, 
                                         df['renewable_total'] / df['productie'] * 100, 0)
    
    # Non-renewable energy
    non_renewable_cols = ['carbune', 'hidrocarburi', 'nuclear']
    df['non_renewable_total'] = df[non_renewable_cols].sum(axis=1)
    df['non_renewable_percentage'] = np.where(df['productie'] > 0,
                                             df['non_renewable_total'] / df['productie'] * 100, 0)
    
    # Net energy balance
    df['net_balance'] = df['productie'] - df['consum']
    
    # Sort by date
    df = df.sort_values('date').reset_index(drop=True)
    
    print(f"\nFinal data shape: {df.shape}")
    print("New columns added:", [col for col in df.columns if col not in 
                                ['date', 'carbune', 'consum', 'hidro', 'hidrocarburi', 
                                 'nuclear', 'eolian', 'productie', 'fotovolt', 'biomasa', 'stocare', 'sold']])
    
    return df

def get_descriptive_statistics(df):
    """
    Calculate descriptive statistics for all energy types.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    
    Returns:
    dict: Dictionary containing various statistical summaries
    """
    
    energy_columns = ['carbune', 'hidro', 'hidrocarburi', 'nuclear', 'eolian', 'fotovolt', 'biomasa']
    other_metrics = ['consum', 'productie', 'stocare', 'sold']
    
    stats = {}
    
    # Basic descriptive statistics
    stats['energy_stats'] = df[energy_columns].describe()
    stats['metrics_stats'] = df[other_metrics].describe()
    
    # Additional statistics
    stats['energy_correlation'] = df[energy_columns + other_metrics].corr()
    
    # Statistics by year
    stats['yearly_stats'] = df.groupby('year')[energy_columns + other_metrics].agg(['mean', 'sum', 'std'])
    
    # Statistics by month
    stats['monthly_stats'] = df.groupby('month')[energy_columns + other_metrics].agg(['mean', 'sum'])
    
    # Statistics by hour
    stats['hourly_stats'] = df.groupby('hour')[energy_columns + other_metrics].mean()
    
    # Statistics by day of week
    stats['weekly_stats'] = df.groupby('day_name')[energy_columns + other_metrics].mean()
    
    # Renewable vs Non-renewable summary
    stats['renewable_summary'] = {
        'renewable_mean': df['renewable_total'].mean(),
        'renewable_std': df['renewable_total'].std(),
        'non_renewable_mean': df['non_renewable_total'].mean(),
        'non_renewable_std': df['non_renewable_total'].std(),
        'renewable_percentage_mean': df['renewable_percentage'].mean(),
        'non_renewable_percentage_mean': df['non_renewable_percentage'].mean()
    }
    
    return stats

def print_data_summary(df, stats):
    """
    Print comprehensive data summary.
    
    Parameters:
    df (pd.DataFrame): Processed dataframe
    stats (dict): Dictionary containing statistical summaries
    """
    
    print("=" * 60)
    print("ROMANIAN ENERGY DATA ANALYSIS SUMMARY")
    print("=" * 60)
    
    print(f"\nData Period: {df['date'].min()} to {df['date'].max()}")
    print(f"Total Records: {len(df)}")
    print(f"Years Covered: {sorted(df['year'].unique())}")
    
    print("\n" + "="*40)
    print("ENERGY PRODUCTION STATISTICS (MW)")
    print("="*40)
    print(stats['energy_stats'])
    
    print("\n" + "="*40)
    print("OTHER METRICS STATISTICS (MW)")
    print("="*40)
    print(stats['metrics_stats'])
    
    print("\n" + "="*40)
    print("RENEWABLE ENERGY SUMMARY")
    print("="*40)
    print(f"Average Renewable Production: {stats['renewable_summary']['renewable_mean']:.2f} MW")
    print(f"Average Non-Renewable Production: {stats['renewable_summary']['non_renewable_mean']:.2f} MW")
    print(f"Average Renewable Percentage: {stats['renewable_summary']['renewable_percentage_mean']:.1f}%")
    print(f"Average Non-Renewable Percentage: {stats['renewable_summary']['non_renewable_percentage_mean']:.1f}%")

if __name__ == "__main__":
    # Process the data
    df = load_and_preprocess_data('data.csv')
    
    # Calculate statistics
    stats = get_descriptive_statistics(df)
    
    # Print summary
    print_data_summary(df, stats)
    
    # Save processed data
    df.to_csv('processed_data.csv', index=False)
    print(f"\nProcessed data saved to 'processed_data.csv'")
    
    # Save statistics to file
    import pickle
    with open('statistics.pkl', 'wb') as f:
        pickle.dump(stats, f)
    print("Statistics saved to 'statistics.pkl'")