import pandas as pd

df = pd.DataFrame({
    "Name":["Jason","Lucia","Tonny","Cal","Brain"],
    "Practice_hrs":[1,2,3,4,5],
    "Kills":[31,30,15,20,14],
    "Deaths":[2,1,5,3,4],
    "Matches":[6,6,8,4,8],
    "City":["Miami","Miami","Vice City","Vice City","Vice City"]
})

print("====KD/Avg Kills====")
df["KD_Ratio"] = df["Kills"] / df["Deaths"]
df["Avg_Kills"] = df["Kills"] / df["Matches"]
print(df)

print("====Rank====")
def rank(kills):
    if kills >=30:
        return "Pro"
    elif kills >=20:
        return "Average"
    else:
        return "Noob"
    
df["Rank"] = df["Kills"].apply(rank)
print(df[["Name", "Kills", "Rank"]])

print("====Prediction====")
avg_per_hour = df["Kills"].sum() / df["Practice_hrs"].sum()
print("1 Hour Practice =", avg_per_hour, "Kills")
print("6 Hours Practice =", avg_per_hour * 6, "Kills")

print("\n==== Winner City ====")
print(df.groupby("City")["Kills"].mean())