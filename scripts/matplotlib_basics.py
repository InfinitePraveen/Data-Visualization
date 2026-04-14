#!/usr/bin/env python3
"""
Matplotlib Basics - Core Plotting Functions
Complete reference guide for Matplotlib fundamentals
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
import warnings
warnings.filterwarnings('ignore')

# Set global styling
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 12
plt.rcParams['lines.linewidth'] = 2

# Generate sample data
np.random.seed(42)
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x) + np.random.normal(0, 0.1, 100)
categories = ['A', 'B', 'C', 'D', 'E']
values = np.random.randint(10, 100, 5)
data = np.random.randn(1000)


def basic_line_plot():
    """Simple line plot with customization"""
    fig, ax = plt.subplots()
    ax.plot(x, y1, label='sin(x)', color='blue', linewidth=2)
    ax.set_xlabel('X Axis')
    ax.set_ylabel('Y Axis')
    ax.set_title('Basic Line Plot')
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.show()


def multiple_line_plot():
    """Multiple lines with different styles"""
    fig, ax = plt.subplots()
    ax.plot(x, y1, 'b-', label='sin(x)', linewidth=2)
    ax.plot(x, y2, 'r--', label='cos(x)', linewidth=2)
    ax.plot(x, y3, 'g.', label='noisy sin(x)', markersize=2, alpha=0.5)
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_title('Multiple Line Styles')
    ax.legend(loc='best')
    ax.grid(True, linestyle=':', alpha=0.6)
    plt.tight_layout()
    plt.show()


def scatter_plot():
    """Scatter plot with customization"""
    x_scatter = np.random.randn(200)
    y_scatter = 2 * x_scatter + np.random.randn(200) * 0.5
    
    fig, ax = plt.subplots()
    scatter = ax.scatter(x_scatter, y_scatter, alpha=0.6, 
                         c=np.random.randn(200), cmap='viridis',
                         edgecolors='black', s=50)
    plt.colorbar(scatter, label='Color Value')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_title('Scatter Plot with Color Mapping')
    ax.grid(True, alpha=0.3)
    plt.show()


def bar_chart():
    """Vertical bar chart with value labels"""
    fig, ax = plt.subplots()
    bars = ax.bar(categories, values, 
                  color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
    ax.set_xlabel('Categories')
    ax.set_ylabel('Values')
    ax.set_title('Vertical Bar Chart')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}', ha='center', va='bottom')
    plt.show()


def horizontal_bar_chart():
    """Horizontal bar chart"""
    fig, ax = plt.subplots()
    ax.barh(categories, values, color='teal', edgecolor='black')
    ax.set_xlabel('Values')
    ax.set_ylabel('Categories')
    ax.set_title('Horizontal Bar Chart')
    plt.show()


def grouped_bar_chart():
    """Grouped bar chart for comparison"""
    categories = ['Group 1', 'Group 2', 'Group 3']
    values1 = [23, 45, 56]
    values2 = [28, 38, 48]
    x_pos = np.arange(len(categories))
    width = 0.35
    
    fig, ax = plt.subplots()
    bars1 = ax.bar(x_pos - width/2, values1, width, label='Series 1', color='skyblue')
    bars2 = ax.bar(x_pos + width/2, values2, width, label='Series 2', color='lightcoral')
    ax.set_xlabel('Groups')
    ax.set_ylabel('Values')
    ax.set_title('Grouped Bar Chart')
    ax.set_xticks(x_pos)
    ax.set_xticklabels(categories)
    ax.legend()
    plt.show()


def stacked_bar_chart():
    """Stacked bar chart showing composition"""
    categories = ['Q1', 'Q2', 'Q3', 'Q4']
    product_a = [20, 35, 30, 35]
    product_b = [25, 32, 34, 30]
    product_c = [15, 20, 25, 28]
    
    fig, ax = plt.subplots()
    ax.bar(categories, product_a, label='Product A', color='#FF6B6B')
    ax.bar(categories, product_b, bottom=product_a, label='Product B', color='#4ECDC4')
    ax.bar(categories, product_c, bottom=np.array(product_a)+np.array(product_b), 
           label='Product C', color='#45B7D1')
    ax.set_xlabel('Quarters')
    ax.set_ylabel('Sales')
    ax.set_title('Stacked Bar Chart - Quarterly Sales')
    ax.legend()
    plt.show()


def histogram():
    """Histogram with distribution statistics"""
    fig, ax = plt.subplots()
    n, bins, patches = ax.hist(data, bins=30, edgecolor='black', 
                                alpha=0.7, color='skyblue')
    ax.set_xlabel('Value')
    ax.set_ylabel('Frequency')
    ax.set_title('Histogram with Statistics')
    ax.axvline(data.mean(), color='red', linestyle='--', 
               linewidth=2, label=f'Mean: {data.mean():.2f}')
    ax.axvline(data.median(), color='green', linestyle='--', 
               linewidth=2, label=f'Median: {data.median():.2f}')
    ax.legend()
    plt.show()


def multiple_histograms():
    """Overlaid histograms for comparison"""
    data1 = np.random.normal(0, 1, 1000)
    data2 = np.random.normal(2, 1.5, 1000)
    
    fig, ax = plt.subplots()
    ax.hist(data1, bins=30, alpha=0.5, label='Group 1', color='blue')
    ax.hist(data2, bins=30, alpha=0.5, label='Group 2', color='orange')
    ax.set_xlabel('Value')
    ax.set_ylabel('Frequency')
    ax.set_title('Overlaid Histograms')
    ax.legend()
    plt.show()


def pie_chart():
    """Pie chart with exploded slice"""
    sizes = [25, 35, 20, 20]
    labels = ['Category A', 'Category B', 'Category C', 'Category D']
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    explode = (0.05, 0, 0, 0)
    
    fig, ax = plt.subplots()
    ax.pie(sizes, explode=explode, labels=labels, colors=colors,
           autopct='%1.1f%%', shadow=True, startangle=90)
    ax.set_title('Pie Chart with Exploded Slice')
    plt.show()


def donut_chart():
    """Donut chart (pie chart with hole)"""
    sizes = [25, 35, 20, 20]
    labels = ['Category A', 'Category B', 'Category C', 'Category D']
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    
    fig, ax = plt.subplots()
    wedges, texts, autotexts = ax.pie(sizes, labels=labels, autopct='%1.1f%%',
                                       startangle=90, colors=colors)
    centre_circle = plt.Circle((0,0), 0.70, fc='white')
    fig.gca().add_artist(centre_circle)
    ax.set_title('Donut Chart')
    plt.show()


def box_plot():
    """Box plot with multiple groups"""
    data_for_box = [np.random.normal(0, std, 100) for std in range(1, 5)]
    
    fig, ax = plt.subplots()
    bp = ax.boxplot(data_for_box, labels=['Group 1', 'Group 2', 'Group 3', 'Group 4'],
                    patch_artist=True)
    
    # Customize box colors
    colors = ['lightblue', 'lightgreen', 'lightcoral', 'lightyellow']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
    
    ax.set_xlabel('Groups')
    ax.set_ylabel('Values')
    ax.set_title('Box Plot with Custom Colors')
    plt.show()


def subplots_basic():
    """Basic 2x2 subplot grid"""
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    # Plot 1: Line plot
    axes[0, 0].plot(x, y1, 'b-')
    axes[0, 0].set_title('Line Plot')
    
    # Plot 2: Scatter plot
    x_scatter = np.random.randn(50)
    y_scatter = np.random.randn(50)
    axes[0, 1].scatter(x_scatter, y_scatter, alpha=0.6)
    axes[0, 1].set_title('Scatter Plot')
    
    # Plot 3: Bar chart
    axes[1, 0].bar(categories, values)
    axes[1, 0].set_title('Bar Chart')
    
    # Plot 4: Histogram
    axes[1, 1].hist(data, bins=30, edgecolor='black')
    axes[1, 1].set_title('Histogram')
    
    plt.tight_layout()
    plt.show()


def error_bar_plot():
    """Error bar plot showing uncertainty"""
    x_error = np.arange(5)
    y_error = np.random.randn(5)
    y_err = np.random.rand(5) * 0.5
    
    fig, ax = plt.subplots()
    ax.errorbar(x_error, y_error, yerr=y_err, fmt='o', capsize=5,
                capthick=2, elinewidth=2, markersize=8, color='darkblue')
    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_title('Error Bar Plot')
    ax.grid(True, alpha=0.3)
    plt.show()


def fill_between_plot():
    """Fill between two curves"""
    fig, ax = plt.subplots()
    ax.plot(x, y1, 'b-', label='sin(x)')
    ax.plot(x, y2, 'r-', label='cos(x)')
    ax.fill_between(x, y1, y2, where=(y1 > y2), color='green', 
                    alpha=0.3, label='sin > cos')
    ax.fill_between(x, y1, y2, where=(y1 <= y2), color='red', 
                    alpha=0.3, label='cos >= sin')
    ax.legend()
    ax.set_title('Fill Between Curves')
    ax.grid(True, alpha=0.3)
    plt.show()


def stack_plot():
    """Stack plot for cumulative data"""
    x_stack = np.arange(10)
    y_stack1 = np.random.randint(1, 10, 10)
    y_stack2 = np.random.randint(1, 10, 10)
    y_stack3 = np.random.randint(1, 10, 10)
    
    fig, ax = plt.subplots()
    ax.stackplot(x_stack, y_stack1, y_stack2, y_stack3,
                 labels=['Series 1', 'Series 2', 'Series 3'],
                 colors=['#FF6B6B', '#4ECDC4', '#45B7D1'], alpha=0.7)
    ax.set_xlabel('X')
    ax.set_ylabel('Cumulative Values')
    ax.set_title('Stack Plot')
    ax.legend(loc='upper left')
    plt.show()


def save_figure():
    """Save figure in different formats"""
    fig, ax = plt.subplots()
    ax.plot(x, y1, label='sin(x)')
    ax.set_title('Sample Plot for Saving')
    ax.legend()
    
    # Save in different formats
    plt.savefig('output_plot.png', dpi=300, bbox_inches='tight', facecolor='white')
    plt.savefig('output_plot.pdf', bbox_inches='tight')
    plt.savefig('output_plot.svg', bbox_inches='tight')
    print("Figures saved successfully!")
    plt.close()


def advanced_customization():
    """Advanced plot customization"""
    fig, ax = plt.subplots()
    ax.plot(x, y1, 'b-', linewidth=2, label='sin(x)')
    ax.plot(x, y2, 'r-', linewidth=2, label='cos(x)')
    
    # Customize spines
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_linewidth(2)
    ax.spines['bottom'].set_linewidth(2)
    
    # Customize ticks
    ax.tick_params(axis='both', which='major', labelsize=10, width=2, length=6)
    
    # Add grid
    ax.grid(True, linestyle='--', alpha=0.3)
    
    # Add annotation
    ax.annotate('Maximum', xy=(np.pi/2, 1), xytext=(3, 1.2),
                arrowprops=dict(facecolor='black', shrink=0.05))
    
    ax.set_xlabel('X Axis', fontsize=12, fontweight='bold')
    ax.set_ylabel('Y Axis', fontsize=12, fontweight='bold')
    ax.set_title('Customized Plot with Annotations', fontsize=14, fontweight='bold')
    ax.legend(loc='upper right', frameon=True, fancybox=True, shadow=True)
    plt.show()


def main():
    """Run all Matplotlib examples"""
    print("=== Matplotlib Basics Demo ===\n")
    
    print("1. Basic Line Plot")
    basic_line_plot()
    
    print("2. Multiple Line Plot")
    multiple_line_plot()
    
    print("3. Scatter Plot")
    scatter_plot()
    
    print("4. Bar Chart")
    bar_chart()
    
    print("5. Horizontal Bar Chart")
    horizontal_bar_chart()
    
    print("6. Grouped Bar Chart")
    grouped_bar_chart()
    
    print("7. Stacked Bar Chart")
    stacked_bar_chart()
    
    print("8. Histogram")
    histogram()
    
    print("9. Multiple Histograms")
    multiple_histograms()
    
    print("10. Pie Chart")
    pie_chart()
    
    print("11. Donut Chart")
    donut_chart()
    
    print("12. Box Plot")
    box_plot()
    
    print("13. Subplots")
    subplots_basic()
    
    print("14. Error Bar Plot")
    error_bar_plot()
    
    print("15. Fill Between Plot")
    fill_between_plot()
    
    print("16. Stack Plot")
    stack_plot()
    
    print("17. Save Figure")
    save_figure()
    
    print("18. Advanced Customization")
    advanced_customization()
    
    print("\nAll Matplotlib examples completed!")


if __name__ == "__main__":
    main()