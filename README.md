🛡️ Focus Guard AI

Focus Guard AI is an intelligent productivity dashboard built with Python and Streamlit. It uses the Pomodoro technique (55/5) and real-time window monitoring to help students stay focused by detecting and logging distractions such as games, social media, and manhwa/manga websites.

GitHub "About" Description (Copy this - 254 characters):
🛡️ Focus Guard AI: A smart Python & Streamlit study dashboard that tracks active window titles to detect distractions like games or manhwa. Features include Pomodoro timers, smart whitelisting for educational content, and real-time focus scoring.

🚀 Key Features

Automated Window Tracking (Phase 3 Logic): Uses pygetwindow to poll active window titles every 5 seconds.

Smart Whitelisting: Automatically ignores "distractions" if educational keywords (e.g., Magnet Brains, Khan Academy, Physics Wallah) are detected in the title.

Efficiency Scoring (Phase 2 Logic): Calculates a real-time Focus Score based on study time vs. distraction frequency.

Desktop Notifications: Integrated with the plyer library to send system-level alerts for break times and focus violations.

Interactive Dashboard: A clean, professional UI built using Streamlit with real-time metrics and a distraction history log.

🛠️ Technology Stack

Language: Python 3.x

Frontend: Streamlit

Data Handling: Pandas

System Monitoring: pygetwindow

Alert System: plyer

📦 Installation & Setup

Since this application monitors local desktop windows, it must be run locally:

Clone the repository:

git clone [https://github.com/YOUR_USERNAME/FocusGuard-AI.git](https://github.com/YOUR_USERNAME/FocusGuard-AI.git)
cd FocusGuard-AI


Install dependencies:

pip install streamlit pygetwindow plyer pandas


Run the application:

streamlit run focus_guard.py


📋 How it Works

The core of Focus Guard is the Distraction Detection Engine. Most productivity apps only block URLs, but Focus Guard monitors the Active Window Title.

If a user opens a game (like Minecraft) or a manhwa site (like Asura Scans), the program detects the forbidden keywords. However, it is smart enough to allow YouTube sessions if the title contains educational keywords like "Tutorial" or "Physics," making it a perfect tool for modern digital learning.

📈 Roadmap

[ ] Add a "Hard Mode" that locks the screen upon too many violations.

[ ] Implement a SQLite database to track progress over months.

[ ] Add a customizable blacklist/whitelist via the UI.

Created by [Your Name]
