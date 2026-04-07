import streamlit as st
from transformers import pipeline

st.set_page_config(page_title="AI Code Assistant", layout="wide")

# 🌌 Animated Background + Floating Code + Bubbles
st.markdown("""
<style>

/* 🌈 Gradient Background Animation */
.stApp {
    background: linear-gradient(-45deg, #0f2027, #203a43, #2c5364, #000000);
    background-size: 400% 400%;
    animation: gradientBG 12s ease infinite;
}

/* Gradient animation */
@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* 💻 Floating Code Text */
.stApp::before {
    content: "print()  def  class  AI  python  code  {}  []  <>  bug  fix";
    position: fixed;
    width: 100%;
    height: 100%;
    font-size: 40px;
    color: rgba(255,255,255,0.05);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-around;
    align-items: center;
    animation: floatText 20s linear infinite;
    pointer-events: none;
}

@keyframes floatText {
    0% { transform: translateY(0px); }
    50% { transform: translateY(-50px); }
    100% { transform: translateY(0px); }
}

/* 🔵 Bubble Animation */
.bubbles {
    position: fixed;
    width: 100%;
    height: 100%;
    z-index: -1;
}

.bubbles span {
    position: absolute;
    bottom: -50px;
    width: 20px;
    height: 20px;
    background: rgba(0, 255, 255, 0.2);
    border-radius: 50%;
    animation: rise 10s infinite ease-in;
}

@keyframes rise {
    0% {transform: translateY(0) scale(0);}
    100% {transform: translateY(-1000px) scale(1);}
}

/* Glass UI */
.block-container {
    background: rgba(0, 0, 0, 0.65);
    padding: 2rem;
    border-radius: 15px;
}

</style>

<div class="bubbles">
    <span style="left:10%; animation-delay:0s;"></span>
    <span style="left:20%; animation-delay:2s;"></span>
    <span style="left:30%; animation-delay:4s;"></span>
    <span style="left:40%; animation-delay:1s;"></span>
    <span style="left:50%; animation-delay:3s;"></span>
    <span style="left:60%; animation-delay:5s;"></span>
</div>
""", unsafe_allow_html=True)

st.title("🤖 AI Code Assistant")

# ⚙️ Sidebar
st.sidebar.title("⚙️ Settings")

task = st.sidebar.selectbox(
    "Choose Task",
    ["Explain Code", "Fix Bugs", "Generate Code"]
)

model_option = st.sidebar.selectbox(
    "Choose Model",
    ["CodeGen (Better)", "GPT2 (Fast)"]
)

uploaded_file = st.sidebar.file_uploader("📂 Upload Code File")

# 🔄 Load model
@st.cache_resource
def load_model(model_name):
    return pipeline("text-generation", model=model_name)

if model_option == "CodeGen (Better)":
    generator = load_model("Salesforce/codegen-350M-mono")
else:
    generator = load_model("gpt2")

# 💬 Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 📂 File read
file_content = ""
if uploaded_file:
    file_content = uploaded_file.read().decode("utf-8")

# Display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.code(msg["content"], language='python')

# 💬 Chat input
user_input = st.chat_input("Type your prompt here...")

if user_input or file_content:

    if file_content:
        user_input = file_content

    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.code(user_input, language='python')

    # 🎯 Prompt engineering
    if task == "Explain Code":
        prompt = f"# Explain this code clearly:\n{user_input}"
    elif task == "Fix Bugs":
        prompt = f"# Find and fix errors in this code:\n{user_input}"
    else:
        prompt = f"# Write Python code for:\n{user_input}"

    # 🤖 Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = generator(prompt, max_length=250, temperature=0.3)
            output = result[0]['generated_text']

            st.code(output, language='python')

            # ⬇️ Download button
            st.download_button(
                label="⬇️ Download Output",
                data=output,
                file_name="generated_code.py",
                mime="text/plain"
            )

    # Save response
    st.session_state.messages.append({"role": "assistant", "content": output})