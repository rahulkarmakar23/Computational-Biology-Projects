#!/usr/bin/env python
# coding: utf-8

# In[3]:


import numpy as np
import pandas as pd
import sklearn
import matplotlib.pyplot as plt
import seaborn as sns


# In[4]:


df = pd.read_csv("neuroinformatics/data/raw/oasis_cross-sectional.csv")


# In[5]:


df.head()
df.shape
df.info()


# In[6]:


print(df.columns.tolist())


# In[7]:


df = df.rename(columns={'M/F': 'sex'})


# In[8]:


df.isnull().sum()


# In[9]:


older_adults = df.query("Age >= 60 and CDR.notna()").copy()


# In[10]:


older_adults["Diagnosis"] = np.where(
    older_adults["CDR"] == 0,
    "Non-demented",
    "Dementia"
)


# In[11]:


older_adults['Diagnosis'].value_counts()


# In[12]:


summary = older_adults.groupby('Diagnosis')[['nWBV','MMSE']].agg(['mean','std','count'])
print(summary.round(3))


# In[13]:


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


# In[14]:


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


# In[15]:


correlation = older_adults[['nWBV','MMSE']].corr()
print(correlation) 


# In[16]:


sns.scatterplot(data=older_adults,x="nWBV",
    y="MMSE",
    hue="Diagnosis") 

plt.title("Brain Volume vs Cognitive Performance")
plt.xlabel("Normalized Whole Brain Volume")
plt.ylabel("MMSE Score")

plt.show()

