import streamlit as st

st.title("input your files ",anchor=False)
st.divider()

images=st.file_uploader("upload your file",
                       type=["jpg","png","jpeg"],
                       accept_multiple_files=True)
print(type(images))
if images:
    col=st.columns(len(images))
    for i, per_images in enumerate(images):
        with col[i]:
            st.image(per_images)   #st.image() = ওই library-এর ভেতরের function
        
  