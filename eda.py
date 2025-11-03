import pandas as pd
from ydata_profiling import ProfileReport

df = pd.read_csv("FidelFolio_Dataset.csv")

profile = ProfileReport(df, title="eda Report", explorative=True)

profile.to_notebook_iframe()

profile.to_file("report.html")
profile.to_file("report.json")
