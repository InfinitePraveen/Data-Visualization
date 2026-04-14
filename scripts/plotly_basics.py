#!/usr/bin/env python3
"""
Plotly Basics - Interactive Data Visualization
Complete reference guide for Plotly Express and Graph Objects
"""

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Load sample datasets
tips = px.data.tips()
iris = px.data.iris()
gapminder = px.data.gapminder()
election = px.data.election()

# Generate custom data
np.random.seed(42)
dates = pd.date_range('2023-01-01', periods=100, freq='D')
df_time = pd.DataFrame({
    'date': dates,
    'value': np.random.randn(100).cumsum(),
    'category': np.random.choice(['A', 'B', 'C'], 100)
})

print("Datasets loaded!")
print(f"Tips shape: {tips.shape}")
print(f"Iris shape: {iris.shape}")
print(f"Gapminder records: {len(gapminder)}")


def basic_scatter():
    """Basic interactive scatter plot"""
    fig = px.scatter(tips, x='total_bill', y='tip', color='sex',
                     size='size', hover_data=['day', 'time'],
                     title='Tips Dataset: Total Bill vs Tip',
                     labels={'total_bill': 'Total Bill ($)', 'tip': 'Tip ($)'},
                     template='plotly_white')
    fig.show()


def line_charts():
    """Interactive line charts"""
    # Simple line chart
    fig1 = px.line(df_time, x='date', y='value', 
                   title='Time Series Line Chart',
                   template='plotly_white')
    fig1.show()
    
    # Multiple lines
    filtered_data = gapminder[gapminder['country'].isin(['USA', 'Canada', 'Mexico'])]
    fig2 = px.line(filtered_data, x='year', y='lifeExp', color='country',
                   title='Life Expectancy Over Time',
                   markers=True, line_dash='continent',
                   template='plotly_dark')
    fig2.show()


def bar_charts():
    """Interactive bar charts"""
    # Simple bar chart
    agg_data = tips.groupby('day').agg({'total_bill': 'sum'}).reset_index()
    fig1 = px.bar(agg_data, x='day', y='total_bill',
                  title='Total Bill by Day',
                  text='total_bill', color='day',
                  template='plotly_white')
    fig1.update_traces(texttemplate='%{text:.2f}', textposition='outside')
    fig1.show()
    
    # Grouped bar chart
    fig2 = px.bar(tips, x='day', y='total_bill', color='sex',
                  barmode='group', title='Grouped Bar Chart by Gender',
                  template='plotly_white')
    fig2.show()
    
    # Stacked bar chart
    fig3 = px.bar(tips, x='day', y='total_bill', color='sex',
                  barmode='stack', title='Stacked Bar Chart',
                  template='plotly_white')
    fig3.show()


def histograms():
    """Interactive histograms"""
    fig = px.histogram(tips, x='total_bill', nbins=30,
                       marginal='violin', color='sex',
                       title='Distribution of Total Bill with Violin Marginal',
                       template='plotly_white')
    fig.show()


def box_violin_plots():
    """Box and violin plots"""
    # Box plot
    fig1 = px.box(tips, x='day', y='total_bill', color='sex',
                  title='Box Plot: Total Bill by Day and Gender',
                  points='all', template='plotly_white')
    fig1.show()
    
    # Violin plot
    fig2 = px.violin(tips, x='day', y='total_bill', color='sex',
                     box=True, points='all', title='Violin Plot',
                     template='plotly_white')
    fig2.show()


def pie_donut_charts():
    """Pie and donut charts"""
    region_counts = df_time['category'].value_counts().reset_index()
    region_counts.columns = ['category', 'count']
    
    # Pie chart
    fig1 = px.pie(region_counts, values='count', names='category',
                  title='Pie Chart', hole=0, template='plotly_white')
    fig1.update_traces(textposition='inside', textinfo='percent+label')
    fig1.show()
    
    # Donut chart
    fig2 = px.pie(region_counts, values='count', names='category',
                  title='Donut Chart', hole=0.4, template='plotly_white')
    fig2.update_traces(textposition='inside', textinfo='percent+label')
    fig2.show()


