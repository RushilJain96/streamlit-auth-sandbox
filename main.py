import streamlit as st
import pandas as pd
import bcrypt

import bcrypt
import pandas as pd

# Function to hash a password
def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())

# Function to create excel file, and store the hashed passwords
def create_user_file():
    users = {
        'username': ['admin', 'rushil'],
        'password': [hash_password('123').decode(), hash_password('jain').decode()]
    }
    
    user_df = pd.DataFrame(users)
    user_df.to_excel('users.xlsx', index=False)

# Running this function once to create the Excel file
create_user_file()


# Function to load the Excel file
def load_users_data(excel_file):
    user_df = pd.read_excel(excel_file)
    user_df['password'] = user_df['password'].astype(str)  # Ensure the passwords are strings
    return user_df

# Function to check if a given password matches the hashed password
def check_password(password, hashed):
    return bcrypt.checkpw(password.encode(), hashed.encode())

# Authentication function
def authenticate(username, password, user_df):
    user_record = user_df[user_df['username'] == username]
    if user_record.empty:
        return "username_not_found"
    else:
        hashed_password = user_record['password'].values[0]
        if check_password(password, hashed_password):
            return "success"
        else:
            return "incorrect_password"

# Main function to run the app
def main():
    st.title("Login Page")

    # Load user data
    user_df = load_users_data("users.xlsx")

    # Create username input
    username = st.text_input("Username")

    # Check if username exists
    if username:
        if user_df[user_df['username'] == username].empty:
            st.error("Username not found!")
        else:
            # Create password input only if username is found
            password = st.text_input("Password", type="password")
            if password:
                # Handle login
                auth_result = authenticate(username, password, user_df)
                if auth_result == "success":
                    st.success("Login successful!")
                elif auth_result == "incorrect_password":
                    st.error("Password is incorrect!")
                elif auth_result == "username_not_found":
                    st.error("Username and password both invalid!")
                    
if __name__ == "__main__":
    main()