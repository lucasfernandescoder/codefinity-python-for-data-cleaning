import pandas as pd

def detect_outliers_iqr(series: pd.Series) -> pd.Series:
    # Your code here
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    return (series < lower_bound) |(series > upper_bound)

# Example usage:
data = {
    "score": [10, 12, 13, 14, 15, 16, 17, 18, 100, 110]
}
df = pd.DataFrame(data)
outliers = detect_outliers_iqr(df["score"])
print(outliers)
