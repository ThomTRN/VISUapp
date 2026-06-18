import numpy.typing as npt
import numpy as np
from math import sqrt
import matplotlib.pyplot as plt
import pandas as pd
import scipy.stats as stat
import os
import sys
import sqlalchemy as sa
from sqlalchemy import text 
import pwlf


def arithmetic_mean(x: npt.NDArray[np.float64]) -> float:
    """
    Calculates the arithmetic mean

    Parameters
    ----------
    x : npt.NDArray[np.float64]
        Array of values.

    Returns
    -------
    float
        Arithmetic mean.

    """
    total_sum = 0
    for i in range(len(x)):
        total_sum += x[i]
    return total_sum / len(x)


def weighted_mean(x: npt.NDArray[np.float64], w: npt.NDArray[np.float64]) -> float:
    """
    Calculates the weighted mean

    Parameters
    ----------
    x : npt.NDArray[np.float64]
        Array of values.
    w : npt.NDArray[np.float64]
        Array of weights associated with the values.

    Returns
    -------
    float
        Weighted mean.

    """
    numerator = 0
    denominator = 0
    for i in range(len(x)):
        numerator += x[i] * w[i]
        denominator += w[i]
    return numerator / denominator


def variance(x: npt.NDArray[np.float64]) -> float:
    """
    Calculates the variance of a series of values

    Parameters
    ----------
    x : npt.NDArray[np.float64]
        Array of values.

    Returns
    -------
    float
        Variance.

    """
    total_sum = 0
    for i in range(len(x)):
        total_sum += (x[i] - arithmetic_mean(x)) ** 2
    return total_sum / len(x)


def standard_deviation(x: npt.NDArray[np.float64]) -> float:
    """
    Calculates the standard deviation of a series of values

    Parameters
    ----------
    x : npt.NDArray[np.float64]
        Array of values.

    Returns
    -------
    float
        Standard deviation.

    """
    return sqrt(variance(x))


