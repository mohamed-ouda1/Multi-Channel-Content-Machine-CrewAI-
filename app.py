import streamlit as st
import os
from dotenv import load_dotenv
from crew_logic import run_content_crew

# Load environment variables (optional defaults)
load_dotenv()
default_api_key = os.getenv("GEMINI_API_KEY", "")

# Set page config
st.set_page_config(
    page_title="Multi-Channel Content Machine 🚀",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a better UI
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
    }
    .stTextInput>div>div>input {
        border-radius: 5px;
    }
    .success-msg {
        color: #4CAF50;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.title("🚀 Multi-Channel Content Machine (CrewAI)")
st.markdown("""
Welcome to your AI-powered Content Creation Team! 
Enter a topic, and our AI agents will research, write an SEO-optimized blog post, and create viral social media content for LinkedIn and Twitter.
""")

# Sidebar for configuration
with st.sidebar:
    st.header("⚙️ Configuration")
    
    provider = st.selectbox("Select AI Provider", ["Gemini", "OpenAI", "Anthropic"])
    api_key = st.text_input(f"{provider} API Key", type="password", value=default_api_key if provider == "Gemini" else "", placeholder="Enter API Key here...")
    
    st.markdown("---")
    st.markdown("""
    ### About the Agents:
    1. **🔍 Trend Researcher**: Gathers insights.
    2. **📝 SEO Writer**: Drafts the blog post.
    3. **📱 Social Media Mgr**: Creates LinkedIn & Twitter posts.
    """)

# Main Content Area
st.subheader("What do you want to create content about?")
topic = st.text_input("Topic", placeholder="e.g., The Future of Agentic AI in Healthcare")

# Execution Button
if st.button("Generate Content Strategy 🎯"):
    if not api_key:
        st.error(f"⚠️ Please provide a valid API Key for {provider}.")
    elif not topic:
        st.error("⚠️ Please enter a topic.")
    else:
        with st.spinner("🤖 The Crew is hard at work! This may take a few minutes..."):
            try:
                # Run the CrewAI logic
                results = run_content_crew(topic, provider, api_key)
                
                st.success("✨ Content generated successfully!")
                
                # Display Results in Tabs
                tab1, tab2, tab3, tab4 = st.tabs(["📝 Blog Post", "💼 LinkedIn Post", "🐦 Twitter Thread", "🔍 Research Notes"])
                
                with tab1:
                    st.markdown("### SEO-Optimized Blog Post")
                    st.markdown(results["blog"])
                    
                with tab2:
                    st.markdown("### LinkedIn Post")
                    st.markdown(results["linkedin"])
                    
                with tab3:
                    st.markdown("### Twitter Thread")
                    st.markdown(results["twitter"])
                    
                with tab4:
                    st.markdown("### Research Summary")
                    st.markdown(results["research"])
                    
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")

st.markdown("---")
st.markdown("<div style='text-align: center; color: gray;'>Built with CrewAI & Streamlit</div>", unsafe_allow_html=True)
