#  AI YouTube Video Analyzer

An AI-powered YouTube Video Analyzer built with **Streamlit**, **Agno**, and **Groq Llama 3.3 70B Versatile**. Simply provide a YouTube video URL, and the application generates a detailed analysis including the video overview, structured timestamps, key learning points, topic progression, and actionable insights.

---

##  Features

-  Analyze any public YouTube video using its URL
-  Powered by **Groq Llama 3.3 70B Versatile**
-  Generates a comprehensive video overview
-  Creates meaningful timestamps with summaries
-  Identifies major topics and content structure
-  Highlights important learning points
-  Detects practical demonstrations and examples
-  Produces well-formatted Markdown reports
-  Fast AI inference with Groq
-  Interactive Streamlit-based user interface

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Streamlit | User Interface |
| Agno | AI Agent Framework |
| Groq API | Large Language Model |
| Llama 3.3 70B Versatile | AI Model |
| YouTube Tools | Video Information Extraction |
| Python Dotenv | Environment Variable Management |

---

##  Project Structure

```text
youtube-video-analyzer/
│
├── ui.py                       # Streamlit frontend
├── youtube_analyzer_groq.py    # AI Agent configuration
├── requirements.txt            # Project dependencies
└── README.md                      
```

---

##  Environment Variables

This project requires a **Groq API Key**.

Create a `.env` file in the project directory and add:

```env
GROQ_API_KEY=your_api_key_here
```

> **Note:**  
> The `.env` file is intentionally excluded from this repository to keep API keys secure.

---

##  Installation

### 1. Install the required packages

```bash
pip install -r requirements.txt
```

### 2. Configure the environment variable

Create a `.env` file and add your Groq API Key as shown above.

### 3. Run the application

```bash
streamlit run ui.py
```

---

##  How It Works

1. Enter a YouTube video URL.
2. Click **Analyze Video**.
3. The AI agent retrieves the video information.
4. Groq's Llama 3.3 70B processes the content.
5. A structured analysis is generated and displayed.

---

##  Analysis Includes

-  Video Overview
-  Content Structure
-  Timestamp-Based Summary
-  Topic Progression
-  Key Learning Points
-  Practical Demonstrations
-  Important References
-  Comprehensive AI Report

---

##  Future Improvements

- Export analysis as PDF
- Download report as Markdown
- Video thumbnail preview
- Multi-language support
- Batch video analysis
- Analysis history
- Dark/Light theme toggle
- Support for playlists
- Sentiment analysis
- Keyword extraction

---

##  Security

- API keys are stored securely using environment variables.
- Sensitive credentials are **not** included in the repository.
- The `.env` file should never be committed to version control.

---


## 👨‍💻 Author

**Soumya Kanti Upadhyay**

B.Tech Computer Science & Engineering  
Jalpaiguri Government Engineering College

---
