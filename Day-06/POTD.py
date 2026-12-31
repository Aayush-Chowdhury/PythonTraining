import pandas as pd

rows = [
    {"id": "O1", "value": 698.0},
    {"id": "O2", "value": 450.0},
    {"id": "O3", "value": 1909.95},
    {"id": "O4", "value": 320.0},
    {"id": "O5", "value": 698.0}
]

df = pd.DataFrame(rows)

sorted_df = df.sort_values(
    ["value", "id"],
    ascending=[False, True]
)

top_three_df = sorted_df.head(3)

print("\nUsing pandas sort_values():")

print(top_three_df)
