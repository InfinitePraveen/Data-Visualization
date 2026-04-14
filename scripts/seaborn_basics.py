#!/usr/bin/env python3
"""
Seaborn Basics - Statistical Data Visualization
Complete reference guide for Seaborn statistical plots
"""

import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

# Set seaborn style
sns.set_theme(style='whitegrid', context='notebook')
sns.set_palette('husl')

# Load built-in datasets
tips = sns.load_dataset('tips')
iris = sns.load_dataset('iris')
titanic = sns.load_dataset('titanic')
flights = sns.load_dataset('flights')

# Generate custom data
np.random.seed(42)
dates = pd.date_range('2023-01-01', periods=100, freq='D')
custom_data = pd.DataFrame({
    'date': dates,
    'sales': np.random.normal(1000, 200, 100).cumsum(),
    'customers': np.random.poisson(50, 100),
    'profit_margin': np.random.uniform(0.1, 0.4, 100),
    'region': np.random.choice(['North', 'South', 'East', 'West'], 100)
})

print("Datasets loaded successfully!")
print(f"Tips shape: {tips.shape}")
print(f"Iris shape: {iris.shape}")
print(f"Titanic shape: {titanic.shape}")


def distribution_plots():
    """Distribution plots - histograms and KDE"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Histogram with KDE
    sns.histplot(data=tips, x='total_bill', bins=30, kde=True, 
                 color='skyblue', edgecolor='black', ax=axes[0, 0])
    axes[0, 0].set_title('Histogram with KDE')
    
    # KDE plot only
    sns.kdeplot(data=tips, x='total_bill', hue='time', fill=True, 
                alpha=0.5, ax=axes[0, 1])
    axes[0, 1].set_title('KDE Plot by Time')
    
    # ECDF plot
    sns.ecdfplot(data=tips, x='total_bill', hue='day', linewidth=2, ax=axes[1, 0])
    axes[1, 0].set_title('ECDF Plot by Day')
    
    # Rug plot
    sns.rugplot(data=tips, x='total_bill', height=0.05, ax=axes[1, 1])
    axes[1, 1].set_title('Rug Plot')
    
    plt.tight_layout()
    plt.show()


def categorical_plots():
    """Categorical plots for comparing groups"""
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    # Box plot
    sns.boxplot(data=tips, x='day', y='total_bill', hue='sex', ax=axes[0, 0])
    axes[0, 0].set_title('Box Plot')
    
    # Violin plot
    sns.violinplot(data=tips, x='day', y='total_bill', hue='sex', 
                   split=True, ax=axes[0, 1])
    axes[0, 1].set_title('Violin Plot (Split)')
    
    # Boxen plot
    sns.boxenplot(data=tips, x='day', y='tip', hue='sex', ax=axes[0, 2])
    axes[0, 2].set_title('Boxen Plot')
    
    # Strip plot
    sns.stripplot(data=tips, x='day', y='total_bill', hue='sex',
                  dodge=True, jitter=True, alpha=0.6, ax=axes[1, 0])
    axes[1, 0].set_title('Strip Plot')
    
    # Swarm plot
    sns.swarmplot(data=tips, x='day', y='total_bill', hue='sex', 
                  size=4, ax=axes[1, 1])
    axes[1, 1].set_title('Swarm Plot')
    
    # Count plot
    sns.countplot(data=titanic, x='class', hue='survived', ax=axes[1, 2])
    axes[1, 2].set_title('Count Plot')
    
    plt.tight_layout()
    plt.show()


def regression_plots():
    """Regression and relationship plots"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # Linear regression
    sns.regplot(data=tips, x='total_bill', y='tip', 
                scatter_kws={'alpha': 0.5, 'color': 'blue'},
                line_kws={'color': 'red', 'linewidth': 2},
                ax=axes[0, 0])
    axes[0, 0].set_title('Linear Regression')
    
    # Regression with confidence interval
    sns.regplot(data=tips, x='total_bill', y='tip', ci=95,
                scatter=False, color='green', ax=axes[0, 1])
    axes[0, 1].scatter(tips['total_bill'], tips['tip'], alpha=0.4)
    axes[0, 1].set_title('Regression with 95% CI')
    
    # Residual plot
    sns.residplot(data=tips, x='total_bill', y='tip', 
                  lowess=True, line_kws={'color': 'red', 'linewidth': 2},
                  ax=axes[1, 0])
    axes[1, 0].axhline(y=0, color='black', linestyle='--')
    axes[1, 0].set_title('Residual Plot')
    
    # lmplot-style (simplified)
    sns.scatterplot(data=tips, x='total_bill', y='tip', 
                    hue='time', style='smoker', ax=axes[1, 1])
    axes[1, 1].set_title('Scatter with Categories')
    
    plt.tight_layout()
    plt.show()


def matrix_plots():
    """Matrix plots - heatmaps and cluster maps"""
    # Correlation heatmap
    fig, ax = plt.subplots(figsize=(10, 8))
    correlation_matrix = tips[['total_bill', 'tip', 'size']].corr()
    mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, linewidths=2, mask=mask, cbar_kws={'shrink': 0.8}, ax=ax)
    ax.set_title('Correlation Heatmap', fontsize=14, fontweight='bold')
    plt.show()
    
    # Cluster map
    flights_pivot = flights.pivot(index='month', columns='year', values='passengers')
    g = sns.clustermap(flights_pivot, cmap='viridis', standard_scale=1,
                       figsize=(10, 8), col_cluster=True, row_cluster=True,
                       dendrogram_ratio=0.1, cbar_pos=(0, 0.2, 0.03, 0.4))
    plt.show()


