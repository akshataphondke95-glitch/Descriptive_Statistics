#!/usr/bin/env python
# coding: utf-8
# Cardio Good Fitness Case Study - Descriptive Statistics.

The market research team at AdRight is assigned the task to identify the profile of the typical customer for each treadmill product offered by CardioGood Fitness. The market research team decides to investigate whether there are differences across the product lines with respect to customer characteristics. The team decides to collect data on individuals who purchased a treadmill at a CardioGoodFitness retail store during the prior three months. The data are stored in the CardioGoodFitness.csv file.

The team identifies the following customer variables to study: 1. product purchased, TM195, TM498, or TM798; 
2.gender; 
3. age, in years; 
4. education, in years; 
5. relationship status, single or partnered; 
6. annual household income ; 
7. average number of times the customer plans to use the treadmill each week; 
8. average number of miles the customer expects to walk/run each week; 
9. and self-rated fitness on an 1-to-5 scale, where 1 is poor shape and 5 is excellent shape. 

Perform descriptive analytics to create a customer profile for each CardioGood Fitness treadmill product line.
# In[1]:


import pandas as pd
import numpy as np


# In[2]:


DF=pd.read_csv("G:/My Drive/data scientist/statistics/CardioGoodFitness.csv")


# In[3]:


DF


# In[4]:


DF.describe(include="all")


# In[5]:


DF.info()


# In[6]:


import matplotlib.pyplot as plt
get_ipython().run_line_magic('matplotlib', 'inline')
DF.hist(figsize=(20,20))


# In[7]:


import seaborn as sns
sns.boxplot(x="Gender", y="Age", data=DF)


# In[8]:


pd.crosstab(DF["Product"],DF["MaritalStatus"])


# In[9]:


sns.countplot(x='Product', hue='Gender', data=DF)


# In[10]:


pd.pivot_table(DF, index=['Product', 'Gender'],
              columns=['MaritalStatus'], aggfunc=len)


# In[11]:


sns.pairplot(DF)


# In[12]:


DF['Age'].std()


# In[13]:


DF['Age'].mean()


# In[14]:


sns.distplot(DF['Age'])


# In[15]:


DF.hist(by='Gender', column='Age')


# In[16]:


DF.hist(by='Gender', column='Income')


# In[17]:


DF.hist(by='Gender', column='Miles')


# In[18]:


DF.hist(by='Gender', column='Miles', figsize=(20, 20))


# In[19]:


corr=DF.corr()
corr


# In[20]:


sns.heatmap(corr, annot=True)


# In[21]:


#Simple linear Regression

#Load function from sklearn
from sklearn import linear_model

#create linear regression object
regr=linear_model.LinearRegression()

y=DF['Miles']
x=DF[['Usage', 'Fitness']]

#Train the model using the training set
regr.fit(x,y)


# In[22]:


regr.coef_


# In[23]:


regr.intercept_


# In[24]:


#Miles Predicted = -56.74 + 20.21*Usage+27.20*fitness


# In[25]:


DF.Miles


# In[26]:


DF.Miles.mean()


# In[27]:


DF.Miles.std()


# In[28]:


DF.Miles.var()


# In[29]:


DF.cov()


# In[30]:


DF.Usage.var()


# In[31]:


42.71/1.1767


# In[32]:


DF.mean()


# In[33]:


#miles-b*Usage
103.19-36.29*3.455


# In[ ]:




