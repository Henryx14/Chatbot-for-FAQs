import streamlit as st
from agent_brain import hybrid_search

# 1. Executive Pro UI Configuration
st.set_page_config(page_title="Chatbot for FAQs", page_icon="🎓", layout="centered")

st.markdown("""
    <style>
    /* Absolute Midnight Theme */
    .stApp {
        background: #050505;
        color: #FFFFFF;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Header Architecture */
    .header-container {
        display: flex; align-items: center; justify-content: space-between;
        padding: 20px; background: rgba(20, 20, 20, 0.8);
        border-radius: 12px; border: 1px solid rgba(40, 40, 40, 0.8);
        margin-bottom: 30px; box-shadow: 0 4px 20px rgba(0,0,0,0.5);
    }

    /* Sonar Wave, Elite Float & Deep Glow */
    @keyframes elite-float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-6px); }
    }
    @keyframes sonar-wave {
        0% { box-shadow: 0 0 0 0 rgba(29, 78, 216, 0.8); }
        70% { box-shadow: 0 0 0 25px rgba(29, 78, 216, 0); }
        100% { box-shadow: 0 0 0 0 rgba(29, 78, 216, 0); }
    }

    .logo-container {
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
        width: 50px;
        height: 50px;
        border-radius: 50%;
        background: rgba(29, 78, 216, 0.15);
        animation: elite-float 3.5s ease-in-out infinite, sonar-wave 2.5s cubic-bezier(0.25, 0.8, 0.25, 1) infinite;
        cursor: pointer;
    }
    
    .bouncing-logo {
        font-size: 26px; 
        z-index: 2;
        text-shadow: 0 0 10px rgba(29, 78, 216, 0.8), 0 0 20px rgba(29, 78, 216, 0.6);
    }

    /* Action Buttons: Strictly Blue */
    div.stButton > button {
        background-color: #1D4ED8 !important; 
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        font-size: 13px !important;
        letter-spacing: 0.5px !important;
        padding: 12px !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 2px 5px rgba(0,0,0,0.2) !important;
    }
    div.stButton > button:hover {
        background-color: #1e40af !important; 
        box-shadow: 0 4px 12px rgba(29, 78, 216, 0.4) !important;
        transform: translateY(-1px) !important;
    }

    /* Executive Chat Bubbles */
    .stChatMessage {
        background-color: #0A0A0A !important;
        border: 1px solid #1A1A1A !important;
        border-radius: 12px !important;
        padding: 15px !important;
        margin-bottom: 15px !important;
    }
    div[data-testid="stChatMessageUser"] {
        background: #1D4ED8 !important;
        border: none !important;
    }

    /* --- THE FIX: NATIVE LIGHT INPUT BAR WITH BLUE BUTTON --- */
    .stChatInputContainer {
        border-top: none !important;
        background: transparent !important;
        padding-bottom: 20px !important;
    }
    
    /* 1. Restore the clean, light grey box from your screenshot */
    [data-testid="stChatInput"] {
        background-color: #f3f4f6 !important; 
        border: 1px solid #e5e7eb !important;
        border-radius: 8px !important; /* Soft corners */
        padding: 4px !important;
    }
    
    /* 2. Ensure text is dark and visible inside the light box */
    [data-testid="stChatInput"] > div,
    [data-testid="stChatInput"] div[data-baseweb],
    [data-testid="stChatInput"] textarea {
        background-color: transparent !important;
        color: #111827 !important; /* Dark text */
        box-shadow: none !important;
    }

    /* 3. The Send Button (Protected Telegram Blue) */
    [data-testid="stChatInputSubmitButton"] {
        background-color: #1D4ED8 !important;
        border-radius: 8px !important;
        color: white !important;
        transition: all 0.2s ease !important;
    }
    [data-testid="stChatInputSubmitButton"]:hover {
        background-color: #1e40af !important;
        transform: scale(1.05) !important;
    }
    [data-testid="stChatInputSubmitButton"] svg {
        fill: #FFFFFF !important;
        color: #FFFFFF !important;
    }
    
    /* Fixed Footer */
    .footer-credits {
        position: fixed; 
        bottom: 5px; 
        right: 15px; 
        font-size: 10px; 
        color: #333333; 
        letter-spacing: 1px; 
        text-transform: uppercase;
        z-index: 100; 
        pointer-events: none;
    }
    </style>
""", unsafe_allow_html=True)

# 2. State Management
if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. The Header (Renamed to Chatbot for FAQs)
st.markdown(f"""
    <div class="header-container">
        <div style="display: flex; align-items: center; gap: 20px;">
            <div class="logo-container">
                <div class="bouncing-logo">🎓</div>
            </div>
            <div>
                <h2 style="margin: 0; font-size: 18px; font-weight: 700; letter-spacing: 0.5px;">Chatbot for FAQs</h2>
                <p style="margin: 0; color: #22c55e; font-size: 11px; font-weight: 600; text-transform: uppercase;">● System Online</p>
            </div>
        </div>
        <div style="color: #444; font-size: 20px;">⚙️</div>
    </div>
""", unsafe_allow_html=True)

# 4. Professional Quick Action Chips
st.markdown("<p style='font-size: 11px; color: #555; margin-left: 5px; font-weight: 600; letter-spacing: 1px;'>SUGGESTED INQUIRIES</p>", unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    if st.button("FUTO Portal Help", use_container_width=True): 
        st.session_state.messages.append({"role": "user", "content": "How do I resolve FUTO portal payment issues?"})
with c2:
    if st.button("Vice-Chancellor", use_container_width=True): 
        st.session_state.messages.append({"role": "user", "content": "Who is the current Vice-Chancellor of Federal University of Technology Owerri?"})
with c3:
    if st.button("Calculate CGPA", use_container_width=True): 
        st.session_state.messages.append({"role": "user", "content": "How to calculate CGPA in FUTO?"})

st.markdown("<br>", unsafe_allow_html=True)

# 5. Message Handling Logic
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Trigger AI Response
if len(st.session_state.messages) > 0 and st.session_state.messages[-1]["role"] == "user":
    user_query = st.session_state.messages[-1]["content"]
    with st.chat_message("assistant"):
        with st.spinner("Analyzing Networks..."):
            response = hybrid_search(user_query)
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.rerun()

# 6. The Input Bar (Placeholder updated to match screenshot exactly)
prompt = st.chat_input("Ask about NYSC, CGPA, graduation, transcripts...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.rerun()

# 7. Discreet Corner Credits
st.markdown(f"""
    <div class="footer-credits">
        cc: Okwa Henry onyebuchi | Reg No: 20231365795
    </div>
""", unsafe_allow_html=True)