import streamlit as st



with st.sidebar:
    st.header("Person Ages")
    option = st.radio("Select Age Group:", ["1-25", "26-50", "51-75", "76-100"], index=None)

# Data
users = [
    # 1–25
    {"name": "Aarav", "age": 18, "gender": "Male", "age_group": "1-25"},
    {"name": "Priya", "age": 22, "gender": "Female", "age_group": "1-25"},
    {"name": "Rahul", "age": 24, "gender": "Male", "age_group": "1-25"},
    {"name": "Sneha", "age": 19, "gender": "Female", "age_group": "1-25"},
    {"name": "Kiran", "age": 25, "gender": "Male", "age_group": "1-25"},

    # 26–50
    {"name": "Vikram", "age": 30, "gender": "Male", "age_group": "26-50"},
    {"name": "Meera", "age": 35, "gender": "Female", "age_group": "26-50"},
    {"name": "Raj", "age": 40, "gender": "Male", "age_group": "26-50"},
    {"name": "Pooja", "age": 45, "gender": "Female", "age_group": "26-50"},
    {"name": "Amit", "age": 50, "gender": "Male", "age_group": "26-50"},

    # 51–75
    {"name": "Karthik", "age": 55, "gender": "Male", "age_group": "51-75"},
    {"name": "Anjali", "age": 60, "gender": "Female", "age_group": "51-75"},
    {"name": "Rajesh", "age": 65, "gender": "Male", "age_group": "51-75"},
    {"name": "Lakshmi", "age": 70, "gender": "Female", "age_group": "51-75"},
    {"name": "Sundar", "age": 75, "gender": "Male", "age_group": "51-75"},

    # 76–100
    {"name": "Suresh", "age": 80, "gender": "Male", "age_group": "76-100"},
    {"name": "Kamala", "age": 85, "gender": "Female", "age_group": "76-100"},
    {"name": "Mohan", "age": 90, "gender": "Male", "age_group": "76-100"},
    {"name": "Leela", "age": 95, "gender": "Female", "age_group": "76-100"},
    {"name": "Raman", "age": 100, "gender": "Male", "age_group": "76-100"},
]


st.title("People by Age Group")
st.text("Please select an age group from the sidebar.")
if option:
    st.subheader(f"Showing people in age group: {option}")

    
    filtered_users = [user for user in users if user["age_group"] == option]

    if filtered_users:
        st.table(filtered_users)
