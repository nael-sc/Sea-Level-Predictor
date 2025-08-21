import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')
    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', marker='o', s=1)

    # Create first line of best fit
    result = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x_pred = list(range(min(df['Year']), 2051))
    y_pred = [result.slope * year + result.intercept for year in x_pred]
    plt.plot(x_pred, y_pred)
    
    # Create second line of best fit
    from_2000 = df[df['Year'] >= 2000]
    result = linregress(from_2000['Year'], from_2000['CSIRO Adjusted Sea Level'])
    x_pred = list(range(min(from_2000['Year']), 2051))
    y_pred = [result.slope * year + result.intercept for year in x_pred]
    plt.plot(x_pred, y_pred)
    
    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()