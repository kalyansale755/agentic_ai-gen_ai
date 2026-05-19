import mysql.connector
import streamlit as st
conn = mysql.connector.connect(
    host = st.secrets[""],
    user = st.secrets[""],
    database=st.secrets[""],
    password=st.secrets[""],
    port=st.secrets[""]

)

cursor=conn.cursor(dictionary=True)


# users table

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id int primary key auto_increment,
    name varchar(100),
    email varchar(100),
    password varchar(100)
)
""")

cursor.execute("""
create table if not exists files(
    id int primary key auto_increment,\
    user_id int,
    file_name varchar(250),
    file_type varchar(100),
    file_url text,
    upload_date timestamp default current_timestamp,
    foreign key(user_id)references user_id               
)
""")
conn.commit()
print("tables created succesfully")