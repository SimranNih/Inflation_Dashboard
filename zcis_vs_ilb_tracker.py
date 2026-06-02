import pandas as pd

#load excel file
file_path="C:/Users/Simran Nihalani/OneDrive/Documents/Models/Inflation/Inflation_Dashboard.xlsx"

#read input sheet
df = pd.read_excel(file_path, sheet_name="ZCIS_vs_ILB_Input")

#calculate spread
df['ZCIS_ILB_Spread'] = df['ZCIS_5Y'] - df['ILB_Yield_5Y']

#generate signal
def generate_trade_signal(spread):
    if spread > 0.20:
        return "Short ZCIS vs Long ILB"
    elif spread <- 0.20:
        return "Long ZCIS vs Short ILB"
    else:
        return "Fair"
    
df['Relative_Value_Trade'] = df['ZCIS_ILB_Spread'].apply(generate_trade_signal)
#write to output file
with pd.ExcelWriter(file_path, engine='openpyxl', mode='a',if_sheet_exists='replace') as writer:
    df.to_excel(writer,sheet_name="ZCIS_vs_ILB",index=False)

print("ZCIS vs ILB Tracker updated in excel")