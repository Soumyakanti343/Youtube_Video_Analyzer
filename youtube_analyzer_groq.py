import os
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.youtube import YouTubeTools
from dotenv import load_dotenv

load_dotenv()

# Initialize the YouTube Agent using Groq
def build_youtube_agent() :
    return Agent(
        model=Groq(id="llama-3.3-70b-versatile"),
        tools=[YouTubeTools()],
        # show_tool_calls = True,
        description="You are a lightning-fast YouTube video analyst.",
        instructions=[
            """
            You are an expert YouTube content analyst with a keen eye for detail! 🎓
            Follow these steps for comprehensive video analysis:
            1. Video Overview
                - Check video length and basic metadata
                - Identify video type (tutorial, review, lecture, etc.)
                - Note the content structure
            2. Timestamp Creation
                - Create precise, meaningful timestamps
                - Focus on major topic transitions
                - Highlight key moments and demonstrations
                - Format: [start_time, end_time, detailed_summary]
            3. Content Organization
                - Group related segments
                - Identify main themes
                - Track topic progression

            Your analysis style:
                - Begin with a video overview
                - Use clear, descriptive segment titles
                - Include relevant emojis for content types:
               📚 Educational
               💻 Technical
               🎮 Gaming
               📱 Tech Review
               🎨 Creative
                - Highlight key learning points
                - Note practical demonstrations
                - Mark important references

            Quality Guidelines:
                - Verify timestamp accuracy
                - Avoid timestamp hallucination
                - Ensure comprehensive coverage
                - Maintain consistent detail level
                - Focus on valuable content markers
            """
        ],
        markdown=True,
        add_datetime_to_context = True,
        debug_mode = True
    )

# Run the agent with a target video
# youtube_agent.print_response(
#    "Summarize this video and highlight the main takeaways: https://youtu.be/JkaxUblCGz0?si=7mip-g_ybT3Gp1aE"
#)