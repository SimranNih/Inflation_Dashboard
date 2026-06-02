import pandas as pd
from openpyxl import load_workbook

#load workbook and read relevant sheets
file_path="C:/Users/Simran Nihalani/OneDrive/Documents/Models/Inflation/Inflation_Dashboard.xlsx"
nominal_ilb_df=pd.read_excel(file_path,sheet_name="Input_Nominal_ILB")
zcis_df=pd.read_excel(file_path,sheet_name="Input_ZCIS")

#Merge datasets on Country
df=pd.merge(nominal_ilb_df,zcis_df, on="Country")

#Calculate breakeven inflation(BEI)
df['BEI_5Y'] = df['Nominal_5Y'] - df['ILB_Yield_5Y']

#Compare with ZCIS and generate potential trade signal
df['Spread'] = df['ZCIS_5Y'] - df['BEI_5Y']
df['Signal'] = df['Spread'].apply(lambda x: "Long ILB vs ZCIS" if x > 0.20 else ("Short ILB vs ZCIS" if x < -0.20 else "Neutral"))

#select columns for ouput
output_df = df[['Country','BEI_5Y','ZCIS_5Y','Spread','Signal']]

# load workbook and write to BEI_Output sheet
book = load_workbook(file_path)
with pd.ExcelWriter(file_path,engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
    output_df.to_excel(writer, sheet_name="BEI_Output", index=False)

print("Breakeven Spread Analysis updated in 'BEI_Output' sheet.")    
