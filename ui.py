import streamlit as st 
from youtube_analyzer_groq import build_youtube_agent

st.set_page_config(
    page_title = "Youtube Video Analyzer",
    layout = "centered"
)

st.title("🎬 AI Youtube Video Analyzer")

@st.cache_resource 

def get_agent() : 
    return build_youtube_agent()

agent = get_agent()

# Input Box 
video_url = st.text_input("Enter Youtube Video Link : ") # str
button = st.button("Analyze Video") # True/False

# print(video_url)
# print(button)

if video_url and button : 
    with st.spinner("Analyzing Video......") : 
        response = agent.run(
            f"Analyze this video : {video_url}"
        )

    st.markdown("Analyzed report of video : ")
    st.markdown(response.content)