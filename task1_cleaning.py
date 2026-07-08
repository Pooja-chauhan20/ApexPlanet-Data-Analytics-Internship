import pandas as pd

print("--- Task 1: Data Cleaning Started ---")

# 1. Data Load Karna
file_name = 'ApexPlanet_DataAnalytics_Dataset.xlsx'
df = pd.read_excel(file_name)

print("\n[INFO] Data Successfully Load Ho Gaya Hai!")
print("Total Rows and Columns:", df.shape)

# 2. Shuru ki 5 rows dekhna (Jo pichli baar miss ho gaya tha)
print("\n--- Shuru ki 5 Rows ---")
print(df.head())

# 3. Data Cleaning: Duplicates Hatana
duplicates = df.duplicated().sum()
if duplicates > 0:
    df = df.drop_duplicates()
    print(f"\n[CLEANING] {duplicates} duplicate rows hata di gayi hain.")
else:
    print("\n[CLEANING] Data mein koi duplicate row nahi mili.")

# 4. Data Cleaning: Missing Values Handle Karna
for col in df.columns:
    if df[col].dtype == 'object':  # Text wale columns ke liye
        df[col] = df[col].fillna('Unknown')
    else:  # Numbers wale columns ke liye
        df[col] = df[col].fillna(0)
print("[CLEANING] Missing values ko theek kar diya gaya hai.")

# 5. Final Cleaned Data Save Karna
output_file = 'Cleaned_Dataset_Task1.csv'
df.to_csv(output_file, index=False)
print(f"\n[SUCCESS] Aapka saaf kiya hua data '{output_file}' ke naam se aapke folder mein save ho gaya hai!")