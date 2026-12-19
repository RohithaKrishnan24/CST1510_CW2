# example 1
import streamlit as st
st.title("My Streamlit App")
st.header("Welcome")
st.write("this app monitors real repository data.")

st.markdown("**Bold** , *italic* , and `code` all work here")
st.write("It handles text, numbers")
st.write([1,2,3])

st.write("This line starts from here.")
st.write("This lines ends here.")

st.write("A status page anyone can view on the team not just you.")

st.markdown("**Rohitha Biju Krishnan**")
st.markdown("*Rohitha Biju Krishnan*")
st.markdown("`Rohitha Biju Krishnan`")

"========================================================================================"
# example 2
name = st.text_input("Enter your name.")
st.write(f"**Hello {name}!**")

count = st.slider("Threshold" , 0 , 100 , 50)
st.write(f"Threshold is {count}")

choice = st.selectbox("Type" , ["router" , "switch" , "access point"])
st.write(f"You picked : {choice}")

if st.checkbox(f"Do you want {choice}?"):
    st.write("Checked")
else:
    st.write("Click if yes")

if st.button("Scan now"):
    st.write("......Scanning......")
if "count" not in st.session_state:
    st.session_state.count = 0
if st.button("Add one"):
    st.session_state.count += 1
st.write("Total clicks: " , st.session_state.count)

if st.session_state.count >=10:
    st.session_state.count -= 1
    st.write("You exceeded the limit")