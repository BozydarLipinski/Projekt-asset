import pandas as pd

df = pd.read_csv(
    "/Users/bozydarlipinski/Desktop/F-F_Research_Data_Factors-2.csv",
    sep=",",          # just a plain comma
    skiprows=2,      # skip the description rows
    header=0,          # first non-skipped row becomes header
    index_col=0
)

# clean column names (remove leading/trailing spaces)
df.columns = df.columns.str.strip()

# sometimes Fama-French files have an unnamed empty column
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# take the subset you want
subset = df.iloc[996:1108]   # slice is exclusive, so 1107 is included

print(subset)

# export subset to CSV
subset.to_csv("test2.csv", index=False)