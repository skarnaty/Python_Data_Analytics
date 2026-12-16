import pandas as pd


def createFiles():
    north = pd.DataFrame({"date": ["2026-10-01", "2026-10-01", "2026-10-02", "2026-10-02", "2026-10-03"],
                        "item": ["Rice 5kg", "Oil 1L", "Rice 5kg", "Dal 1kg", "Oil 1L"],
                        "amount": [420, 165, 840, 150, 330]})
    north.to_csv("sales_north.csv", index=False)
    south = pd.DataFrame({"date": ["2026-10-01", "2026-10-02", "2026-10-02", "2026-10-03"],
                        "item": ["Dal 1kg", "Rice 5kg", "Oil 1L", "Rice 5kg"],
                        "amount": [300, 420, 165, 1260]})
    with pd.ExcelWriter("sales_south.xlsx") as xl:
        pd.DataFrame([["South branch sales - October 2026"], [None]]).to_excel(xl, sheet_name="Sales", header=False, index=False)
        south.to_excel(xl, sheet_name="Sales", startrow=2, index=False)
    print("Made sales_north.csv and sales_south.xlsx")

def readFile():
    north = pd.read_csv("sales_north.csv")
    south = pd.read_excel("sales_south.xlsx", sheet_name="Sales", skiprows=2)
    north["branch"] = "North"
    south["branch"] = "South"
    both = pd.concat([north, south], ignore_index=True)
    print("North rows:", len(north), "South rows:", len(south))
    print("Stacked:", both.shape)
    print(list(both.columns))
    print(both.head())



a=input('''   Please select an option :
       1. Create Files
       2. Read File 
         ''');
a = int(a);

if(a==1):
    createFiles()
else:
    readFile()
