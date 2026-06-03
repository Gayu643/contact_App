import requests
import streamlit as st
import pandas as pd


st.set_page_config(page_title="Contact App", page_icon="📞")
st.title("Contact App using API")
st.write("click the button to fetch the user data from API")

if st.button("Fetch Data"):
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()
    st.success("Data fetched successfully!")


    user_list = []
    for user in users:
        user_Data={
            "ID": user["id"],
            "Name": user["name"],
            "Username": user["username"],
            "Email": user["email"],
            "Phone": user["phone"],
            "city": user["address"]["city"],
            "Company": user["company"]
        }
        user_list.append(user_Data)
    df = pd.DataFrame(user_list)
    st.subheader("User Data")
    st.dataframe(df)


