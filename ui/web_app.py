import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/chat"

st.set_page_config(
    page_title="🍽️ Recipe Chatbot",
    layout="centered"
)

st.title("🍽️ Recipe Recommendation Chatbot")
st.write("Enter ingredients and get the best matching recipes")

ingredients_input = st.text_input(
    "Ingredients (comma separated)",
    placeholder="rice, milk, sugar, cardamom"
)

top_k = st.slider("Number of recipes", min_value=1, max_value=5, value=3)

if st.button("Get Recipes"):
    if not ingredients_input.strip():
        st.warning("Please enter ingredients")
    else:
        payload = {
            "ingredients": ingredients_input,
            "top_k": top_k
        }

        try:
            response = requests.post(API_URL, json=payload)
            response.raise_for_status()
            data = response.json()

            recipes = data.get("recipes", [])

            if not recipes:
                st.info("No matching recipes found.")
            else:
                st.subheader("🔍 Suggested Recipes")
                for r in recipes:
                    st.markdown(f"""
                    ### 🍲 {r['name']}
                    **Score:** {round(r['score'], 2)}  
                    **Ingredients:** {r['ingredients']}
                    """)
        except requests.exceptions.RequestException as e:
            st.error(f"API Error: {e}")
