import streamlit as st

st.title(":orange[**Login page**]")
st.divider()

name = st.text_input("Enter your name", placeholder="Please type your name")
print(type(name))
st.write(f"Your name is : {name}")

age = st.text_input("Enter your age", placeholder="Please type your age")

st.write(f"Your age is : {age}")

selection=st.selectbox("Choose your profession",
                      ("student","businessman","worker","freelencer"),
                       index=None,
                       accept_new_options=True)

st.write(f"your prefession is {selection}")