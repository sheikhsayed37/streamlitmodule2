import streamlit as st

st.title("input your files ",anchor=False)
st.divider()

image=st.file_uploader("upload your file",
                       type=["jpg","png","jpeg"],
                       accept_multiple_files=True)
print(type(image))
if image:
    st.image(image)     #format ||st.image() = ওই library-এর ভেতরের function