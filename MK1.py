import streamlit as st

# Page configuration
st.set_page_config(page_title="A Special Message", page_icon="❤️")

# --- Fixed High-Contrast CSS ---
st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background-color: #FFFFFF;
    }
    
    /* Global text color for readability */
    html, body, [class*="st-"] {
        color: #4A0E0E !important; /* Deep Burgundy */
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }

    /* Headings */
    h1, h2, h3 {
        color: #B22222 !important; /* Firebrick Red */
        font-weight: bold !important;
    }

    /* Radio button labels (fixing the white-on-white) */
    .stWidget label p {
        color: #4A0E0E !important;
        font-size: 1.1rem !important;
        font-weight: 500 !important;
    }

    /* Button Styling */
    .stButton>button {
        width: 100%;
        border-radius: 30px;
        background-color: #B22222;
        color: white !important;
        font-size: 1.2rem;
        font-weight: bold;
        border: none;
        padding: 10px;
        margin-top: 20px;
    }
    
    .stButton>button:hover {
        background-color: #8B0000;
        color: white !important;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state
if 'step' not in st.session_state:
    st.session_state.step = 0

def next_step():
    st.session_state.step += 1

# --- Content Flow ---

if st.session_state.step == 0:
    st.title("Hi Beautiful... ❤️")
    st.write("I made something special for you. I have a few questions I've been meaning to ask.")
    if st.button("Start"):
        next_step()

elif st.session_state.step == 1:
    st.subheader("Question One")
    st.write("Since you know how much I love it, and I want you by my side for every single meal...")
    q1 = st.radio("Are you ready to eat Papa John's with me anytime, any day, for the rest of our lives?", 
                  ["Yes, any time!", "Only with tomato salsa!", "As long as it's with you."],
                  key="q1")
    if st.button("Next ❤️"):
        next_step()

elif st.session_state.step == 2:
    st.subheader("Question Two")
    st.write("I never want a day to go by without showing you how much you mean to me.")
    q2 = st.radio("Will you let me kiss you every single day?", 
                  ["Yes, every day", "Every single morning and night", "I wouldn't have it any other way"],
                  key="q2")
    if st.button("Next ❤️"):
        next_step()

elif st.session_state.step == 3:
    st.subheader("Question Three")
    st.write("I am completely devoted to you. Every part of me loves every part of you.")
    q3 = st.radio("Will you let me adore you and 'eat' you every single day?", 
                  ["Yes, 24/7", "I'm all yours", "I promise"],
                  key="q3")
    if st.button("Final Step"):
        next_step()

elif st.session_state.step == 4:
    st.balloons()
    st.title("The Big Question ❤️")
    st.markdown("### We are building such a beautiful life together, and I don't ever want it to end.")
    st.write("You are my favorite person, my best friend, and my whole world. Will you marry me?")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("YES! 😍"):
            st.session_state.step = 5
            st.rerun()
    with col2:
        if st.button("No"):
            st.error("Wait, that button is definitely broken. Try the other one!")

elif st.session_state.step == 5:
    st.balloons()
    st.snow()
    st.markdown("<h1 style='text-align: center;'>I LOVE YOU! ❤️</h1>", unsafe_allow_html=True)
    st.write("I can't wait to spend the rest of my life with you.")