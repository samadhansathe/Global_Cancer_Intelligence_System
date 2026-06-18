# Export cleaned dataset to Excel

df.to_excel(
    "../data/cancer_analysis.xlsx",
    index=False
)

print("Excel File Exported Successfully 😄")