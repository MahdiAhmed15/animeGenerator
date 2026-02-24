import streamlit as st

st.set_page_config(page_title="AI Anime Generator", page_icon="🎨")

st.title("🎨 AI Anime Image Generator")

st.write("Generate AI-powered anime-style images instantly.")

st.markdown("---")

prompt = st.text_input("Enter your anime prompt:")

if st.button("Generate Image"):
    if prompt:
        st.success(f"Generating anime image for: {prompt}")
        st.image("https://placehold.co/600x400?text=Anime+Image+Preview")
    else:
        st.warning("Please enter a prompt first.")