def scatter_matrix_plot():
    """Scatter matrix for multiple variables"""
    fig = px.scatter_matrix(iris, dimensions=['sepal_length', 'sepal_width',
                                              'petal_length', 'petal_width'],
                            color='species', title='Scatter Matrix of Iris Features',
                            template='plotly_white')
    fig.update_traces(diagonal_visible=False)
    fig.show()


def _3d_plots():
    """3D visualizations"""
    # 3D scatter plot
    fig1 = px.scatter_3d(iris, x='sepal_length', y='sepal_width', z='petal_length',
                         color='species', size='petal_width',
                         title='3D Visualization of Iris Dataset',
                         labels={'sepal_length': 'Sepal Length',
                                'sepal_width': 'Sepal Width',
                                'petal_length': 'Petal Length'})
    fig1.show()
    
    # 3D line plot
    fig2 = px.line_3d(df_time, x='date', y='value', z='category',
                      title='3D Line Plot', template='plotly_white')
    fig2.show()


def geographic_maps():
    """Geographic visualizations"""
    # Choropleth map
    fig1 = px.choropleth(gapminder[gapminder['year'] == 2007],
                         locations='iso_alpha', color='lifeExp',
                         hover_name='country', range_color=[20, 90],
                         title='World Life Expectancy 2007',
                         color_continuous_scale='Viridis',
                         projection='natural earth')
    fig1.show()
    
    # Scatter mapbox
    fig2 = px.scatter_mapbox(election, lat='Berg', lon='Berg',
                             color='winner', size='total',
                             hover_name='district', zoom=6,
                             title='Election Results Map',
                             mapbox_style='open-street-map')
    fig2.update_layout(height=600)
    fig2.show()


def animated_plots():
    """Animated visualizations"""
    # Animated scatter plot
    fig1 = px.scatter(gapminder, x='gdpPercap', y='lifeExp', size='pop',
                      color='continent', hover_name='country',
                      animation_frame='year', animation_group='country',
                      log_x=True, size_max=60,
                      range_x=[100, 100000], range_y=[20, 90],
                      title='Global Development Over Time (1952-2007)')
    fig1.show()
    
    # Animated bar chart
    fig2 = px.bar(gapminder[gapminder['year'].isin([1952, 1967, 1982, 1997, 2007])],
                  x='continent', y='pop', color='continent',
                  animation_frame='year', range_y=[0, 3.5e9],
                  title='Population Growth by Continent')
    fig2.show()


def graph_objects_basics():
    """Using Plotly Graph Objects for advanced customization"""
    # Basic GO figure
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(x=df_time['date'], y=df_time['value'],
                             mode='lines+markers',
                             name='Time Series',
                             line=dict(color='royalblue', width=2),
                             marker=dict(size=6, color='red', symbol='circle')))
    
    fig.add_hline(y=df_time['value'].mean(), line_dash='dash',
                  line_color='green', annotation_text='Mean')
    
    fig.update_layout(title='Custom Graph Objects Plot',
                      xaxis_title='Date',
                      yaxis_title='Value',
                      hovermode='x unified',
                      template='plotly_white',
                      legend=dict(x=0.02, y=0.98, bgcolor='rgba(255,255,255,0.8)'))
    fig.show()


def dual_axis_plot():
    """Plot with secondary y-axis"""
    fig = make_subplots(specs=[[{"secondary_y": True}]])
    
    # Primary axis
    fig.add_trace(go.Scatter(x=df_time['date'], y=df_time['value'],
                             name='Primary Value',
                             line=dict(color='blue', width=2)),
                  secondary_y=False)
    
    # Secondary axis
    fig.add_trace(go.Scatter(x=df_time['date'], y=df_time['value'].cumsum(),
                             name='Cumulative Sum',
                             line=dict(color='red', width=2, dash='dash')),
                  secondary_y=True)
    
    fig.update_xaxes(title_text='Date')
    fig.update_yaxes(title_text='Primary Value', secondary_y=False)
    fig.update_yaxes(title_text='Cumulative Sum', secondary_y=True)
    fig.update_layout(title='Dual Y-Axis Plot', template='plotly_white')
    fig.show()


