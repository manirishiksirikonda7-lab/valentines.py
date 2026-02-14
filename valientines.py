import streamlit as st
import numpy as np
import time

st.set_page_config(page_title="Valentine Special 💖", layout="wide")

# Valentine quotes
quotes = [
    "Love is not only something you feel, it is something you do. 💕",
    "Where there is love there is life. 🌹",
    "You are my today and all of my tomorrows. ❤️",
    "In your eyes, I found my home. 🏡",
    "Forever is a long time, but I wouldn't mind spending it with you. ✨"
]

# Animated CSS hearts
st.markdown("""
<style>
.heart {
    position: absolute; 
    color: #ff69b4; 
    font-size: 20px; 
    animation: fall linear infinite;
    pointer-events: none;
}
@keyframes fall {
    to { transform: translateY(100vh) rotate(360deg); }
}
</style>
""", unsafe_allow_html=True)

# Generate 20 falling hearts
for i in range(20):
    left_pos = np.random.randint(0, 100)
    duration = np.random.uniform(3, 8)
    st.markdown(
        f'<div class="heart" style="left: {left_pos}%; animation-duration: {duration}s;">💖</div>',
        unsafe_allow_html=True
    )

## Main Layout
col1, col2 = st.columns([1, 2])

with col1:
    st.title("💖 Happy Valentine's Day! 💖")
    st.subheader("Simple Quotes")

with col2:
    # Quote rotation using selectbox (no loops needed)
    selected_quote = st.selectbox(
        "Pick your Valentine's message:",
        quotes,
        format_func=lambda x: f"💌 {x}"
    )
    st.info(f"> _{selected_quote}_")
    
    if st.button("🎈 Surprise with Balloons!"):
        st.balloons()
        st.success("Happy Valentine's Day! ❤️")

# Footer
st.markdown("---")
st.markdown("*Made with ❤️ for you* 💕")