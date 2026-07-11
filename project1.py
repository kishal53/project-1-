"""
Air Quality Analysis - Final Project
Dataset: AirQualityUCI.csv (UCI Machine Learning Repository)

A menu-driven program (using match-case) to explore pollution trends
and their relationship with weather conditions.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ------------------------------------------------------------
# 1. LOAD AND CLEAN DATA
# ------------------------------------------------------------
def load_data():
    df = pd.read_csv('AirQualityUCI.csv', sep=';', decimal=',')

    # Drop empty unnamed columns (caused by trailing ;; in the file)
    df = df.drop(columns=[c for c in df.columns if 'Unnamed' in c])

    # Drop fully empty rows (trailing blank lines in the file)
    df = df.dropna(how='all')

    # Replace the -200 missing-value placeholder with NaN
    df = df.replace(-200, np.nan)
    df = df.replace(-200.0, np.nan)

    # Combine Date + Time into a single datetime column
    df['DateTime'] = pd.to_datetime(
        df['Date'] + ' ' + df['Time'].str.replace('.', ':', regex=False),
        format='%d/%m/%Y %H:%M:%S'
    )
    df = df.sort_values('DateTime').reset_index(drop=True)

    # Drop NMHC(GT) - mostly missing values, not usable
    if 'NMHC(GT)' in df.columns:
        df = df.drop(columns=['NMHC(GT)'])

    # Manually listed numeric columns (instead of select_dtypes)
    numeric_cols = ['CO(GT)', 'PT08.S1(CO)', 'C6H6(GT)', 'PT08.S2(NMHC)',
                     'NOx(GT)', 'PT08.S3(NOx)', 'NO2(GT)', 'PT08.S4(NO2)',
                     'PT08.S5(O3)', 'T', 'RH', 'AH']

    # Fill missing values using the column mean (instead of interpolate/ffill/bfill)
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].mean())

    # Manually created lookup lists (instead of day_name() / month_name())
    months_list = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    weekdays_list = ['Monday', 'Tuesday', 'Wednesday', 'Thursday',
                     'Friday', 'Saturday', 'Sunday']

    df['Hour'] = df['DateTime'].dt.hour
    df['Month'] = df['DateTime'].dt.month.apply(lambda m: months_list[m - 1])
    df['DayOfWeek'] = df['DateTime'].dt.weekday.apply(lambda d: weekdays_list[d])
    df['Date_only'] = df['DateTime'].dt.date

    return df


# ------------------------------------------------------------
# 2. ANALYSIS / VISUALIZATION FUNCTIONS
# ------------------------------------------------------------
def daily_trend(df):
    """Daily average CO and Benzene concentration (groupby instead of resample)."""
    daily = df.groupby('Date_only')[['CO(GT)', 'C6H6(GT)']].mean()

    plt.figure(figsize=(14, 5))
    plt.plot(daily.index, daily['CO(GT)'], label='CO (mg/m3)', color='crimson')
    plt.plot(daily.index, daily['C6H6(GT)'], label='Benzene (ug/m3)', color='steelblue')
    plt.title('Daily Average CO and Benzene Concentration Over Time')
    plt.xlabel('Date')
    plt.ylabel('Concentration')
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()


def monthly_trend(df):
    """Monthly average pollutant levels (groupby('Month') instead of to_period)."""
    months_order = ['January', 'February', 'March', 'April', 'May', 'June',
                     'July', 'August', 'September', 'October', 'November', 'December']

    monthly = df.groupby('Month')[['CO(GT)', 'NOx(GT)', 'NO2(GT)', 'C6H6(GT)']].mean()
    monthly = monthly.reindex([m for m in months_order if m in monthly.index])

    x = list(range(len(monthly.index)))
    width = 0.2

    plt.figure(figsize=(14, 6))
    plt.bar([i - 1.5 * width for i in x], monthly['CO(GT)'], width=width, label='CO')
    plt.bar([i - 0.5 * width for i in x], monthly['NOx(GT)'], width=width, label='NOx')
    plt.bar([i + 0.5 * width for i in x], monthly['NO2(GT)'], width=width, label='NO2')
    plt.bar([i + 1.5 * width for i in x], monthly['C6H6(GT)'], width=width, label='C6H6')
    plt.xticks(x, monthly.index, rotation=45)
    plt.title('Monthly Average Pollutant Concentrations')
    plt.xlabel('Month')
    plt.ylabel('Average Concentration')
    plt.legend(title='Pollutant')
    plt.tight_layout()
    plt.show()


def hourly_trend(df):
    """Average pollution levels by hour of the day."""
    hourly = df.groupby('Hour')[['CO(GT)', 'NOx(GT)', 'NO2(GT)']].mean()

    plt.figure(figsize=(12, 5))
    plt.plot(hourly.index, hourly['CO(GT)'], marker='o', label='CO')
    plt.plot(hourly.index, hourly['NOx(GT)'], marker='o', label='NOx')
    plt.plot(hourly.index, hourly['NO2(GT)'], marker='o', label='NO2')
    plt.title('Average Pollutant Levels by Hour of the Day')
    plt.xlabel('Hour (24-hr format)')
    plt.ylabel('Average Concentration')
    plt.xticks(range(0, 24))
    plt.legend(title='Pollutant')
    plt.tight_layout()
    plt.show()
    print("shown")

def weekday_trend(df):
    """Average pollution levels by day of the week."""
    order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    weekday = df.groupby('DayOfWeek')[['CO(GT)', 'NOx(GT)']].mean().reindex(order)

    x = list(range(len(order)))
    width = 0.35

    plt.figure(figsize=(10, 5))
    plt.bar([i - width / 2 for i in x], weekday['CO(GT)'], width=width, label='CO', color='darkorange')
    plt.bar([i + width / 2 for i in x], weekday['NOx(GT)'], width=width, label='NOx', color='teal')
    plt.xticks(x, order, rotation=45)
    plt.title('Average CO and NOx Levels by Day of the Week')
    plt.xlabel('Day of Week')
    plt.ylabel('Average Concentration')
    plt.legend()
    plt.tight_layout()
    plt.show()


def correlation_heatmap(df):
    """Correlation between pollutants and weather variables."""
    corr_cols = ['CO(GT)', 'C6H6(GT)', 'NOx(GT)', 'NO2(GT)', 'T', 'RH', 'AH']
    corr = df[corr_cols].corr()

    plt.figure(figsize=(9, 7))
    sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', square=True)
    plt.title('Correlation Between Pollutants and Weather Variables')
    plt.tight_layout()
    plt.show()


def temp_vs_benzene(df):
    """Temperature vs Benzene concentration (full dataset, plain scatter)."""
    plt.figure(figsize=(8, 6))
    plt.scatter(df['T'], df['C6H6(GT)'], alpha=0.3, color='darkgreen')
    plt.title('Temperature vs Benzene Concentration')
    plt.xlabel('Temperature (deg C)')
    plt.ylabel('Benzene C6H6 (ug/m3)')
    plt.tight_layout()
    plt.show()


def humidity_vs_co(df):
    """Relative Humidity vs CO concentration (full dataset, plain scatter)."""
    plt.figure(figsize=(8, 6))
    plt.scatter(df['RH'], df['CO(GT)'], alpha=0.3, color='indigo')
    plt.title('Relative Humidity vs CO Concentration')
    plt.xlabel('Relative Humidity (%)')
    plt.ylabel('CO (mg/m3)')
    plt.tight_layout()
    plt.show()


def pollutant_histograms(df):
    """Distribution of CO, NOx and Benzene (plain histograms, no KDE)."""
    plt.figure(figsize=(6, 4))
    plt.hist(df['CO(GT)'], bins=30, color='crimson')
    plt.title('CO Distribution')
    plt.xlabel('CO (mg/m3)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(6, 4))
    plt.hist(df['NOx(GT)'], bins=30, color='teal')
    plt.title('NOx Distribution')
    plt.xlabel('NOx')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(6, 4))
    plt.hist(df['C6H6(GT)'], bins=30, color='steelblue')
    plt.title('Benzene Distribution')
    plt.xlabel('C6H6')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.show()


def pairwise_scatters(df):
    """Individual scatter plots (instead of seaborn pairplot)."""
    pairs = [('CO(GT)', 'NOx(GT)'), ('CO(GT)', 'T'), ('CO(GT)', 'RH'),
             ('NOx(GT)', 'T'), ('NOx(GT)', 'RH'), ('T', 'RH')]
    colors = ['crimson', 'darkorange', 'teal', 'indigo', 'darkgreen', 'steelblue']

    for (x_col, y_col), color in zip(pairs, colors):
        plt.figure(figsize=(6, 5))
        plt.scatter(df[x_col], df[y_col], alpha=0.3, color=color)
        plt.title(f'{x_col} vs {y_col}')
        plt.xlabel(x_col)
        plt.ylabel(y_col)
        plt.tight_layout()
        plt.show()


def summary_statistics(df):
    """Print descriptive statistics for key columns."""
    key_cols = ['CO(GT)', 'C6H6(GT)', 'NOx(GT)', 'NO2(GT)', 'T', 'RH', 'AH']
    print(df[key_cols].describe().round(2))


# ------------------------------------------------------------
# 3. MENU-DRIVEN MAIN PROGRAM (match-case)
# ------------------------------------------------------------
def show_menu():
    print("\n===== AIR QUALITY ANALYSIS MENU =====")
    print("1. Daily Average CO & Benzene Trend")
    print("2. Monthly Average Pollutant Levels")
    print("3. Hourly Average Pollution Pattern")
    print("4. Average Pollution by Day of Week")
    print("5. Correlation Heatmap (Pollutants vs Weather)")
    print("6. Temperature vs Benzene Scatter Plot")
    print("7. Humidity vs CO Scatter Plot")
    print("8. Pollutant Distribution Histograms")
    print("9. Pairwise Scatter Plots")
    print("10. Show Summary Statistics")
    print("0. Exit")


def main():
    print("Loading and cleaning data, please wait...")
    df = load_data()
    print("Data ready! Total records:", len(df))

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        match choice:
            case '1':
                daily_trend(df)
            case '2':
                monthly_trend(df)
            case '3':
                hourly_trend(df)
            case '4':
                weekday_trend(df)
            case '5':
                correlation_heatmap(df)
            case '6':
                temp_vs_benzene(df)
            case '7':
                humidity_vs_co(df)
            case '8':
                pollutant_histograms(df)
            case '9':
                pairwise_scatters(df)
            case '10':
                summary_statistics(df)
            case '0':
                print("Exiting program. Goodbye!")
                break
            case _:
                print("Invalid choice, please try again.")


if __name__ == '__main__':
    main()