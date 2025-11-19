import streamlit as st
import os
import io
import sys
import contextlib
from call_tool import working_directory as default_dir
import call_tool

# Make sure main.py functions can be imported dynamically
sys.path.append(os.getcwd())

st.set_page_config(page_title="Coding Agent", page_icon="🤖", layout="wide")
st.title("💻 Coding Agent with Google GenAI")

# --- Sidebar for Working Directory ---
st.sidebar.header("⚙️ Settings")

working_dir = st.sidebar.text_input("Working Directory", value=default_dir)
if not os.path.exists(working_dir):
    st.sidebar.error("⚠️ Directory does not exist.")
else:
    st.sidebar.success("✅ Directory selected")
    call_tool.working_directory = working_dir

verbose_flag = st.sidebar.checkbox("Verbose mode", value=False)

# --- Chat memory ---
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# --- Display chat history ---
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    else:
        st.chat_message("assistant").markdown(msg["content"])

# --- User input ---
user_prompt = st.chat_input("Type your request (e.g., list files, read a file, run script)...")

if user_prompt:
    st.session_state["messages"].append({"role": "user", "content": user_prompt})
    st.chat_message("user").markdown(user_prompt)

    # Capture printed output from your agent
    from main import main as run_agent

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            output_buffer = io.StringIO()
            with contextlib.redirect_stdout(output_buffer):
                # Run the agent by simulating CLI input
                sys.argv = ["main.py", user_prompt]
                try:
                    run_agent()
                except SystemExit:
                    pass  # ignore sys.exit()
            response_text = output_buffer.getvalue()
            st.markdown(f"```\n{response_text}\n```")

    st.session_state["messages"].append({"role": "assistant", "content": response_text})
