import pandas as pd

df = pd.read_csv("c:\\Users\\noman.000\\OneDrive\\Desktop\\Aamena\\python-Internship\\day11\\csv-task\\marks.csv")

avg_maths = df['Maths'].mean()
print(f"Average marks in Maths: {avg_maths}")

topper_index = df['Maths'].idxmax()
topper = df.loc[topper_index]
filtered_df = df[df['Maths'] > 80]

print(filtered_df)
print("\nTopper in Maths:")
print(topper)