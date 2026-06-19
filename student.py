import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv(r"marks.csv")
#calculate total
df["TOTAL"]=df["SCIENCE"]+df["MATHS"]+df["ENGLISH"]
condition=[
    df["TOTAL"]>=145,
    df["TOTAL"]>=100,
]
choice=["A","B"]
#grade
df["GRADE"]=np.select(condition,choice,default="C")
#percentage
df["PERCENTAGE"]=(df["TOTAL"]/180)*100
# resuls=pass or faill
df["RESULT"]=np.where(df["TOTAL"]>=100,"PASS","FAIL")
print(df)
#top marks
anlysr=df[df["TOTAL"]==df["TOTAL"].max()]
print(f"{anlysr['NAME'].iloc[0]}, YOU ARE THE TOPPER!")
#low marks
anlysr=df[df["TOTAL"]==df["TOTAL"].min()]
print(f"{anlysr['NAME'].iloc[0]}, YOU GOT THE LOWEST MARKS. TRY AGAIN NEXT TIME.")
#calculate avg
Avarage_Total=df["TOTAL"].mean()
print(f"Class Average Marks:{Avarage_Total:2f}")
#top 3 students
print(df["RESULT"].value_counts())
top3 = df.nlargest(3, "TOTAL")
print(top3[["NAME" ,"TOTAL"]])
#results save in new csv file
df.to_csv("student_result_analysis.csv", index=False)
print("Results saved successfully!")
#vISUALIZATION
plt.figure(figsize=(8,5))
plt.bar(df["NAME"], df["TOTAL"])
plt.xlabel("Students")
plt.ylabel("Total Marks")
plt.title("Student Performance Analysis")
plt.xticks(rotation=45)
plt.show()