def subplots_dashboard():
    """Creating subplots dashboard"""
    fig = make_subplots(rows=2, cols=2,
                        subplot_titles=('Scatter Plot', 'Histogram',
                                       'Bar Chart', 'Box Plot'),
                        specs=[[{'type': 'scatter'}, {'type': 'histogram'}],
                               [{'type': 'bar'}, {'type': 'box'}]])
    
    # Scatter plot
    fig.add_trace(go.Scatter(x=tips['total_bill'], y=tips['tip'],
                             mode='markers', marker=dict(color='blue', size=8)),
                  row=1, col=1)
    
    # Histogram
    fig.add_trace(go.Histogram(x=tips['total_bill'], nbinsx=20,
                               marker_color='lightgreen'),
                  row=1, col=2)
    
    # Bar chart
    bill_by_day = tips.groupby('day')['total_bill'].mean()
    fig.add_trace(go.Bar(x=bill_by_day.index, y=bill_by_day.values,
                         marker_color='coral'),
                  row=2, col=1)
    
    # Box plot
    fig.add_trace(go.Box(y=tips['tip'], boxmean='sd',
                         marker_color='purple'),
                  row=2, col=2)
    
    fig.update_layout(height=800, showlegend=False,
                      title_text='Interactive Dashboard',
                      template='plotly_white')
    fig.show()


def statistical_charts():
    """Specialized statistical charts"""
    # Parallel coordinates
    fig1 = px.parallel_coordinates(iris, color='species_id',
                                   dimensions=['sepal_length', 'sepal_width',
                                              'petal_length', 'petal_width'],
                                   title='Parallel Coordinates Plot',
                                   color_continuous_scale=px.colors.diverging.Tealrose)
    fig1.show()
    
    # Density contour
    fig2 = px.density_contour(tips, x='total_bill', y='tip',
                              title='Density Contour: Total Bill vs Tip',
                              marginal_x='histogram', marginal_y='histogram',
                              template='plotly_white')
    fig2.show()
    
    # Sunburst chart
    df_sunburst = pd.DataFrame({
        'category': ['A', 'A', 'B', 'B', 'C', 'C'],
        'subcategory': ['X', 'Y', 'X', 'Y', 'X', 'Y'],
        'value': [30, 20, 25, 15, 20, 10]
    })
    fig3 = px.sunburst(df_sunburst, path=['category', 'subcategory'],
                       values='value', title='Sunburst Chart')
    fig3.update_layout(template='plotly_white')
    fig3.show()


def save_visualizations():
    """Save interactive visualizations"""
    fig = px.scatter(tips, x='total_bill', y='tip', color='sex',
                     title='Sample Plot for Saving')
    
    # Save as HTML (interactive)
    fig.write_html('plotly_sample.html')
    
    # Save as static image (requires kaleido)
    try:
        fig.write_image('plotly_sample.png')
        print("Image saved successfully!")
    except Exception as e:
        print(f"Image saving requires kaleido package: {e}")
    
    print("HTML file saved: plotly_sample.html")


def main():
    """Run all Plotly examples"""
    print("=== Plotly Basics Demo ===\n")
    
    print("1. Basic Scatter Plot")
    basic_scatter()
    
    print("2. Line Charts")
    line_charts()
    
    print("3. Bar Charts")
    bar_charts()
    
    print("4. Histograms")
    histograms()
    
    print("5. Box and Violin Plots")
    box_violin_plots()
    
    print("6. Pie and Donut Charts")
    pie_donut_charts()
    
    print("7. Scatter Matrix")
    scatter_matrix_plot()
    
    print("8. 3D Plots")
    _3d_plots()
    
    print("9. Geographic Maps")
    geographic_maps()
    
    print("10. Animated Plots")
    animated_plots()
    
    print("11. Graph Objects Basics")
    graph_objects_basics()
    
    print("12. Dual Axis Plot")
    dual_axis_plot()
    
    print("13. Subplots Dashboard")
    subplots_dashboard()
    
    print("14. Statistical Charts")
    statistical_charts()
    
    print("15. Save Visualizations")
    save_visualizations()
    
    print("\nAll Plotly examples completed!")


if __name__ == "__main__":
    main()