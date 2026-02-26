import pandas as pd 

df = pd.read_csv("emotion_dataset_raw.csv")
df.isnull().sum().sum()/(df.shape[0]*df.shape[1])*100
df.duplicated().sum().sum()/(df.shape[0]*df.shape[1])*100
df[df.duplicated()]
df.drop_duplicates(inplace=True)
#print("this is duplicaed values:",d)
df.to_csv("cleaned.csv",index=False)
print("new shape",df.shape)