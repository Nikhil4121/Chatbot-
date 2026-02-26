""" import mysql.connector as db

conn = db.connect(
    host="localhost",
    user="root",
    password="Nikk@001",
    database="chatbot"
)

cursor = conn.cursor()
#cursor.execute("create table chat(id int auto_increment primary key ,user_message varchar(50), detected_emotion varchar(50),chat varchar(50),timestamp datetime default current_timestamp)")

conn.commit()
print("done") """

import mysql.connector as db

def get_connection():
    conn = db.connect(
        host="localhost",
        user="root",
        password="Nikk@001",
        database = "chatbot"
    )
    return conn 