def median(x: npt.NDArray[np.float64]) -> float:
    """
    Calculates the median of a series of values

    Parameters
    ----------
    x : npt.NDArray[np.float64]
        Array of values.

    Returns
    -------
    float
        Median.

    """
    sorted_x = x.sort()
    if len(x) % 2 == 0:
        return (sorted_x[(len(x) // 2) - 1] + sorted_x[(len(x) // 2)]) / 2
    return sorted_x[len(x) // 2]


def covariance(x: npt.NDArray[np.float64], y: npt.NDArray[np.float64]) -> float:
    """
    Calculates the covariance of two series of values

    Parameters
    ----------
    x : npt.NDArray[np.float64]
        Array of values.
    y : npt.NDArray[np.float64]
        Array of values.

    Returns
    -------
    float
        Covariance.

    """
    return arithmetic_mean(x * y) - arithmetic_mean(x) * arithmetic_mean(y)


x_test = np.array([4, 1, 3, 2])
assert arithmetic_mean(x_test) == 2.5
w_test = np.array([2, 1, 4, 2])
assert weighted_mean(x_test, w_test) == 25 / 9
# assert variance(x_test)==


# Linear Regression #
#===================#

def linear_regression(x: npt.NDArray[np.float64], y: npt.NDArray[np.float64]) -> tuple:
    """
    Given a scatter plot, this function returns:
    - the regression line using the least squares method
    - the linear correlation coefficient

    Parameters
    ----------
    x : npt.NDArray[np.float64]
        Array of values.
    y : npt.NDArray[np.float64]
        Array of values.

    Returns
    -------
    tuple
        Regression indicators (slope, intercept, correlation_coefficient).

    """
    slope = covariance(x, y) / variance(x)
    intercept = arithmetic_mean(y) - slope * arithmetic_mean(x)
    correlation_coefficient = covariance(x, y) / (standard_deviation(x) * standard_deviation(y))
    return slope, intercept, correlation_coefficient


def plot_linear_regression(slope: float, intercept: float, bound1: int, bound2: int, num_points: int):
    """
    Plots the regression line

    Parameters
    ----------
    slope : float
        Slope of the line.
    intercept : float
        Y-intercept.
    bound1 : int
        Interval lower bound.
    bound2 : int
        Interval upper bound.
    num_points : int
        Number of points in the interval.

    Returns
    -------
    None.

    """
    x_axis = np.linspace(bound1, bound2, num_points)
    y_axis = slope * x_axis + intercept
    plt.plot(x_axis, y_axis, '-r')
    plt.show()


def plot_analysis(x: npt.NDArray[np.float64], y: npt.NDArray[np.float64]):
    """
    Plots the scatter plot along with its regression line

    Parameters
    ----------
    x : npt.NDArray[np.float64]
        Dataset / scatter plot x-values.
    y : npt.NDArray[np.float64]
        Dataset / scatter plot y-values.

    Returns
    -------
    None.

    """
    plt.scatter(x, y)
    slope, intercept, r_value = linear_regression(x, y)
    plt.scatter(arithmetic_mean(x), arithmetic_mean(y))
    plt.title("y=" + str(round(slope, 2)) + " x + " + str(round(intercept, 2)) + " with R = " + str(round(r_value, 2)))
    plot_linear_regression(slope, intercept, int(min(x)), int(max(x)), 10)


def constrained_regression(x, y, x0, y0):
    """
    Calculates the linear regression by forcing the line to pass through (x0, y0).
    y - y0 = slope * (x - x0)
    """
    dx = x - x0
    dy = y - y0
    # Calculation of the optimal slope under constraint
    denominator = sum(dx**2)
    if denominator == 0:
        slope = 0
    else:
        slope = sum(dx * dy) / denominator
    intercept = y0 - slope * x0
    
    # Calculation of the classic linear correlation coefficient (r) for this segment
    _, _, r_value = linear_regression(x, y)
    return slope, intercept, r_value


server = "info-mssql-etd"
user = "etd07"
psw = "97exdweq"
database = "Eq7_BDSaeFinal"
engine = sa.create_engine(f'mssql+pymssql://{user}:{psw}@{server}/{database}')

sql = text("""SELECT COUNT(EVT_VALEUR) AS 'Nombre de sécheresse', YEAR(PRD_DATE_DEBUT) as annee FROM T_EVENEMENT_EVT as evt INNER JOIN T_PERIODE_PRD ON
evt.PRD_ID=T_PERIODE_PRD.PRD_ID AND EVT_VALEUR='Sécheresse'
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS com ON evt.GEO_ID = com.GEO_ID
    INNER JOIN T_ZONE_GEOGRAPHIQUE_GEO AS dept ON com.GEO_ID_PARENT = dept.GEO_ID
	WHERE dept.GEO_NOM = 'Gironde'
GROUP BY YEAR(PRD_DATE_DEBUT) ORDER BY YEAR(PRD_DATE_DEBUT) ASC""")

with engine.connect() as conn:
    data = pd.read_sql(sql, conn)   


a, b, c = linear_regression(data['annee'], data['Nombre de sécheresse'])
plot_linear_regression(a, b, 1989, 2024, 100)
plot_analysis(data['annee'], data['Nombre de sécheresse'])


# Extract columns as NumPy arrays
x = data['annee'].to_numpy(dtype=float)
y = data['Nombre de sécheresse'].to_numpy(dtype=float)

segments = []
start_idx = 0
n = len(x)

# Variables to store the mandatory anchor point
anchor_point_x = None
anchor_point_y = None

while start_idx < n - 1:
    best_end = start_idx + 1
    best_slope, best_intercept, best_r = 0, 0, 0
    is_valid = False
    
    for end_idx in range(start_idx + 2, n + 1):
        x_sub = x[start_idx:end_idx]
        y_sub = y[start_idx:end_idx]
        
        # If it's the first segment, standard regression
        if anchor_point_x is None:
            slope, intercept, r_value = linear_regression(x_sub, y_sub)
        # Otherwise, force the line to snap to the previous point
        else:
            slope, intercept, r_value = constrained_regression(x_sub, y_sub, anchor_point_x, anchor_point_y)
            
        if abs(r_value) >= 0.7:
            best_end = end_idx
            best_slope, best_intercept, best_r = slope, intercept, r_value
            is_valid = True
            
    if is_valid:
        # Determine the end of this segment to calculate the anchor point of the next one
        x_end_segment = x[best_end - 1]
        y_end_segment = best_slope * x_end_segment + best_intercept
        
        segments.append({
            'indices': (start_idx, best_end),
            'slope': best_slope, 'intercept': best_intercept, 'r_value': best_r
        })
        
        # The end point becomes the start point of the next segment
        anchor_point_x = x_end_segment
        anchor_point_y = y_end_segment
        start_idx = best_end - 1  
    else:
        # Force progress if no segment is sufficiently correlated
        start_idx += 1

# --- Plotting ---
plt.figure(figsize=(10, 6))
plt.scatter(x, y, color='black', zorder=5, label='Data')

colors = ['red', 'green', 'blue', 'purple', 'orange']

print("--- CONNECTED SEGMENTS FOUND ---")
for idx, seg in enumerate(segments):
    deb, fin = seg['indices']
    
    # To ensure perfect visual continuity, we plot from the start year to the end year
    x_trace = np.linspace(x[deb], x[fin-1], 100)
    y_pred = seg['slope'] * x_trace + seg['intercept']
    
    label_text = f"Segment {idx+1} : R = {seg['r_value']:.2f}"
    print(f"Segment {idx+1}: from {x[deb]} to {x[fin-1]} (R = {seg['r_value']:.2f})")
    
    plt.plot(x_trace, y_pred, color=colors[idx % len(colors)], linewidth=2.5, label=label_text)

plt.title("Continuous Piecewise Regression (Connected lines, $|R| \geq 0.7$)")
plt.xlabel("Years")
plt.ylabel("Number of droughts")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()