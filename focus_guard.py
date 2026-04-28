import streamlit as st
import time
import json
import os
import sys
from datetime import datetime
from plyer import notification
import pygetwindow as gw
import pandas as pd

# --- UI BRANDING (PREMIUM GOLD VERSION - 100% PRIVATE) ---
st.set_page_config(page_title="Focus Guard AI - Premium Edition", page_icon="🛡️", layout="wide")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=JetBrains+Mono:wght@700&display=swap');

    /* Global Overrides */
    .stApp {
        background: #000000;
        color: #ffffff;
        font-family: 'Inter', sans-serif;
        overflow-x: hidden;
    }

    /* Ambient Background Blobs (Premium Visuals) */
    .stApp::before {
        content: "";
        position: absolute;
        top: -10%;
        right: -10%;
        width: 400px;
        height: 400px;
        background: radial-gradient(circle, rgba(59, 130, 246, 0.15) 0%, rgba(0,0,0,0) 70%);
        z-index: -1;
    }
    .stApp::after {
        content: "";
        position: absolute;
        bottom: -10%;
        left: -10%;
        width: 500px;
        height: 500px;
        background: radial-gradient(circle, rgba(16, 185, 129, 0.1) 0%, rgba(0,0,0,0) 70%);
        z-index: -1;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: rgba(10, 10, 10, 0.9) !important;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
    }

    /* Header & Titles */
    h1 {
        font-weight: 800 !important;
        letter-spacing: -2px;
        background: linear-gradient(135deg, #ffffff 30%, #475569 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px !important;
    }

    /* Metrics Cards with Hover Lift */
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.08);
        padding: 24px !important;
        border-radius: 20px !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(12px);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    [data-testid="stMetricLabel"] p {
        color: #64748b !important;
        font-size: 0.75rem !important;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    [data-testid="stMetricValue"] div {
        font-weight: 800 !important;
        color: #ffffff !important;
        font-size: 2.2rem !important;
    }

    /* Timer Container */
    .timer-container {
        background: rgba(255, 255, 255, 0.01);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 40px;
        padding: 60px 20px;
        margin: 30px 0;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .timer-text {
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 140px !important;
        font-weight: 700 !important;
        color: #ffffff;
        margin: 0;
        line-height: 0.9;
        letter-spacing: -5px;
    }

    /* Status Badges with Pulse */
    @keyframes pulse-blue {
        0% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0.4); }
        70% { box-shadow: 0 0 0 10px rgba(59, 130, 246, 0); }
        100% { box-shadow: 0 0 0 0 rgba(59, 130, 246, 0); }
    }
    .status-badge {
        display: inline-block;
        padding: 8px 20px;
        border-radius: 100px;
        font-size: 0.8rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 25px;
        animation: pulse-blue 2s infinite;
    }
    .mode-study { background: rgba(59, 130, 246, 0.1); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.3); }
    .mode-break { background: rgba(16, 185, 129, 0.1); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.3); }

    /* Compact Log Messages (Breach Feed) */
    .compact-msg {
        background: linear-gradient(90deg, rgba(255, 255, 255, 0.02) 0%, rgba(255, 255, 255, 0.01) 100%);
        border: 1px solid rgba(255, 255, 255, 0.05);
        padding: 18px 24px;
        border-radius: 16px;
        margin-bottom: 12px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        backdrop-filter: blur(10px);
    }
    .evidence-text { font-size: 0.7rem; color: #475569; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
    .multiplier-tag {
        background: linear-gradient(135deg, #ef4444, #991b1b);
        color: white;
        padding: 4px 14px;
        border-radius: 8px;
        font-weight: 900;
        font-size: 0.9rem;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.3);
    }

    .gate-button {
        display: block;
        padding: 12px;
        background: #3b82f6;
        color: white !important;
        text-decoration: none;
        border-radius: 10px;
        text-align: center;
        font-weight: 700;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SESSION STATE ---
if 'is_running' not in st.session_state: st.session_state.is_running = False
if 'total_penalty' not in st.session_state: st.session_state.total_penalty = 0
if 'distractions' not in st.session_state: st.session_state.distractions = 0
if 'distraction_log' not in st.session_state: st.session_state.distraction_log = {}
if 'immunity_end' not in st.session_state: st.session_state.immunity_end = 0
if 'current_cycle' not in st.session_state: st.session_state.current_cycle = 1
if 'secure_url' not in st.session_state: st.session_state.secure_url = None

# --- CONFIG ---
DISTRACTING_APPS = ["shorts", "reels", "tiktok", "minecraft", "roblox", "youtube", "discord", "manhwa", "manga", "asura", "reaper"]
WHITELIST = ["vora classes", "jee", "neet", "physics wallah", "pw", "magnet brains", "lecture", "ncert", "tutorial", "khan academy","study","Class 9th","1 Shot","Revision","Notes","Exam","Test","Coding","Programming","Development"]

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("<h1>SETTINGS</h1>", unsafe_allow_html=True)
    st.caption("v7.0 PRIVATE EDITION")
    
    study_goal = st.text_input("Active Objective", placeholder="What are we achieving?")
    
    st.divider()
    study_mins = st.slider("Focus Time", 10, 120, 55)
    break_mins = st.slider("Rest Time", 1, 30, 5)
    total_cycles = st.number_input("Goal Cycles", 1, 10, 4)
    
    st.divider()
    st.markdown("### 🔍 Search Helper")
    sq = st.text_input("YouTube Quick Search", placeholder="Topic...")
    if st.button("Generate Secure Link"):
        if sq:
            st.session_state.immunity_end = time.time() + 60
            st.session_state.secure_url = f"https://www.youtube.com/results?search_query={sq.replace(' ', '+')}"
    if st.session_state.secure_url:
        st.markdown(f'<a href="{st.session_state.secure_url}" target="_blank" class="gate-button">OPEN SECURE GATEWAY</a>', unsafe_allow_html=True)

# --- LOGIC ---
def check_focus():
    if time.time() < st.session_state.immunity_end: return True, None, None
    try:
        active_window = gw.getActiveWindowTitle()
        if not active_window: return True, None, None
        title = active_window.lower()
        triggered = next((app for app in DISTRACTING_APPS if app in title), None)
        if triggered:
            if any(edu in title for edu in WHITELIST): return True, None, None
            return False, triggered, active_window
        return True, None, None
    except: return True, None, None

def log_distraction(category, full_title):
    st.session_state.distractions += 1
    st.session_state.total_penalty += 5
    timestamp = datetime.now().strftime("%H:%M:%S")
    display_cat = category.capitalize()
    if display_cat in st.session_state.distraction_log:
        st.session_state.distraction_log[display_cat]['count'] += 1
        st.session_state.distraction_log[display_cat]['evidence'] = full_title
    else:
        st.session_state.distraction_log[display_cat] = {'count': 1, 'last_seen': timestamp, 'evidence': full_title}

def format_time(seconds):
    mins, secs = divmod(seconds, 60)
    return f"{mins:02d}:{secs:02d}"

# --- MAIN DASHBOARD ---
st.title("Focus Guard AI")
st.markdown("<p style='color:#64748b; font-size:0.7rem; letter-spacing:1px; text-transform:uppercase;'>Private Cognitive Security Dashboard</p>", unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)
with m1: m_score = st.empty()
with m2: m_breaches = st.empty()
with m3: m_cycle = st.empty()
with m4: m_status = st.empty()

st.markdown('<div class="timer-container">', unsafe_allow_html=True)
status_placeholder = st.empty()
timer_placeholder = st.empty()
st.markdown('</div>', unsafe_allow_html=True)
progress_placeholder = st.empty()

if not st.session_state.is_running:
    if st.button("INITIATE SECURITY SHIELD", use_container_width=True, type="primary"):
        st.session_state.is_running, st.session_state.distractions, st.session_state.total_penalty, st.session_state.distraction_log, st.session_state.current_cycle = True, 0, 0, {}, 1
        st.rerun()
else:
    if st.button("ABORT MISSION", use_container_width=True):
        st.session_state.is_running = False
        st.rerun()

# --- THE CYCLE ENGINE ---
if st.session_state.is_running:
    if study_goal:
        st.markdown(f"<p style='text-align:center; color:#475569; font-weight:600; text-transform:uppercase;'>TARGET // {study_goal}</p>", unsafe_allow_html=True)

    for cycle in range(st.session_state.current_cycle, total_cycles + 1):
        st.session_state.current_cycle = cycle
        
        # STUDY PHASE
        total_study_sec = study_mins * 60
        for s in range(total_study_sec, 0, -1):
            if not st.session_state.is_running: break
            timer_placeholder.markdown(f'<p class="timer-text">{format_time(s)}</p>', unsafe_allow_html=True)
            status_placeholder.markdown(f'<span class="status-badge mode-study">Shielding Cycle {cycle}/{total_cycles}</span>', unsafe_allow_html=True)
            progress_placeholder.progress((total_study_sec - s) / total_study_sec)
            
            # Monitoring
            if s % 5 == 0:
                focused, cat, title = check_focus()
                if not focused:
                    log_distraction(cat, title)
                    notification.notify(title="FOCUS BREACHED", message=f"Distraction: {cat}")
            
            # Update Metrics
            m_score.metric("INTEGRITY", f"{max(0, 100 - st.session_state.total_penalty)}%")
            m_breaches.metric("VIOLATIONS", f"X{st.session_state.distractions}")
            m_cycle.metric("PHASE", f"{cycle}/{total_cycles}")
            m_status.metric("MODE", "STUDY")
            time.sleep(1)
        
        if not st.session_state.is_running: break

        # BREAK PHASE
        if cycle < total_cycles:
            total_break_sec = break_mins * 60
            for s in range(total_break_sec, 0, -1):
                if not st.session_state.is_running: break
                timer_placeholder.markdown(f'<p class="timer-text" style="color:#34d399;">{format_time(s)}</p>', unsafe_allow_html=True)
                status_placeholder.markdown(f'<span class="status-badge mode-break" style="color:#34d399; border-color:#34d399;">System Recharge</span>', unsafe_allow_html=True)
                progress_placeholder.progress((total_break_sec - s) / total_break_sec)
                
                m_status.metric("MODE", "BREAK")
                time.sleep(1)
            notification.notify(title="Focus Guard", message="Break over! Ready to focus?")

    st.session_state.is_running = False
    st.balloons()
    st.rerun()

# --- THE BREACH LOG ---
if st.session_state.distraction_log:
    st.markdown("<br><h3 style='font-size: 0.8rem; font-weight: 800; color:#64748b; letter-spacing:2px;'>LOCAL EVIDENCE LOG</h3>", unsafe_allow_html=True)
    for app, data in sorted(st.session_state.distraction_log.items(), key=lambda x: x[1]['count'], reverse=True):
        st.markdown(f"""
            <div class="compact-msg">
                <div style="display: flex; flex-direction: column; overflow: hidden;">
                    <b style="color:#ffffff; text-transform: uppercase;">{app}</b>
                    <span class="evidence-text">{data['evidence']}</span>
                </div>
                <span class="multiplier-tag">x{data['count']}</span>
            </div>
        """, unsafe_allow_html=True)
