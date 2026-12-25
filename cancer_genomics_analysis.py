#!/usr/bin/env python
# coding: utf-8

# In[8]:


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm
import sklearn

print("All libraries loaded successfully!")


# In[9]:


import os
print(os.getcwd())


# In[10]:


df = pd.read_csv("TCGA_dataset.tsv", sep="\t")

display(df.head())


# In[11]:


print(df.shape)


# In[12]:


df.columns.tolist()[:15]


# In[13]:


df.info()


# In[14]:


import os

folder = os.path.expanduser("~/cancer_genomics")
print(os.listdir(folder))


# In[15]:


df = pd.read_csv(os.path.join(folder, "TCGA_dataset.tsv"),
    sep="\t"
)


# In[16]:


print(df.shape)
display(df.head())
print(df.info())


# In[17]:


# Check whether the sample columns are identical
print("Are sample IDs identical:", df["sample"].equals(df["samples"]))

# Count missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check sample types
print("\nTCGA sample types:")
print(df["sample"].str.split("-").str[3].value_counts())

# Summary statistics for gene expression
print("\nGene expression statistics:")
display(df[["BRCA1", "ERBB2"]].describe())


# In[18]:


# Remove the duplicate sample ID column
clean = df.drop(columns=["samples"]).copy()

# Extract the TCGA sample typw
clean["sample_type"] = clean["sample"].str.split("-").str[3].str[:2]

#Keep primary tumors and normal tissue
comparison = clean[
    clean["sample_type"].isin(["01", "11"])
].copy()

# Give sample types readable labels
comparison['sample_type'] = comparison['sample_type'].map({
    "01": "Tumor",
    "11": "Normal"})

# Check sample counts
print(comparison['sample_type'].value_counts())

# Check missing expression values
print("\nMissing values:")
print(comparison[["BRCA1", "ERBB2"]].isnull().sum())


# In[22]:


fig,axes = plt.subplots(1,2, figsize=(12,5))

sns.boxplot(data=comparison,
    x="sample_type",
    y="BRCA1",
    order=["Normal", "Tumor"],
    ax=axes[0])

axes[0].set_title("BRCA1 Expression")
axes[0].set_xlabel("Sample Type")
axes[0].set_ylabel("Expression Level")

sns.boxplot(
    data=comparison,
    x="sample_type",
    y="ERBB2",
    order=["Normal", "Tumor"],
    ax=axes[1]
)

axes[1].set_title("ERBB2 Expression")
axes[1].set_xlabel("Sample Type")
axes[1].set_ylabel("Expression Level")

plt.tight_layout()
plt.show()

