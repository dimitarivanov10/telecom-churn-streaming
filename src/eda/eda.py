import pandas as pd

FILE_PATH = "data/WA_Fn-UseC_-Telco-Customer-Churn.csv"
df = pd.read_csv(FILE_PATH)

print("=== 1. РАЗМЕР НА ТАБЛИЦАТА ===")
print(f"Редове (клиенти): {df.shape[0]}, Колони: {df.shape[1]}\n")

print("=== 2. КОЛОНИ И ТИПОВЕ ДАННИ ===")
print(df.dtypes)
print()

print("=== 3. СКРИТИ ЛИПСВАЩИ СТОЙНОСТИ ===")
blank_charges = df[df["TotalCharges"].str.strip() == ""]
print(f"Редове с празен TotalCharges: {len(blank_charges)}")
print(blank_charges[["customerID", "tenure", "MonthlyCharges", "TotalCharges"]])
print()

print("=== 4. РАЗПРЕДЕЛЕНИЕ НА CHURN (ЦЕЛЕВА ПРОМЕНЛИВА) ===")
print(df["Churn"].value_counts(normalize=True).mul(100).round(2).astype(str) + "%")
print()

print("=== 5. ТИПОВЕ ДОГОВОРИ И ИНТЕРНЕТ ===")
print("Contract:\n", df["Contract"].value_counts(), "\n")
print("InternetService:\n", df["InternetService"].value_counts(), "\n")

print("=== 6. ЧИСЛОВИ СТАТИСТИКИ (МИН / СРЕДНО / МАКС) ===")
df["TotalCharges_num"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
print(df[["tenure", "MonthlyCharges", "TotalCharges_num"]].describe().round(2))
print()

print("=== 7. ПРИМЕРЕН РЕД КАТО JSON (КАКТО ЩЕ ГО ПРАЩА PRODUCER-ЪТ) ===")
print(df.iloc[0].to_json(indent=2))