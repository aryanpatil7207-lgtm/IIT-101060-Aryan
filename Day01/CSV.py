
import pandas as pd
df = pd.read_csv("/Users/aryan/Downloads/Products.csv")
print("Product Details:")
print(df)

print("\nEach Product:")
for index, row in df.iterrows():
    print(row.to_string())

    print("\nTotal Rows:", len(df))

    print("Products priced above 500:")
    print(len(df[df["Price"] > 500]))

    print("Average Price:", df["Price"].mean())

    category = input("ENter Category :")
    print(df[df["Category"] == category])

    print("Total Quantity:", df["Quantity"].sum())