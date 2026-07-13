import pandas as pd
load_df=pd.read_csv('students(1).csv')
load_df
load_df['Total']=load_df['Maths']+load_df['Physics']+load_df['English']

load_df['Percentage']=(load_df["Total"])/300*100

grades=[]
for percentage in load_df['Percentage']:
    if(percentage>=90):
        grades.append('A+')
    elif(percentage>=80 and percentage<90):
        grades.append('A')
    elif(percentage>=70 and percentage<80):
        grades.append('B')
    elif(percentage>=60 and percentage<70):
        grades.append('C')
    elif(percentage>=40 and percentage<60):
        grades.append('D')
    else:
        grades.append('F')
load_df['Grade']=grades
result=[]

for percentage in load_df['Percentage']:
    if(percentage>=40):
        result.append('pass')
    else:
        result.append('fail')
load_df["Result"] = result
load_df = load_df.sort_values("Percentage", ascending=False)
load_df = load_df.reset_index(drop=True)
load_df["Rank"] = range(1, load_df.shape[0] + 1)
print(load_df)
load_df.to_csv("report_card.csv", index=False)


