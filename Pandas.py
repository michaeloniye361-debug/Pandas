#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
df = pd.read_csv("sales_data.csv")
print(df)


# In[2]:


df


# In[3]:


df.head()


# In[4]:


df.tail()


# In[5]:


df["OrderID"]


# In[8]:


df("Total sales").sum


# In[9]:


data ={
    'Name': ['Seun','Ayo','Ade','Bayo','Chinedu','Ahmed'],
    'Sex': ['M','F','M','M','M','M'],
    'Salary': [470000,420000,670000,890000,320000,100000],
    'Job': ['Project Manager','Admin','Data Scientist','Manager','Supervisor','Security']
}
data = pd.DataFrame(data)
print(data)


# In[10]:


df.info()


# In[11]:


data.info()


# In[13]:


data.describe()


# In[14]:


data.columns


# In[15]:


df.columns


# In[16]:


df.index


# In[17]:


df["Region"]


# In[19]:


len(data["Name"])


# In[21]:


data[["Sex","Salary"]]


# In[28]:


data.iloc[4][2]


# In[29]:


data[data["Salary"] > 100000]


# In[31]:


data[(data["Sex"] == 'M') & (data["Job"]== 'Manager')]


# In[33]:


data[(data["Sex"] == 'M') | (data["Job"]== 'Admin')]


# In[35]:


data[data["Name"].str.startswith('A')]


# In[36]:


data[data["Name"].str.endswith('e')]


# In[37]:


data[data['Sex'].isin(['M'])]


# In[38]:


data[~data['Sex'].isin(['M'])]


# In[47]:


data.loc[data['Sex'] == 'M','Sex'] = 'Male'
data


# In[48]:


data.loc[data['Sex'] == 'F','Sex'] = 'Female'
data


# In[49]:


df.dropna()


# In[50]:


data.groupby('Sex')['Salary'].sum()


# In[51]:


data['Salary'].sum()


# In[52]:


data.sort_values('Salary', ascending=True)


# In[54]:


data.to_csv('new_file.csv', index=True)


# In[ ]:




