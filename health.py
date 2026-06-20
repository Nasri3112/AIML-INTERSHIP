import pandas as pd
data=pd.read_csv('a.csv')
features=data[['c-age','chol','bp']]
labels=data['op']
from sklearn.model_selection import train_test_split
trainx,testx,trainlab,testlab=train_test_split(features,labels,test_size=0.2)
print(trainx)
print(testx)
print(trainlab)
print(testlab)