import pandas as pd


#Defining file path
file_path = "C:/Users/Simran Nihalani/OneDrive/Documents/Models/Inflation/Inflation_Dashboard.xlsx"


#load the sheets
signal_df = pd.read_excel(file_path, sheet_name="Trade_Signal")
macro_df = pd.read_excel(file_path, sheet_name="Macro_Tracker")


#selecting necessary columns from macro sheet
macro_df = macro_df[['Country','Real Policy Rate','Energy_3M_Change','CPI_Surprise']]

#merging sheets on countries
df = pd.merge(signal_df, macro_df, on='Country', how='left')

#Macro score calculation
def macro_score(row):
    score = 0
    if row['Real Policy Rate'] < 1.0:
        score += 1
    if row['Energy_3M_Change'] > 10.0:
        score += 1
    if row['CPI_Surprise'] > 0:
        score += 1
    return score

df['Macro_Score'] = df.apply(macro_score, axis=1)

#ZCIS Score Calculation 

def zcis_score(zcis):
    if zcis > 0.025:
        return 1
    elif zcis < 0.02:
        return -1
    else:
        return 0

df['ZCIS_Score'] = df['ZCIS_5Y'].apply(zcis_score)
df['Total_Score'] = df['Macro_Score'] + df['ZCIS_Score']

#Enhanced Signal logic
def enhanced_trade_signal(row):
    if row['Signal'] == 'Long ILB vs Swap' and row['Total_Score'] >= 2:
        return "Trade: Long ILB(Confirmed)"
    elif row['Signal'] == 'Short ILB vs Swap' and row['Total_Score'] <= 0:
        return "Trade: Short ILB(Confirmed)"
    else:
        return "Hold/Watch"
    
df['Enhanced_Signal'] = df.apply(enhanced_trade_signal, axis=1)

#Updating the target columns in the trade signal sheet
for col in['Macro_Score','ZCIS_Score','Total_Score','Enhanced_Signal']:
    signal_df[col] = df[col]

with pd.ExcelWriter(file_path, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
    signal_df.to_excel(writer, sheet_name="Trade_Signal", index=False)

print("Trade signal sheet updated")

    


