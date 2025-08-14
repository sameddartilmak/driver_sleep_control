import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression

df=pd.read_csv("dataset.csv")

x=df[["sol","sag","burun"]]
y=df[["label1","label2"]]

lr=LinearRegression()
model=lr.fit(x,y)

pred=lr.predict(x)

pred_list=[]

for i in pred:
    bir=0
    iki=0
    if i[0]>0.5:
        bir=1
    else:
        bir=0    
    if i[1] > 0.5:
        iki=1
    else:
        iki=0
    pred_list.append([bir,iki])
print(pred_list)
print(y)            