def multi_plot_grids():
    """Multi-plot grids for complex visualizations"""
    # Pair plot
    g = sns.pairplot(iris, hue='species', diag_kind='hist', 
                     palette='Set2', height=2.5, corner=True)
    g.fig.suptitle('Pair Plot of Iris Dataset', y=1.02, fontsize=14)
    plt.show()
    
    # Joint plot
    g = sns.jointplot(data=tips, x='total_bill', y='tip', kind='hex',
                      height=8, marginal_kws=dict(bins=25, fill=True))
    g.fig.suptitle('Joint Plot with Hexagonal Binning', y=1.02, fontsize=14)
    plt.show()
    
    # FacetGrid
    g = sns.FacetGrid(tips, col='time', row='sex', height=4, aspect=1.2,
                      margin_titles=True)
    g.map(sns.scatterplot, 'total_bill', 'tip', alpha=0.6)
    g.add_legend()
    g.set_axis_labels('Total Bill', 'Tip')
    g.fig.suptitle('FacetGrid: Scatter Plots by Time and Gender', y=1.02, fontsize=14)
    plt.show()
    
    # PairGrid (customizable)
    g = sns.PairGrid(iris, hue='species', height=2.5, palette='husl')
    g.map_diag(sns.histplot, kde=True)
    g.map_offdiag(sns.scatterplot, alpha=0.6)
    g.add_legend()
    g.fig.suptitle('Custom PairGrid with Diagonal Histograms', y=1.02, fontsize=14)
    plt.show()


def bar_plots_with_stats():
    """Bar plots with statistical indicators"""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Bar plot with confidence intervals
    sns.barplot(data=titanic.dropna(), x='class', y='fare', hue='sex',
                errorbar=('ci', 95), palette='pastel', capsize=0.05, ax=axes[0])
    axes[0].set_title('Average Fare by Class and Gender (95% CI)')
    
    # Point plot (alternative to bar plot)
    sns.pointplot(data=tips, x='day', y='total_bill', hue='sex',
                  capsize=0.2, errwidth=2, palette='Set1', ax=axes[1])
    axes[1].set_title('Point Plot with Error Bars')
    
    plt.tight_layout()
    plt.show()


def time_series_plots():
    """Time series visualization with Seaborn"""
    # Create time series data
    flights_yearly = flights.groupby('year')['passengers'].sum().reset_index()
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Line plot with confidence bands
    sns.lineplot(data=flights, x='year', y='passengers', hue='month',
                 errorbar='sd', marker='o', markersize=4, ax=axes[0])
    axes[0].set_title('Monthly Passenger Trends with SD')
    axes[0].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    # Relplot for time series (simplified)
    sns.lineplot(data=flights, x='year', y='passengers', 
                 estimator='mean', errorbar='ci', ax=axes[1])
    axes[1].set_title('Average Passengers per Year with CI')
    
    plt.tight_layout()
    plt.show()


def style_customization():
    """Seaborn style and theme customization"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    styles = ['darkgrid', 'whitegrid', 'dark', 'white', 'ticks']
    
    for idx, style in enumerate(['darkgrid', 'whitegrid', 'dark', 'ticks']):
        row, col = idx // 2, idx % 2
        with sns.axes_style(style):
            sns.scatterplot(data=tips, x='total_bill', y='tip', 
                           hue='sex', ax=axes[row, col])
            axes[row, col].set_title(f'Style: {style}')
    
    plt.tight_layout()
    plt.show()
    
    # Context sizes
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    contexts = ['paper', 'notebook', 'talk', 'poster']
    
    for ax, context in zip(axes.flat, contexts):
        with sns.plotting_context(context, font_scale=1.2):
            sns.histplot(data=tips, x='total_bill', kde=True, ax=ax)
            ax.set_title(f'Context: {context}')
    
    plt.tight_layout()
    plt.show()


def color_palettes():
    """Different color palettes in Seaborn"""
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    palettes = ['deep', 'muted', 'bright', 'pastel', 'dark', 'colorblind']
    
    for ax, palette in zip(axes.flat, palettes):
        sns.set_palette(palette)
        sns.boxplot(data=tips, x='day', y='total_bill', ax=ax)
        ax.set_title(f'Palette: {palette}')
    
    plt.tight_layout()
    plt.show()


def main():
    """Run all Seaborn examples"""
    print("=== Seaborn Basics Demo ===\n")
    
    print("1. Distribution Plots")
    distribution_plots()
    
    print("2. Categorical Plots")
    categorical_plots()
    
    print("3. Regression Plots")
    regression_plots()
    
    print("4. Matrix Plots")
    matrix_plots()
    
    print("5. Multi-Plot Grids")
    multi_plot_grids()
    
    print("6. Bar Plots with Statistics")
    bar_plots_with_stats()
    
    print("7. Time Series Plots")
    time_series_plots()
    
    print("8. Style Customization")
    style_customization()
    
    print("9. Color Palettes")
    color_palettes()
    
    print("\nAll Seaborn examples completed!")


if __name__ == "__main__":
    main()