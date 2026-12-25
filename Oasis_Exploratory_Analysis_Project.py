import numpy as np
import pandas as pd
import sklearn
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv("neuroinformatics/data/raw/oasis_cross-sectional.csv")



df.head()
df.shape
df.info()



print(df.columns.tolist())



df = df.rename(columns={'M/F': 'sex'})



df.isnull().sum()



older_adults = df.query("Age >= 60 and CDR.notna()").copy()



older_adults["Diagnosis"] = np.where(
    older_adults["CDR"] == 0,
    "Non-demented",
    "Dementia"
)



older_adults['Diagnosis'].value_counts()



summary = older_adults.groupby('Diagnosis')[['nWBV','MMSE']].agg(['mean','std','count'])
print(summary.round(3))



plt.figure(figsize=(9,5))

sns.boxplot(data=older_adults,
    x='Diagnosis',
    y='nWBV')

sns.stripplot(data=older_adults,
              x='Diagnosis',
              y='nWBV',
              color='black',
              alpha=0.4,
              jitter=True)

plt.title("Normalized Whole Brain Volume by Diagnosis")
plt.xlabel("Clinical Group")
plt.ylabel("Normalized Whole Brain Volume")



plt.figure(figsize=(9, 5))

sns.boxplot(
    data=older_adults,
    x="Diagnosis",
    y="MMSE")

plt.title("Cognitive Performance by Diagnosis")
plt.xlabel("Clinical Group")
plt.ylabel("MMSE Score")

plt.tight_layout()
plt.show()




correlation = older_adults[['nWBV','MMSE']].corr()
print(correlation) 



sns.scatterplot(data=older_adults,x="nWBV",
    y="MMSE",
    hue="Diagnosis") 

plt.title("Brain Volume vs Cognitive Performance")
plt.xlabel("Normalized Whole Brain Volume")
plt.ylabel("MMSE Score")

plt.show()

