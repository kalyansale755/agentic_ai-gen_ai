import streamlit as st
from db_c import conn,cursor
st.title("media platform")

login,signup = st.tabs(
    ["login","signup"]
)

with login:
    st.header("login")
    with st.form("login_form"):
        email = st.text_input("email")
        password = st.text_input("password",type="password")
        btn= st.form_submit_button("login")
    
with signup:
    st.header("sugnup")
    with st.form("signup_form"):
        name = st.text_input("name")
        email = st.text_input("email")
        pasword =st.text_input("pasword",type="password")
        btn=st.form_submit_button("signup")