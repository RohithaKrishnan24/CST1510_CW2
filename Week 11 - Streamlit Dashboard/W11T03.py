import streamlit as st
import bcrypt
import os
import pandas as pd


url = "https://raw.githubusercontent.com/RohithaKrishnan24/CST1510_CW2/main/DATA/raw.csv"
user_files = "user.txt"

def load_users():
    users = {}
    if not os.path.exists(user_files):
        return users
    with open(user_files, "r") as f:
        for line in f:
            line = line.strip()
            if ":" in line:
                username, hashed = line.split(":", 1)
                users[username] = hashed
    return users

def save_user(username, hashed):
    with open(user_files, "a") as f:
        f.write(f"{username}:{hashed}\n")

@st.cache_data
def load_data(csv_url):
    return pd.read_csv(csv_url)

if "users" not in st.session_state:
    st.session_state.users = load_users()
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_user" not in st.session_state:
    st.session_state.current_user = None

def register(username, password):
    username = username.strip()

    users = st.session_state.users
    if not username or not password:
        return False, "Please enter both a username and a password."
    if username in users:
        return False, "That username has already been taken. Please try another one."
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    users[username] = hashed
    save_user(username, hashed)
    return True, f"Registered {username}."

def login(username, password):
    hashed = st.session_state.users.get(username.strip())
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed.encode())

if not st.session_state.logged_in:
    st.header("Please enter your Username and Password.")

    with st.form("register_form"):
        display_name = st.text_input("Please enter your name")
        new_username = st.text_input("Choose a username")
        new_password = st.text_input("Choose a password", type="password")
        submitted = st.form_submit_button("Register")

    if submitted:
        ok, message = register(new_username, new_password)
        if ok:
            st.success(message)
            if display_name.strip():
                st.write(f"Welcome, {display_name.strip()}!")
        else:
            st.error(message)

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_submitted = st.form_submit_button("Log in")

    if login_submitted:
        if login(username, password):
            st.session_state.logged_in = True
            st.session_state.current_user = username.strip()
            st.rerun()
        else:
            st.error("Incorrect login.")

else:
    if st.sidebar.button("Log in with other username") or st.sidebar.button("Log out"):
        st.session_state.logged_in = False
        st.session_state.current_user = None
        st.rerun()

    st.title("!!!! Protected Dashboard !!!!")
    st.write("The site is secure.")
    st.write(f"Logged in as: {st.session_state.current_user}")

    df = load_data(url)
    st.dataframe(df)