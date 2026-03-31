import streamlit as st
from groq import Groq

# 1. Page Configuration (Professional Branding)
st.set_page_config(page_title="PromptCraft Pro Studio", page_icon="🚀", layout="wide")

# 2. Professional Styling (Dark Theme & Red Accents)
st.markdown("""
    <style>
    .main { background-color: #0e1117; color: white; }
    .stButton>button { 
        width: 100%; 
        border-radius: 8px; 
        height: 3.5em; 
        background-color: #ff4b4b; 
        color: white; 
        border: none; 
        font-weight: bold; 
        font-size: 1.1em;
        transition: 0.3s;
    }
    .stButton>button:hover { background-color: #ff3333; transform: scale(1.02); }
    .stTextArea textarea { font-family: 'Courier New', monospace; border: 1px solid #333; }
    .css-1offfwp { background-color: #1a1c24 !important; }
    </style>
    """, unsafe_allow_html=True)

# 3. Header Section
st.title("🤖 PromptCraft Pro: Advanced Iteration Studio")
st.markdown("---")

# 4. Sidebar for Technical Settings (Updated Models)
with st.sidebar:
    st.header("⚙️ Configuration")
    # Paste your Groq Key here (starts with gsk_...)
    api_key = st.text_input("Enter Groq API Key", type="password", help="Get your free key at console.groq.com")
    
    st.divider()
    # UPDATED: Only using active, high-performance models
    model_choice = st.selectbox("Select LLM Model", [
        "llama-3.3-70b-versatile", 
        "llama-3.1-8b-instant", 
        "mixtral-8x7b-32768"
    ])
    
    temp = st.slider("Temperature (Creativity)", 0.0, 1.0, 0.7)
    st.caption("Lower = Accurate & Strict | Higher = Creative & Wild")
    st.divider()
    st.info("Subject: Generative AI Project\nDeveloped by: Professional AI Studio")

# 5. Prompt Templates Library
TEMPLATES = {
    "Code Generation (Senior Dev)": {
        "sys": "You are a Senior Software Engineer with 20 years of experience. Write clean, secure, and highly optimized code.",
        "user": "Generate a robust function to: {data}\n\nRequirements:\n1. Use Pythonic best practices.\n2. Add full documentation (Docstrings).\n3. Include 2 edge-case unit tests."
    },
    "Summarization (Chain-of-Density)": {
        "sys": "You are an expert investigative editor. You extract deep insights from complex text.",
        "user": "Summarize the following content. Identify the top 3 hidden insights and present them in bullet points: {data}"
    },
    "Creative Writing (Persona-Based)": {
        "sys": "You are a world-class novelist who writes in the style of dark noir fiction.",
        "user": "Write a short scene (300 words) about: {data}\n\nConstraints: Focus on sensory details and internal monologue."
    }
}

# 6. Main Application UI Layout
col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.subheader("🛠️ Prompt Configurator")
    
    # Selection of Task
    task = st.selectbox("Choose Task Type", list(TEMPLATES.keys()))
    
    # Dynamically load templates based on choice
    sys_prompt = st.text_area("System Persona (The Character)", value=TEMPLATES[task]["sys"], height=100)
    user_template = st.text_area("User Prompt Template (The Instructions)", value=TEMPLATES[task]["user"], height=150)
    
    st.divider()
    # User adds the specific data here
    input_data = st.text_area("Input Data (Context / Goal)", placeholder="e.g. Create a weather scraper, or paste an article here...", height=120)

with col_right:
    st.subheader("📤 AI Result & Iteration")
    
    # The RUN button
    if st.button("🚀 EXECUTE PROMPT"):
        if not api_key:
            st.error("⚠️ Error: Please enter your Groq API Key in the sidebar.")
        elif not input_data:
            st.warning("⚠️ Warning: Please provide 'Input Data' before running.")
        else:
            try:
                # Initialize Groq Client
                client = Groq(api_key=api_key)
                
                # Dynamic Variable Injection: Replace {data} with user's input
                final_user_prompt = user_template.replace("{data}", input_data)
                
                with st.spinner('⏳ AI is processing your request...'):
                    # Call to Groq API
                    chat_completion = client.chat.completions.create(
                        messages=[
                            {"role": "system", "content": sys_prompt},
                            {"role": "user", "content": final_user_prompt},
                        ],
                        model=model_choice,
                        temperature=temp,
                    )
                    
                    # Extract and Display Result
                    result = chat_completion.choices[0].message.content
                    st.success("✅ Output Generated!")
                    st.markdown("---")
                    st.markdown(result)
                    
            except Exception as e:
                # Handle all errors (Quota, API, Network)
                st.error(f"❌ Technical Error: {str(e)}")

# 7. Footer Section
st.divider()
st.caption("PromptCraft Pro | Advanced Prompt Engineering & Iteration Studio | 2025")