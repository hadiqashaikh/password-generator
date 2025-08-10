import streamlit as st
import random
import string

# Styling
st.markdown(
    """
    <style>
    .main {
        background-color: #f9f9f9;
    }
    .stButton>button {
        background-color: #6A5ACD;
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 0.5em 1.5em;
    }
    .password-box {
        background-color: #f0f2f6;
        padding: 10px 20px;
        border-radius: 8px;
        font-size: 18px;
        color: #333;
        border: 1px solid #ccc;
        margin-bottom: 10px;
    }
    .copy-button {
        background-color: #008CBA;
        color: white;
        padding: 8px 15px;
        border: none;
        border-radius: 5px;
        font-weight: bold;
        cursor: pointer;
    }
    </style>
    """,
    unsafe_allow_html=True
)

#Header
st.markdown("<h2 style='text-align:center; color:#4b0082;'> 🔐Password Generator</h2>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Create secure passwords with ease and elegance ✨</p>", unsafe_allow_html=True)

# Password Generator Logic
def generate_password(length, include_digits, include_specials):
    pool = string.ascii_letters
    if include_digits:
        pool += string.digits
    if include_specials:
        pool += string.punctuation
    if not pool:
        return ""
    return "".join(random.choice(pool) for _ in range(length))

#Input Section
col1, col2 = st.columns(2)
with col1:
    length = st.slider("🔢 Choose Password Length:", 6, 32, 12)
with col2:
    st.markdown("Options:")

use_digits = st.checkbox("Include Numbers (0-9)", value=True)
use_special = st.checkbox("Include Special Characters (!@#$)", value=True)

#Generate Button.
if st.button("✨ Generate Secure Password"):
    password = generate_password(length, use_digits, use_special)
    
    # Show password in styled box
    st.markdown("#### Your Password:")
    st.markdown(f"<div class='password-box' id='pass-box'>{password}</div>", unsafe_allow_html=True)

    # Add a copy-to-clipboard button using HTML + JS
    st.markdown(
        f"""
        <button class="copy-button" onclick="navigator.clipboard.writeText('{password}');alert('Password copied!')">
            📋 Copy Password
        </button>
        """,
        unsafe_allow_html=True
    )
