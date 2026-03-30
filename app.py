import streamlit as st
import requests

st.title("Streamlit Requests Tutorial")

if st.button("Fetch Data"):
    api_url = "https://jsonplaceholder.typicode.com/todos"
    
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        data = response.json()
        
        st.success("Data fetched successfully!")
        
        for item in data:
            st.markdown(f"""
            ### Todo Item
            - **ID**: {item['id']}
            - **Title**: {item['title']}
            - **Completed**: {'Yes' if item['completed'] else 'No'}
            """)
    except requests.exceptions.RequestException as e:
        st.error(f"Error fetching data: {e}")
