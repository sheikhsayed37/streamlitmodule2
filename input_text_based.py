import streamlit as st
 
st.title("Login page")
name=st.text_input("Enter your name ",placeholder="Please type your name")
print(type(name))
st.write(f"Your name is : {name}")

age=st.text_input("Enter your age ",value=None,placeholder="Please type your age")
print(type(age))
st.write(f"Your age is : {age}")

password=st.text_input("Enter your password ",placeholder="Please type your password",type="password")
print(type(password))
st.write(f"Your password is : {password}")


