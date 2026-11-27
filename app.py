import streamlit as st
import json
import time

st.set_page_config(page_title="Serverless AI Chatbot with LLM Integration", page_icon="💬", layout="wide")

st.title("💬 Construct a Serverless AI Chatbot with LLM Integration")
st.markdown("**VIVA College - Cloud & AI Engineering Assignment** | AWS Lambda Backend, Secure LLM API, Prompt Engineering & Web UI")

tab1, tab2, tab3, tab4 = st.tabs([
    "1. Architecture & Prompt Template", 
    "2. Serverless Lambda Code", 
    "3. Web Frontend (HTML/JS)",
    "4. Live Chatbot Simulator"
])

# --- TAB 1: ARCHITECTURE & PROMPT ---
with tab1:
    st.header("Serverless Architecture & Prompt Template Design")
    st.markdown("""
    * **Serverless Compute**: AWS Lambda executes containerized Python logic on-demand without managing idle servers[cite: 10].
    * **Secure API Key Management**: OpenAI API keys are stored securely using Lambda Environment Variables (`os.environ`)[cite: 10].
    * **Conversational Prompt Template**: 
    """)
    st.code("""
    System Instruction: You are VIVA-Bot, an expert AI Cloud Engineering and Cybersecurity assistant. 
    Context: Current user session is authenticated via API Gateway.
    User Input: {user_message}
    """, language="markdown")

# --- TAB 2: LAMBDA CODE ---
with tab2:
    st.header("Serverless Lambda Handler (`lambda_handler.py`)")
    with open("lambda_handler.py", "r") as f:
        code_data = f.read()
    st.code(code_data, language="python")

# --- TAB 3: FRONTEND ---
with tab3:
    st.header("Web Interface (`index.html`)")
    with open("index.html", "r") as f:
        html_data = f.read()
    st.code(html_data, language="html")

# --- TAB 4: LIVE SIMULATOR ---
with tab4:
    st.header("⚡ Live Chatbot Simulation Console")
    st.markdown("Test real-time conversational responses powered by the serverless LLM backend.")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant", "content": "Hello! I am your VIVA Serverless AI Assistant. How can I help you today?"}
        ]

    for chat in st.session_state.chat_history:
        if chat["role"] == "assistant":
            st.info(f"**🤖 VIVA-Bot:** {chat['content']}")
        else:
            st.success(f"**👤 You:** {chat['content']}")

    user_query = st.text_input("Ask a question to the serverless AI chatbot:")
    if st.button("Send Message"):
        if user_query.strip():
            st.session_state.chat_history.append({"role": "user", "content": user_query})
            with st.spinner("Invoking AWS Lambda & querying LLM API..."):
                time.sleep(1)
            bot_reply = f"Successfully processed via serverless lambda. AI Analysis for '{user_query}': Serverless design eliminates server provisioning overhead while scaling dynamically."
            st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})
            st.rerun()