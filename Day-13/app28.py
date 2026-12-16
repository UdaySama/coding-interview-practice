import pandas as pd
import missingno as msno
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Name":["Amey", None, "C", "D", None],
    "Age":[25, 20,None, 30, 22 ],
    "Salary":[None, 30000, None, 45000, 50000],
    "City":["Delhi", "Mumbai", None, "Pune", "Kolhapur"]
})

msno.matrix(df)
plt.title("Missing Data Analysis")
plt.show()