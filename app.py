import streamlit as st
import pandas as pd 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from dbs import get_connection

st.title("Chatbot")

df = pd.read_csv("cleaned.csv")

vectorizer = TfidfVectorizer()
x = vectorizer.fit_transform(df["Text"])
y = df["Emotion"]

model = LogisticRegression()
model.fit(x,y)

user_input = st.text_input("Enter your message")

if st.button("predict"):
    if user_input !="":
        text_vector = vectorizer.transform([user_input])
        prediction = model.predict(text_vector)[0]
        
        st.success(f"Detected Emotion:{prediction}")
        
        conn =get_connection()
        cursor = conn.cursor()
        
        cursor.execute( "insert into chat(user_message , detected_emotion) values (%s,%s)",(user_input,prediction))
        
        conn.commit()
        conn.close() 