import streamlit as st

st.title(":orange[**Login page**]")

name = st.text_input("Enter your name", placeholder="Please type your name")
print(type(name))
st.write(f"Your name is : {name}")

age = st.text_input("Enter your age", placeholder="Please type your age")

st.write(f"Your age is : {age}")

password = st.text_input("Enter your password", type="password",placeholder="Please type your pass....")

pressed = st.button("Enter the button")

if pressed:
    st.write(f"Your name is {name} and your age is {age}")
else:
    st.write("Button not pressed")
