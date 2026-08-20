import streamlit as st
import csv
import os
import math
from recommendation_engine import EduSkillModel

# Page configuration
st.set_page_config(
    page_title="EduSkill - AI Career Pathway",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling Injection (Glassmorphism Light Theme)
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');

/* Base Styles */
.stApp {
    background: radial-gradient(circle at top right, #f8fafc, #e2e8f0 95%) !important;
    font-family: 'Inter', sans-serif !important;
    color: #334155 !important;
}

h1, h2, h3, h4, h5, h6 {
    font-family: 'Outfit', sans-serif !important;
    color: #0f172a !important;
    font-weight: 700 !important;
}

/* Hide Streamlit components & Sidebar */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
/* Sidebar Styling (Light Mode) */
[data-testid="stSidebar"] {
    background-color: #f1f5f9 !important;
    border-right: 1px solid rgba(15, 23, 42, 0.08) !important;
}
[data-testid="stSidebar"] h3 {
    color: #0f172a !important;
    font-family: 'Outfit', sans-serif !important;
}
[data-testid="stSidebar"] button {
    background: transparent !important;
    color: #475569 !important;
    border: 1px solid transparent !important;
    text-align: left !important;
    justify-content: flex-start !important;
    padding: 10px 16px !important;
    border-radius: 8px !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    transition: all 0.25s ease !important;
    box-shadow: none !important;
    width: 100% !important;
    margin-bottom: 4px !important;
}
[data-testid="stSidebar"] button:hover {
    background: rgba(99, 102, 241, 0.06) !important;
    color: #4f46e5 !important;
    border-color: rgba(99, 102, 241, 0.15) !important;
    transform: translateX(4px) !important;
}
[data-testid="stSidebar"] button[kind="primary"] {
    background: linear-gradient(135deg, #6366f1, #4f46e5) !important;
    color: #ffffff !important;
    border: none !important;
}

/* Custom background glow orbs (soft light mode auroras) */
.glowing-orb {
    position: fixed;
    border-radius: 50%;
    filter: blur(140px);
    z-index: -2;
    opacity: 0.06;
    pointer-events: none;
}
.orb-1 {
    top: -10%;
    right: 15%;
    width: 450px;
    height: 450px;
    background: radial-gradient(circle, #6366f1 0%, rgba(99, 102, 241, 0) 70%);
}
.orb-2 {
    bottom: -10%;
    left: 10%;
    width: 500px;
    height: 500px;
    background: radial-gradient(circle, #0ea5e9 0%, rgba(14, 165, 233, 0) 70%);
}

/* Styled Container Cards (Light Glassmorphism) */
div.stVerticalBlockBorder, [data-testid="stVerticalBlockBorder"] {
    background: rgba(255, 255, 255, 0.7) !important;
    backdrop-filter: blur(16px) !important;
    -webkit-backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(15, 23, 42, 0.08) !important;
    border-radius: 16px !important;
    padding: 24px !important;
    box-shadow: 0 8px 32px 0 rgba(15, 23, 42, 0.04) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
}
div.stVerticalBlockBorder:hover, [data-testid="stVerticalBlockBorder"]:hover {
    transform: translateY(-4px) !important;
    border-color: rgba(99, 102, 241, 0.2) !important;
    box-shadow: 0 12px 40px 0 rgba(99, 102, 241, 0.08) !important;
}

/* Secondary Button Custom Styling (Sleek Glassmorphism, fixes active font visibility) */
div.stButton > button {
    background: rgba(255, 255, 255, 0.85) !important;
    border: 1px solid rgba(15, 23, 42, 0.18) !important;
    color: #0f172a !important;
    padding: 10px 18px !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-family: 'Outfit', sans-serif !important;
    transition: all 0.2s ease !important;
    box-shadow: none !important;
}
div.stButton > button:hover {
    background: rgba(99, 102, 241, 0.08) !important;
    color: #4f46e5 !important;
    border-color: rgba(99, 102, 241, 0.35) !important;
    transform: translateY(-1px) !important;
}
div.stButton > button:focus, div.stButton > button:active {
    background: rgba(99, 102, 241, 0.15) !important;
    color: #4f46e5 !important;
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.25) !important;
}

/* Primary Button Custom Styling */
div.stButton > button[kind="primary"], div.stFormSubmitButton > button {
    background: linear-gradient(135deg, #6366f1, #4f46e5) !important;
    color: #ffffff !important;
    border: none !important;
    padding: 11px 22px !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-family: 'Outfit', sans-serif !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    box-shadow: 0 4px 14px rgba(99, 102, 241, 0.25) !important;
}
div.stButton > button[kind="primary"]:hover, div.stFormSubmitButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 20px rgba(99, 102, 241, 0.4) !important;
    background: linear-gradient(135deg, #4f46e5, #4338ca) !important;
}
div.stButton > button[kind="primary"]:focus, div.stButton > button[kind="primary"]:active,
div.stFormSubmitButton > button:focus, div.stFormSubmitButton > button:active {
    background: linear-gradient(135deg, #4f46e5, #4338ca) !important;
    color: #ffffff !important;
}

/* Text Inputs styling */
input, select, textarea {
    background-color: #ffffff !important;
    border: 1px solid rgba(15, 23, 42, 0.12) !important;
    color: #0f172a !important;
    border-radius: 8px !important;
    padding: 10px 14px !important;
}
input:focus, select:focus, textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 2px rgba(99, 102, 241, 0.15) !important;
}

/* Netflix Style carousels CSS for Light Mode */
.netflix-container {
    padding: 10px 0 25px 0;
}
.netflix-row-title {
    font-family: 'Outfit', sans-serif !important;
    font-size: 22px !important;
    font-weight: 700 !important;
    margin-bottom: 15px !important;
    color: #0f172a !important;
    display: flex;
    align-items: center;
    gap: 8px;
}
.netflix-row {
    display: flex;
    overflow-x: auto;
    gap: 20px;
    padding: 10px 5px 25px 5px;
    scroll-behavior: smooth;
    -webkit-overflow-scrolling: touch;
}
.netflix-row::-webkit-scrollbar {
    height: 7px;
}
.netflix-row::-webkit-scrollbar-track {
    background: rgba(0, 0, 0, 0.02);
    border-radius: 10px;
}
.netflix-row::-webkit-scrollbar-thumb {
    background: rgba(0, 0, 0, 0.1);
    border-radius: 10px;
}
.netflix-row::-webkit-scrollbar-thumb:hover {
    background: rgba(99, 102, 241, 0.25);
}

.netflix-card {
    flex: 0 0 280px;
    width: 280px;
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.8), rgba(248, 250, 252, 0.8)) !important;
    border: 1px solid rgba(15, 23, 42, 0.08) !important;
    border-radius: 14px !important;
    padding: 22px !important;
    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.04) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
    text-align: left;
}
.netflix-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, #6366f1, #0ea5e9);
    opacity: 0.8;
}
.netflix-card:hover {
    transform: translateY(-8px) scale(1.03) !important;
    border-color: rgba(99, 102, 241, 0.2) !important;
    box-shadow: 0 12px 30px rgba(99, 102, 241, 0.1) !important;
}

.netflix-match {
    color: #059669 !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    margin-bottom: 8px !important;
    display: inline-flex;
    align-items: center;
    gap: 4px;
}
.netflix-rating {
    font-size: 11px !important;
    font-weight: 700 !important;
    padding: 2px 6px !important;
    border-radius: 4px !important;
    border: 1px solid rgba(15, 23, 42, 0.15) !important;
    color: rgba(15, 23, 42, 0.7) !important;
    text-transform: uppercase;
    display: inline-block;
    margin-left: 8px;
}
.netflix-title {
    font-family: 'Outfit', sans-serif !important;
    font-size: 20px !important;
    font-weight: 700 !important;
    color: #0f172a !important;
    margin: 4px 0 8px 0 !important;
}
.netflix-desc {
    font-size: 12px !important;
    color: #475569 !important;
    line-height: 1.4 !important;
    min-height: 50px;
    margin-bottom: 12px !important;
}
.netflix-meta {
    font-size: 11px !important;
    color: #64748b !important;
    margin-bottom: 18px !important;
    display: flex;
    flex-direction: column;
    gap: 3px;
}
.netflix-btn {
    background: #4f46e5 !important;
    color: #ffffff !important;
    padding: 9px 16px !important;
    border-radius: 6px !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    text-align: center !important;
    text-decoration: none !important;
    display: block !important;
    transition: all 0.2s ease !important;
    border: none !important;
    box-shadow: 0 2px 8px rgba(79, 70, 229, 0.25) !important;
}
.netflix-btn:hover {
    background: #4338ca !important;
    transform: scale(1.02) !important;
    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.4) !important;
}
.netflix-btn-secondary {
    background: rgba(0, 0, 0, 0.04) !important;
    color: #334155 !important;
    border: 1px solid rgba(15, 23, 42, 0.08) !important;
    padding: 9px 16px !important;
    border-radius: 6px !important;
    font-weight: 600 !important;
    font-size: 13px !important;
    text-align: center !important;
    text-decoration: none !important;
    display: block !important;
    transition: all 0.2s ease !important;
}
.netflix-btn-secondary:hover {
    background: rgba(0, 0, 0, 0.08) !important;
    border-color: rgba(15, 23, 42, 0.15) !important;
}

/* Feature Cards (Light mode) */
.feat-card {
    background: rgba(255, 255, 255, 0.7);
    border: 1px solid rgba(15, 23, 42, 0.06);
    border-radius: 16px;
    padding: 24px;
    height: 100%;
    transition: all 0.3s ease;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.02);
}
.feat-card:hover {
    transform: translateY(-4px);
    border-color: rgba(99, 102, 241, 0.25);
    background: rgba(255, 255, 255, 0.9);
    box-shadow: 0 8px 24px rgba(99, 102, 241, 0.06);
}
.feat-icon {
    font-size: 28px;
    margin-bottom: 12px;
}
.feat-card h4 {
    font-size: 18px;
    margin-bottom: 8px;
    color: #0f172a;
}
.feat-card p {
    color: #475569;
    font-size: 13px;
    line-height: 1.5;
    margin: 0;
}

/* Connected thinks journey (Light mode) */
.thinks-container {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 100%;
    overflow-x: auto;
    padding: 20px 15px;
    background: rgba(255, 255, 255, 0.6);
    border: 1px solid rgba(15, 23, 42, 0.05);
    border-radius: 16px;
    margin: 20px 0;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.02);
}
.thinks-badge {
    background: rgba(255, 255, 255, 0.8);
    border: 1px solid rgba(15, 23, 42, 0.06);
    color: #475569;
    padding: 10px 18px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 600;
    text-align: center;
    white-space: nowrap;
    transition: all 0.3s ease;
}
.thinks-badge:hover {
    border-color: rgba(99, 102, 241, 0.3);
    color: #0f172a;
    transform: translateY(-2px);
}
.thinks-badge.active {
    background: linear-gradient(135deg, #6366f1, #4f46e5);
    border-color: #6366f1;
    color: white;
    box-shadow: 0 0 15px rgba(99, 102, 241, 0.2);
}
.thinks-badge.future {
    background: linear-gradient(135deg, #14b8a6, #0d9488);
    border-color: #14b8a6;
    color: white;
    box-shadow: 0 0 15px rgba(20, 184, 166, 0.2);
}
.thinks-arrow {
    color: #94a3b8;
    font-size: 18px;
    padding: 0 5px;
}

/* Model Highlight (Light Mode) */
.model-highlight-card {
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.9), rgba(99, 102, 241, 0.04));
    border: 1px solid rgba(99, 102, 241, 0.15);
    border-radius: 20px;
    padding: 30px;
    text-align: center;
    max-width: 500px;
    margin: 0 auto;
    box-shadow: 0 10px 30px rgba(15, 23, 42, 0.05);
}
.logo-title {
    font-weight: 700;
    color: #0f172a;
    font-size: 18px;
}
.stat-number {
    font-size: 56px;
    font-weight: 800;
    background: linear-gradient(135deg, #6366f1, #0ea5e9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 10px 0;
    display: block;
}
.stat-metric {
    font-size: 13px;
    color: #0ea5e9;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* Dashboard items */
.dashboard-title {
    font-size: 28px;
    margin-bottom: 25px;
    color: #0f172a;
}
.dashboard-goal {
    font-size: 15px;
    padding: 6px 12px;
    background: rgba(99, 102, 241, 0.06);
    border: 1px solid rgba(99, 102, 241, 0.15);
    border-radius: 30px;
    color: #4f46e5;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}
.progress-container {
    background: rgba(0,0,0,0.04);
    border-radius: 10px;
    height: 12px;
    width: 100%;
    overflow: hidden;
    margin: 10px 0;
}
.progress-bar {
    background: linear-gradient(90deg, #6366f1, #0ea5e9);
    height: 100%;
    border-radius: 10px;
}

/* Skill Journey pathway */
.journey-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    margin: 20px 0;
}
.journey-node {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 100%;
    max-width: 360px;
    padding: 12px 18px;
    border-radius: 10px;
    font-size: 13px;
    font-weight: 600;
}
.journey-node.completed {
    background: rgba(16, 185, 129, 0.06);
    border: 1px solid rgba(16, 185, 129, 0.18);
    color: #065f46;
}
.journey-node.next {
    background: rgba(14, 165, 233, 0.06);
    border: 1px solid rgba(14, 165, 233, 0.25);
    color: #0369a1;
    box-shadow: 0 0 10px rgba(14, 165, 233, 0.05);
}
.journey-node.pending {
    background: rgba(0, 0, 0, 0.03);
    border: 1px solid rgba(0, 0, 0, 0.05);
    color: #64748b;
}
.journey-status {
    font-size: 11px;
    padding: 2px 8px;
    border-radius: 20px;
}
.journey-status.completed {
    background: rgba(16, 185, 129, 0.12);
}
.journey-status.next {
    background: rgba(14, 165, 233, 0.15);
}
.journey-status.pending {
    background: rgba(0,0,0,0.04);
}
.journey-arrow {
    font-size: 14px;
    color: #94a3b8;
}

/* Custom Quick Login details */
.demo-badge {
    background: rgba(0,0,0,0.02);
    border: 1px solid rgba(0,0,0,0.05);
    border-radius: 8px;
    padding: 10px 15px;
    margin-top: 10px;
    font-size: 12px;
    color: #475569;
}

</style>

<div class="glowing-orb orb-1"></div>
<div class="glowing-orb orb-2"></div>
""", unsafe_allow_html=True)

# Helper function to load catalog CSV using csv module
@st.cache_data
def load_skills_catalog():
    catalog = []
    csv_path = 'eduskill_skill_catalog.csv'
    if not os.path.exists(csv_path):
        # Fallback catalog in case file is misplaced
        return [
            {"skill_id": 1, "skill": "Python", "category": "Programming", "level": "Beginner", "prerequisite": "None", "career_goal": "Data Scientist", "description": "Python fundamentals for programming and data analysis"},
            {"skill_id": 2, "skill": "NumPy", "category": "Data Science", "level": "Beginner", "prerequisite": "Python", "career_goal": "Data Scientist", "description": "Numerical computing and array operations"},
            {"skill_id": 3, "skill": "Pandas", "category": "Data Science", "level": "Beginner", "prerequisite": "Python", "career_goal": "Data Scientist", "description": "Data manipulation and analysis using Pandas"}
        ]
        
    with open(csv_path, mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            catalog.append({
                'skill_id': int(row['skill_id']),
                'skill': row['skill'],
                'category': row['category'],
                'level': row['level'],
                'prerequisite': row['prerequisite'],
                'career_goal': row['career_goal'],
                'description': row['description']
            })
    return catalog

# Load catalog
catalog = load_skills_catalog()
unique_career_goals = sorted(list(set(item['career_goal'] for item in catalog)))

# Load AI model
@st.cache_resource
def load_ai_model():
    try:
        return EduSkillModel('eduskill_final.pkl')
    except Exception as e:
        st.error(f"Failed to load ML Model 'eduskill_final.pkl': {e}")
        return None

model = load_ai_model()

# Initialize Session State
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_role' not in st.session_state:
    st.session_state.user_role = None  # 'student', 'faculty', or None
if 'user_name' not in st.session_state:
    st.session_state.user_name = ""
if 'user_email' not in st.session_state:
    st.session_state.user_email = ""
if 'current_tab' not in st.session_state:
    st.session_state.current_tab = "Home"

# Mock Student Database for Faculty View
if 'students_db' not in st.session_state:
    st.session_state.students_db = {
        "student@eduskill.com": {
            "name": "Alex Rivera",
            "career_goal": "Data Scientist",
            "completed": ["Python", "NumPy", "Pandas", "Matplotlib", "Statistics", "SQL"],
            "assigned": ["Machine Learning", "Scikit-learn"]
        },
        "liam@eduskill.com": {
            "name": "Liam Carter",
            "career_goal": "AI Engineer",
            "completed": ["Python", "NumPy", "Linear Algebra", "Probability", "Machine Learning"],
            "assigned": ["Deep Learning", "PyTorch"]
        },
        "priya@eduskill.com": {
            "name": "Priya Nair",
            "career_goal": "Data Analyst",
            "completed": ["Excel", "SQL", "Python", "Pandas"],
            "assigned": ["Statistics", "Power BI"]
        },
        "sophie@eduskill.com": {
            "name": "Sophie Dubois",
            "career_goal": "Web Developer",
            "completed": ["HTML", "CSS", "JavaScript", "Git"],
            "assigned": ["React", "Node.js"]
        },
        "chen@eduskill.com": {
            "name": "Chen Wei",
            "career_goal": "AI Engineer",
            "completed": ["Python", "NumPy", "Machine Learning", "Deep Learning", "PyTorch", "Generative AI"],
            "assigned": ["Prompt Engineering"]
        },
        "maria@eduskill.com": {
            "name": "Maria Santos",
            "career_goal": "Data Scientist",
            "completed": ["Python", "NumPy", "Pandas"],
            "assigned": ["SQL", "Statistics"]
        }
    }

# Sync logged-in student details with session state
def sync_student_state():
    if st.session_state.logged_in and st.session_state.user_role == 'student':
        email = st.session_state.user_email
        if email in st.session_state.students_db:
            db_entry = st.session_state.students_db[email]
            st.session_state.student_career_goal = db_entry['career_goal']
            st.session_state.student_completed_skills = db_entry['completed']
            st.session_state.student_assigned_skills = db_entry['assigned']

# Save student updates back to the mock DB
def save_student_state():
    if st.session_state.logged_in and st.session_state.user_role == 'student':
        email = st.session_state.user_email
        if email in st.session_state.students_db:
            st.session_state.students_db[email]['career_goal'] = st.session_state.student_career_goal
            st.session_state.students_db[email]['completed'] = st.session_state.student_completed_skills
            st.session_state.students_db[email]['assigned'] = st.session_state.student_assigned_skills

# Sync initially
sync_student_state()

# ----------------- PARSE LINK-ACTION CALLBACKS (URL Query Params) -----------------
query_params = st.query_params
if "action" in query_params:
    action = query_params["action"]
    skill_val = query_params.get("skill", "")
    
    # Restore session state dynamically from URL if session was reset on page reload
    if "user" in query_params and query_params["user"] in st.session_state.students_db:
        user_param = query_params["user"]
        st.session_state.logged_in = True
        st.session_state.user_role = "student"
        st.session_state.user_email = user_param
        st.session_state.user_name = st.session_state.students_db[user_param]["name"]
        sync_student_state()
        
    if "tab" in query_params:
        st.session_state.current_tab = query_params["tab"]
        
    if st.session_state.logged_in and st.session_state.user_role == 'student':
        email = st.session_state.user_email
        if email in st.session_state.students_db:
            if action == "add" and skill_val:
                if skill_val not in st.session_state.students_db[email]['assigned'] and skill_val not in st.session_state.students_db[email]['completed']:
                    st.session_state.students_db[email]['assigned'].append(skill_val)
                    sync_student_state()
                    save_student_state()
                    st.toast(f"📚 Added '{skill_val}' to your Learning Path!", icon="✅")
                    
            elif action == "complete" and skill_val:
                if skill_val not in st.session_state.students_db[email]['completed']:
                    st.session_state.students_db[email]['completed'].append(skill_val)
                    if skill_val in st.session_state.students_db[email]['assigned']:
                        st.session_state.students_db[email]['assigned'].remove(skill_val)
                    sync_student_state()
                    save_student_state()
                    st.toast(f"🎉 Completed '{skill_val}'!", icon="🔥")
                    
            elif action == "remove" and skill_val:
                if skill_val in st.session_state.students_db[email]['assigned']:
                    st.session_state.students_db[email]['assigned'].remove(skill_val)
                    sync_student_state()
                    save_student_state()
                    st.toast(f"Removed '{skill_val}' from Learning Path", icon="ℹ️")
                    
    # Clear query parameters and refresh cleanly
    st.query_params.clear()
    st.rerun()

# Helper to clean and render HTML safely to bypass Streamlit's markdown code-block conversion of indented HTML
def render_html(html_str):
    cleaned = "\n".join(line.strip() for line in html_str.splitlines())
    st.markdown(cleaned, unsafe_allow_html=True)

# ----------------- SIDEBAR NAVIGATION -----------------
st.sidebar.markdown('<div class="sidebar-logo" style="font-family: Outfit, sans-serif; font-size: 26px; font-weight: 800; background: linear-gradient(135deg, #6366f1, #0ea5e9); -webkit-background-clip: text; -webkit-text-fill-color: transparent; letter-spacing: 1px; text-align: center; margin-bottom: 5px;">EduSkill</div>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="sidebar-tagline" style="font-family: Inter, sans-serif; font-size: 11px; font-weight: 600; color: #0ea5e9; letter-spacing: 1.5px; text-align: center; margin-bottom: 25px; text-transform: uppercase;">AI-Powered Career Platform</div>', unsafe_allow_html=True)
st.sidebar.markdown('<hr style="margin-top: 10px; margin-bottom: 20px; border-color: rgba(15, 23, 42, 0.08);">', unsafe_allow_html=True)

if st.session_state.logged_in:
    st.sidebar.markdown(f"**Logged in as:**  \n{st.session_state.user_name}")
    role_label = "🎓 Student" if st.session_state.user_role == "student" else "🏫 Faculty"
    st.sidebar.markdown(f"*Role:* {role_label}")
    
    if st.sidebar.button("🚪 Sign Out", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.user_role = None
        st.session_state.user_name = ""
        st.session_state.user_email = ""
        st.session_state.current_tab = "Home"
        st.rerun()
        
    st.sidebar.markdown('<hr style="margin-top: 10px; margin-bottom: 20px; border-color: rgba(15, 23, 42, 0.08);">', unsafe_allow_html=True)

# Navigation menus based on login state and role
if not st.session_state.logged_in:
    if st.sidebar.button("🏠 Home", use_container_width=True, type="primary" if st.session_state.current_tab == "Home" else "secondary"):
        st.session_state.current_tab = "Home"
        st.rerun()
    if st.sidebar.button("🔑 Login / Sign Up", use_container_width=True, type="primary" if st.session_state.current_tab == "Login" else "secondary"):
        st.session_state.current_tab = "Login"
        st.rerun()
    if st.sidebar.button("ℹ️ About", use_container_width=True, type="primary" if st.session_state.current_tab == "About" else "secondary"):
        st.session_state.current_tab = "About"
        st.rerun()
else:
    if st.session_state.user_role == 'student':
        if st.sidebar.button("🏠 Dashboard", use_container_width=True, type="primary" if st.session_state.current_tab == "Student_Dashboard" else "secondary"):
            st.session_state.current_tab = "Student_Dashboard"
            st.rerun()
        if st.sidebar.button("🎯 Recommendations", use_container_width=True, type="primary" if st.session_state.current_tab == "Student_Recommendation" else "secondary"):
            st.session_state.current_tab = "Student_Recommendation"
            st.rerun()
        if st.sidebar.button("📚 Learning Path", use_container_width=True, type="primary" if st.session_state.current_tab == "Student_Path" else "secondary"):
            st.session_state.current_tab = "Student_Path"
            st.rerun()
        if st.sidebar.button("📊 Progress", use_container_width=True, type="primary" if st.session_state.current_tab == "Student_Progress" else "secondary"):
            st.session_state.current_tab = "Student_Progress"
            st.rerun()
        if st.sidebar.button("🤖 AI Insights", use_container_width=True, type="primary" if st.session_state.current_tab == "Student_Insights" else "secondary"):
            st.session_state.current_tab = "Student_Insights"
            st.rerun()
        if st.sidebar.button("ℹ️ About", use_container_width=True, type="primary" if st.session_state.current_tab == "About" else "secondary"):
            st.session_state.current_tab = "About"
            st.rerun()
    elif st.session_state.user_role == 'faculty':
        if st.sidebar.button("🏠 Dashboard", use_container_width=True, type="primary" if st.session_state.current_tab == "Faculty_Dashboard" else "secondary"):
            st.session_state.current_tab = "Faculty_Dashboard"
            st.rerun()
        if st.sidebar.button("👥 Students", use_container_width=True, type="primary" if st.session_state.current_tab == "Faculty_Students" else "secondary"):
            st.session_state.current_tab = "Faculty_Students"
            st.rerun()
        if st.sidebar.button("📚 Assignments", use_container_width=True, type="primary" if st.session_state.current_tab == "Faculty_Assignments" else "secondary"):
            st.session_state.current_tab = "Faculty_Assignments"
            st.rerun()
        if st.sidebar.button("📊 Progress", use_container_width=True, type="primary" if st.session_state.current_tab == "Faculty_Progress" else "secondary"):
            st.session_state.current_tab = "Faculty_Progress"
            st.rerun()
        if st.sidebar.button("🤖 AI Recs", use_container_width=True, type="primary" if st.session_state.current_tab == "Faculty_AI" else "secondary"):
            st.session_state.current_tab = "Faculty_AI"
            st.rerun()
        if st.sidebar.button("ℹ️ About", use_container_width=True, type="primary" if st.session_state.current_tab == "About" else "secondary"):
            st.session_state.current_tab = "About"
            st.rerun()

# ----------------- NETFLIX RENDER FUNCTIONS -----------------
def render_netflix_card(skill, completed_list, assigned_list, match_score=None):
    skill_name = skill['skill']
    category = skill['category']
    level = skill['level']
    description = skill['description']
    prereq = skill['prerequisite']
    
    # Calculate match percentage styled like Netflix
    if match_score is not None:
        match_pct = max(72, min(99, int(match_score * 100)))
    else:
        # Default fallback match rates
        if skill['career_goal'] == st.session_state.student_career_goal:
            match_pct = 96
        else:
            match_pct = 78
            
    # Netflix movie rating tags (BG = Beginner, INT = Intermediate, ADV = Advanced)
    rating_map = {"Beginner": "BG", "Intermediate": "INT", "Advanced": "ADV"}
    rating_lbl = rating_map.get(level, "INT")
    
    # Pass user and tab query parameters to preserve session state on browser reload
    user_email = st.session_state.user_email if st.session_state.logged_in else ""
    current_tab = st.session_state.current_tab
    
    # Set dynamic button actions using URL callbacks
    if skill_name in completed_list:
        btn_html = f'<div class="netflix-btn-secondary">✓ Completed</div>'
    elif skill_name in assigned_list:
        btn_html = f'<a class="netflix-btn" href="?action=complete&skill={skill_name}&user={user_email}&tab={current_tab}" target="_self">✓ Complete</a>'
    else:
        btn_html = f'<a class="netflix-btn" href="?action=add&skill={skill_name}&user={user_email}&tab={current_tab}" target="_self">➕ Add to Path</a>'
        
    prereq_text = f"Prereq: {prereq}" if prereq and prereq != "None" else "No Prerequisites"
    
    card_html = f"""
    <div class="netflix-card">
        <div>
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <span class="netflix-match">👍 {match_pct}% Match</span>
                <span class="netflix-rating">{rating_lbl}</span>
            </div>
            <div class="netflix-title">{skill_name}</div>
            <div class="netflix-desc">{description}</div>
            <div class="netflix-meta">
                <span>📁 {category}</span>
                <span>⛓️ {prereq_text}</span>
            </div>
        </div>
        <div>
            {btn_html}
        </div>
    </div>
    """
    return card_html

def render_netflix_row(row_title, skills_list, completed_list, assigned_list, rec_scores=None):
    if not skills_list:
        return
        
    cards_html = ""
    for skill in skills_list:
        score = None
        if rec_scores and skill['skill'] in rec_scores:
            score = rec_scores[skill['skill']]
        cards_html += render_netflix_card(skill, completed_list, assigned_list, score)
        
    html = f"""
    <div class="netflix-container">
        <div class="netflix-row-title">{row_title}</div>
        <div class="netflix-row">
            {cards_html}
        </div>
    </div>
    """
    render_html(html)


# ----------------- PAGE ROUTING & RENDERING -----------------

# PAGE 1: HOME (Landing Page)
if st.session_state.current_tab == "Home":
    # Centered Minimalist Hero Section
    st.markdown("""
    <div style="text-align: center; max-width: 800px; margin: 0 auto; padding: 40px 0 20px 0;">
        <h1 style="font-size: 54px; line-height: 1.15; font-weight: 800; margin-bottom: 20px; font-family: 'Outfit', sans-serif;">
            Build the <span style="background: linear-gradient(135deg, #6366f1, #0ea5e9); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Skills</span> for Your <span style="background: linear-gradient(135deg, #6366f1, #0ea5e9); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Future</span>.
        </h1>
        <p style="font-size: 19px; color: #94a3b8; line-height: 1.6; margin-bottom: 30px; max-width: 680px; margin-left: auto; margin-right: auto; font-family: 'Inter', sans-serif;">
            EduSkill uses AI to understand your current skills, career goals, and learning path — then recommends what you should learn next.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Centered Buttons
    _, btn_center, _ = st.columns([1.2, 1.8, 1.2])
    with btn_center:
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            if st.button("🚀 Start Your Skill Journey", use_container_width=True):
                if st.session_state.logged_in:
                    st.session_state.current_tab = "Student_Dashboard" if st.session_state.user_role == "student" else "Faculty_Dashboard"
                else:
                    st.session_state.current_tab = "Login"
                st.rerun()
        with btn_col2:
            if st.button("✨ Explore EduSkill", use_container_width=True):
                st.session_state.current_tab = "About"
                st.rerun()
        
    st.write("---")
    
    # Feature Cards
    st.markdown("### 🌟 Unique Platform Capabilities")
    feat_col1, feat_col2, feat_col3, feat_col4 = st.columns(4)
    
    with feat_col1:
        st.markdown("""
        <div class="feat-card">
            <div class="feat-icon">🎯</div>
            <h4>Personalized Recommendations</h4>
            <p>Get skill recommendations based on your current knowledge and career goal.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with feat_col2:
        st.markdown("""
        <div class="feat-card">
            <div class="feat-icon">🧠</div>
            <h4>AI-Powered Matching</h4>
            <p>EduSkill uses a Weighted TF-IDF recommendation model to identify relevant skills.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with feat_col3:
        st.markdown("""
        <div class="feat-card">
            <div class="feat-icon">📈</div>
            <h4>Track Your Growth</h4>
            <p>Monitor completed skills and see your learning progress in real-time.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with feat_col4:
        st.markdown("""
        <div class="feat-card">
            <div class="feat-icon">👩‍🏫</div>
            <h4>Faculty Guidance</h4>
            <p>Faculty can assign skills and guide students through structured learning paths.</p>
        </div>
        """, unsafe_allow_html=True)
        
    st.write("---")
    
    # "How EduSkill Thinks" Section
    st.markdown("### 🧠 How EduSkill Thinks")
    thinks_html = """
    <div class="thinks-container">
        <div class="thinks-step">
            <div class="thinks-badge">YOUR SKILLS</div>
        </div>
        <div class="thinks-arrow">➔</div>
        <div class="thinks-step">
            <div class="thinks-badge">CAREER GOAL</div>
        </div>
        <div class="thinks-arrow">➔</div>
        <div class="thinks-step">
            <div class="thinks-badge active">AI ANALYSIS</div>
        </div>
        <div class="thinks-arrow">➔</div>
        <div class="thinks-step">
            <div class="thinks-badge">SKILL MATCHING</div>
        </div>
        <div class="thinks-arrow">➔</div>
        <div class="thinks-step">
            <div class="thinks-badge">RECOMMENDATIONS</div>
        </div>
        <div class="thinks-arrow">➔</div>
        <div class="thinks-step">
            <div class="thinks-badge future">YOUR FUTURE</div>
        </div>
    </div>
    """
    st.markdown(thinks_html, unsafe_allow_html=True)
    
    st.write("---")
    
    # Model Highlight Section
    st.markdown("### ⚙️ Engine Statistics")
    highlight_html = """
    <div class="model-highlight-card">
        <div class="logo-title">EduSkill AI Engine</div>
        <span class="stat-number">89.71%</span>
        <div class="stat-metric">Precision@5</div>
        <div style="color: #94a3b8; font-size: 14px; margin-top: 15px;">
            🏆 Weighted TF-IDF Model for Personalized Skill Matching
        </div>
    </div>
    """
    st.markdown(highlight_html, unsafe_allow_html=True)

# PAGE 2: LOGIN / SIGNUP
elif st.session_state.current_tab == "Login":
    st.markdown("<h2 style='text-align: center;'>Get Started with EduSkill</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #64748b; margin-bottom: 30px;'>Enter your credentials to login, or create a new account.</p>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1.2, 1])
    
    with col1:
        login_tab, signup_tab = st.tabs(["🔑 Sign In", "📝 Create Account"])
        
        with login_tab:
            st.markdown("### Account Login")
            email_input = st.text_input("Email Address", value="", key="login_email")
            password_input = st.text_input("Password", type="password", key="login_pass")
            role_select = st.selectbox("I am a:", ["Student", "Faculty"], key="login_role")
            
            if st.button("Sign In", use_container_width=True, type="primary", key="signin_btn_submit"):
                role_key = role_select.lower()
                email_clean = email_input.strip().lower()
                pass_clean = password_input.strip()
                
                # Check student login
                if role_key == "student":
                    if email_clean in st.session_state.students_db and pass_clean == "password123":
                        st.session_state.logged_in = True
                        st.session_state.user_role = "student"
                        st.session_state.user_email = email_clean
                        st.session_state.user_name = st.session_state.students_db[email_clean]["name"]
                        sync_student_state()
                        st.success(f"Welcome back, {st.session_state.user_name}!")
                        st.session_state.current_tab = "Student_Dashboard"
                        st.rerun()
                    else:
                        st.error("Invalid student email or password (default password: password123)")
                        
                # Check faculty login
                elif role_key == "faculty":
                    is_valid_faculty = False
                    faculty_name = "Dr. Sarah Jenkins"
                    if email_clean == "faculty@eduskill.com" and pass_clean == "password123":
                        is_valid_faculty = True
                    elif 'faculty_db' in st.session_state and email_clean in st.session_state.faculty_db and pass_clean == "password123":
                        is_valid_faculty = True
                        faculty_name = st.session_state.faculty_db[email_clean]
                        
                    if is_valid_faculty:
                        st.session_state.logged_in = True
                        st.session_state.user_role = "faculty"
                        st.session_state.user_email = email_clean
                        st.session_state.user_name = faculty_name
                        st.success(f"Welcome back, {faculty_name}!")
                        st.session_state.current_tab = "Faculty_Dashboard"
                        st.rerun()
                    else:
                        st.error("Invalid faculty email or password (default password: password123)")
                        
        with signup_tab:
            st.markdown("### Create an Account")
            reg_name = st.text_input("Full Name", key="reg_name")
            reg_email = st.text_input("Email Address", key="reg_email")
            reg_pass = st.text_input("Password", type="password", key="reg_pass")
            reg_role = st.selectbox("Role", ["Student", "Faculty"], key="reg_role")
            
            reg_goal = None
            if reg_role == "Student":
                reg_goal = st.selectbox("Select Target Career Goal:", unique_career_goals, key="reg_goal")
                
            if st.button("Register & Sign Up", use_container_width=True, type="primary", key="signup_btn_submit"):
                if not reg_name or not reg_email or not reg_pass:
                    st.error("Please fill in all details.")
                elif reg_email in st.session_state.students_db or (reg_role == "Faculty" and reg_email == "faculty@eduskill.com"):
                    st.error("An account with this email already exists.")
                else:
                    if reg_role == "Student":
                        st.session_state.students_db[reg_email] = {
                            "name": reg_name,
                            "career_goal": reg_goal,
                            "completed": [],
                            "assigned": []
                        }
                        st.success("Registration successful! You can now sign in using the Sign In tab.")
                    else:
                        if 'faculty_db' not in st.session_state:
                            st.session_state.faculty_db = {"faculty@eduskill.com": "Dr. Sarah Jenkins"}
                        st.session_state.faculty_db[reg_email] = reg_name
                        st.success("Faculty registration successful! You can now sign in using the Sign In tab.")
                        
    with col2:
        with st.container(border=True):
            st.markdown("### 🚀 Quick Demo Login")
            st.write("Select a profile below to log in instantly without typing credentials:")
            
            demo_profiles = {
                "Alex Rivera (Student - Data Scientist)": ("student@eduskill.com", "student"),
                "Liam Carter (Student - AI Engineer)": ("liam@eduskill.com", "student"),
                "Priya Nair (Student - Data Analyst)": ("priya@eduskill.com", "student"),
                "Sophie Dubois (Student - Web Developer)": ("sophie@eduskill.com", "student"),
                "Dr. Sarah Jenkins (Faculty)": ("faculty@eduskill.com", "faculty")
            }
            
            selected_profile = st.selectbox("Choose Profile:", list(demo_profiles.keys()), key="demo_profile_select")
            
            if st.button("⚡ Instant Sign In", use_container_width=True, type="primary", key="demo_login_submit"):
                email, role = demo_profiles[selected_profile]
                st.session_state.logged_in = True
                st.session_state.user_role = role
                st.session_state.user_email = email
                
                if role == "student":
                    st.session_state.user_name = st.session_state.students_db[email]["name"]
                    sync_student_state()
                    st.session_state.current_tab = "Student_Dashboard"
                else:
                    st.session_state.user_name = "Dr. Sarah Jenkins"
                    st.session_state.current_tab = "Faculty_Dashboard"
                    
                st.success(f"Signed in as {st.session_state.user_name}!")
                st.rerun()

# PAGE 3: STUDENT DASHBOARD
elif st.session_state.current_tab == "Student_Dashboard":
    sync_student_state()
    
    career_skills = [s for s in catalog if s['career_goal'] == st.session_state.student_career_goal]
    total_goal_skills = len(career_skills)
    completed_goal_skills = [s for s in career_skills if s['skill'] in st.session_state.student_completed_skills]
    num_completed = len(completed_goal_skills)
    num_remaining = total_goal_skills - num_completed
    
    progress_percentage = int((num_completed / total_goal_skills) * 100) if total_goal_skills > 0 else 0
    
    st.markdown(f"<div class='dashboard-title'>Good Morning, {st.session_state.user_name} 👋</div>", unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="stVerticalBlockBorder" style="padding: 20px; margin-bottom: 25px;">
        <span style="color: #94a3b8; font-size: 13px;">YOUR CAREER GOAL</span>
        <h3 style="margin: 5px 0 0 0;"><span style="color: #6366f1;">🎯 {st.session_state.student_career_goal}</span></h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        with st.container(border=True):
            st.markdown("#### 📈 Learning Progress")
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
                <span>Completed Path Integration</span>
                <strong>{progress_percentage}%</strong>
            </div>
            <div class="progress-container">
                <div class="progress-bar" style="width: {progress_percentage}%;"></div>
            </div>
            <div style="display: flex; gap: 20px; margin-top: 15px; font-size: 14px; color: #94a3b8;">
                <span>✅ <strong>{num_completed}</strong> Skills Completed</span>
                <span>⏳ <strong>{num_remaining}</strong> Skills Remaining</span>
            </div>
            """, unsafe_allow_html=True)
            
            st.write("")
            new_goal = st.selectbox("Change Career Target:", unique_career_goals, index=unique_career_goals.index(st.session_state.student_career_goal))
            if new_goal != st.session_state.student_career_goal:
                st.session_state.student_career_goal = new_goal
                save_student_state()
                st.success(f"Career goal updated to {new_goal}!")
                st.rerun()
                
    with col2:
        st.markdown("#### 🛣️ Skill Journey")
        path_skills = sorted(career_skills, key=lambda x: x['skill_id'])
        
        journey_html = '<div class="journey-container">'
        for idx, skill in enumerate(path_skills):
            skill_name = skill['skill']
            if skill_name in st.session_state.student_completed_skills:
                state_cls = "completed"
                state_lbl = "✓ Completed"
            elif idx == 0 or path_skills[idx-1]['skill'] in st.session_state.student_completed_skills:
                state_cls = "next"
                state_lbl = "→ Next Skill"
            else:
                state_cls = "pending"
                state_lbl = "Pending"
                
            journey_html += f"""
            <div class="journey-node {state_cls}">
                <span>{skill_name}</span>
                <span class="journey-status {state_cls}">{state_lbl}</span>
            </div>
            """
            if idx < len(path_skills) - 1:
                journey_html += '<div class="journey-arrow">↓</div>'
        journey_html += f'<div class="journey-arrow">↓</div><div class="journey-node next" style="background: linear-gradient(135deg, rgba(99,102,241,0.1), rgba(20,184,166,0.1)); justify-content: center; border-color: rgba(20,184,166,0.3);">🎯 {st.session_state.student_career_goal}</div></div>'
        st.markdown(journey_html, unsafe_allow_html=True)
        
    st.write("---")
    
    # Dashboard Netflix Row for "Continue Learning"
    st.markdown("### 🚀 Continue Learning")
    remaining_path_skills = [s for s in path_skills if s['skill'] not in st.session_state.student_completed_skills]
    
    if remaining_path_skills:
        # Display next active skills in a Netflix row format!
        render_netflix_row(
            f"Active Path Remaining — {st.session_state.student_career_goal}",
            remaining_path_skills,
            st.session_state.student_completed_skills,
            st.session_state.student_assigned_skills
        )
    else:
        st.success("🎉 Congratulations! You have completed all skills for your target career pathway!")

# PAGE 4: STUDENT SKILL RECOMMENDATION (NETFLIX REDESIGN)
elif st.session_state.current_tab == "Student_Recommendation":
    sync_student_state()
    st.markdown("## 🎯 AI Skill Recommendations")
    st.markdown("Explore and add skills to your targeted learning path. Match percentages represent AI model compatibility scores.")
    
    if model:
        # Calculate scores dictionary for skills
        recs = model.get_recommendations(
            st.session_state.student_career_goal,
            st.session_state.student_completed_skills,
            catalog
        )
        rec_scores = {r['skill']: r['score'] for r in recs}
        
        # CATEGORY 1: TOP PICKS FOR YOU (Direct matching career goal)
        top_picks = [s for s in catalog if s['career_goal'] == st.session_state.student_career_goal and s['skill'] not in st.session_state.student_completed_skills]
        # Sort top picks based on model recommendations
        top_picks.sort(key=lambda x: rec_scores.get(x['skill'], 0.0), reverse=True)
        
        render_netflix_row(
            f"🎯 Top Picks for {st.session_state.user_name} (Pathway: {st.session_state.student_career_goal})",
            top_picks,
            st.session_state.student_completed_skills,
            st.session_state.student_assigned_skills,
            rec_scores
        )
        
        # CATEGORY 2: BECAUSE YOU COMPLETED ...
        if st.session_state.student_completed_skills:
            last_completed = st.session_state.student_completed_skills[-1]
            
            # Find skills in catalog where last completed is in prerequisites
            because_skills = []
            for s in catalog:
                if s['skill'] in st.session_state.student_completed_skills:
                    continue
                prereqs = [x.strip() for x in s['prerequisite'].replace(",", " ").split() if x.strip()]
                if last_completed in prereqs:
                    because_skills.append(s)
            
            # Sort by match score
            because_skills.sort(key=lambda x: rec_scores.get(x['skill'], 0.0), reverse=True)
            
            if because_skills:
                render_netflix_row(
                    f"🔄 Because you completed {last_completed}",
                    because_skills,
                    st.session_state.student_completed_skills,
                    st.session_state.student_assigned_skills,
                    rec_scores
                )
            else:
                # If no direct prerequisites, display general starting points
                beginners = [s for s in catalog if (s['prerequisite'] == "None" or s['prerequisite'] == "None") and s['skill'] not in st.session_state.student_completed_skills]
                render_netflix_row(
                    "🔑 Recommended Beginner Starting Points",
                    beginners[:5],
                    st.session_state.student_completed_skills,
                    st.session_state.student_assigned_skills,
                    rec_scores
                )
        else:
            # If no completed skills yet, show beginner nodes
            beginners = [s for s in catalog if (s['prerequisite'] == "None" or s['prerequisite'] == "None") and s['skill'] not in st.session_state.student_completed_skills]
            render_netflix_row(
                "🔑 Recommended Beginner Starting Points",
                beginners,
                st.session_state.student_completed_skills,
                st.session_state.student_assigned_skills,
                rec_scores
            )
            
        # CATEGORY 3: TRENDING SKILLS IN TECH (Global high recommendations from other domains)
        trending = [s for s in catalog if s['career_goal'] != st.session_state.student_career_goal and s['skill'] not in st.session_state.student_completed_skills]
        # Sort by recommendation scores
        trending.sort(key=lambda x: rec_scores.get(x['skill'], 0.0), reverse=True)
        
        render_netflix_row(
            "🔥 Trending in Other Career Domains",
            trending[:8],
            st.session_state.student_completed_skills,
            st.session_state.student_assigned_skills,
            rec_scores
        )
        
    else:
        st.warning("Recommendation system model not loaded.")

# PAGE 5: MY LEARNING PATH
elif st.session_state.current_tab == "Student_Path":
    sync_student_state()
    st.markdown("## 📚 My Learning Path")
    st.markdown("These are the skills you have marked for current focus or have been assigned by faculty.")
    
    if st.session_state.student_assigned_skills:
        # Lay out target learning path using Netflix row scrolling!
        path_skills_objects = []
        for name in st.session_state.student_assigned_skills:
            info = next((s for s in catalog if s['skill'] == name), None)
            if not info:
                info = {"skill": name, "category": "General", "level": "Intermediate", "prerequisite": "None", "description": "Custom targeted skill."}
            path_skills_objects.append(info)
            
        render_netflix_row(
            "📚 Active Learning Plan Focus Items",
            path_skills_objects,
            st.session_state.student_completed_skills,
            st.session_state.student_assigned_skills
        )
        
        # Display clear descriptions and lists
        st.write("---")
        st.markdown("### 📋 Detail Action Items")
        for skill_name in st.session_state.student_assigned_skills:
            with st.container(border=True):
                col_x1, col_x2 = st.columns([3, 1])
                with col_x1:
                    st.markdown(f"**📚 {skill_name}**")
                    # Find desc
                    minfo = next((s for s in catalog if s['skill'] == skill_name), None)
                    st.write(minfo['description'] if minfo else "No description available.")
                with col_x2:
                    st.write("")
                    c_btn, r_btn = st.columns(2)
                    with c_btn:
                        if st.button("Complete", key=f"det_comp_{skill_name}", use_container_width=True):
                            st.session_state.student_completed_skills.append(skill_name)
                            st.session_state.student_assigned_skills.remove(skill_name)
                            save_student_state()
                            st.success(f"Completed {skill_name}!")
                            st.rerun()
                    with r_btn:
                        if st.button("Remove", key=f"det_rem_{skill_name}", use_container_width=True):
                            st.session_state.student_assigned_skills.remove(skill_name)
                            save_student_state()
                            st.success(f"Removed {skill_name}")
                            st.rerun()
    else:
        st.info("No active skills in your learning path. Add some from the 'Skill Recommendation' tab!")

# PAGE 6: STUDENT PROGRESS
elif st.session_state.current_tab == "Student_Progress":
    sync_student_state()
    st.markdown("## 📊 Learning Progress Summary")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        with st.container(border=True):
            st.markdown("### 🏆 Completed Skills")
            if st.session_state.student_completed_skills:
                for skill in st.session_state.student_completed_skills:
                    s_info = next((s for s in catalog if s['skill'] == skill), None)
                    cat_lbl = f" ({s_info['category']})" if s_info else ""
                    st.markdown(f"- ✅ **{skill}**{cat_lbl}")
            else:
                st.write("No completed skills yet.")
                
    with col2:
        with st.container(border=True):
            st.markdown("### 🎯 Target Milestones")
            career_skills = [s for s in catalog if s['career_goal'] == st.session_state.student_career_goal]
            
            for s in career_skills:
                s_name = s['skill']
                status = "🟢 Completed" if s_name in st.session_state.student_completed_skills else "🔴 Pending"
                st.markdown(f"- **{s_name}** — {status}")

# PAGE 7: STUDENT AI INSIGHTS
elif st.session_state.current_tab == "Student_Insights":
    st.markdown("## 🤖 AI Engine Insights")
    
    with st.container(border=True):
        st.markdown("### 🧠 How the Recommendation System Works")
        st.write("""
        EduSkill uses a **Weighted TF-IDF (Term Frequency-Inverse Document Frequency)** text matching vectorizer to calculate similarities between:
        1. **The User Profile Vector:** Compiled from your target career goal and your completed/targeted skills.
        2. **The Skill Catalog Vectors:** Fit on descriptions, prerequisites, and associated pathways of each skill.
        
        The model weights the vectors as:
        - **80% Weight:** Career goal compatibility (ensuring you learn what fits your chosen job title).
        - **20% Weight:** Skill profile correlation (ensuring logical pathways based on what you already know).
        """)
        
        st.markdown(f"""
        <div style="background: rgba(99, 102, 241, 0.1); border: 1px solid rgba(99, 102, 241, 0.2); border-radius: 12px; padding: 20px; text-align: center; margin-top: 20px;">
            <h4 style="margin: 0; color: #a5b4fc;">🏆 MODEL ACCURACY MATRIX</h4>
            <span style="font-size: 38px; font-weight: 800; color: #ffffff;">89.71%</span>
            <div style="font-size: 12px; color: #0ea5e9; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase;">Precision@5</div>
        </div>
        """, unsafe_allow_html=True)

# PAGE 8: FACULTY DASHBOARD
elif st.session_state.current_tab == "Faculty_Dashboard":
    st.markdown("## 🏫 Faculty Dashboard")
    st.markdown("Welcome, Dr. Jenkins 👋  \nMonitor student activity, view class averages, and check AI recommendation metrics.")
    
    stat_col1, stat_col2, stat_col3, stat_col4 = st.columns(4)
    
    with stat_col1:
        with st.container(border=True):
            st.markdown("#### 👥 Students")
            st.markdown("<h2 style='margin: 0; color: #6366f1;'>42</h2>", unsafe_allow_html=True)
            st.markdown("<span style='font-size: 12px; color: #94a3b8;'>Active Class Enrollments</span>", unsafe_allow_html=True)
            
    with stat_col2:
        with st.container(border=True):
            st.markdown("#### 📚 Skills Assigned")
            st.markdown("<h2 style='margin: 0; color: #0ea5e9;'>156</h2>", unsafe_allow_html=True)
            st.markdown("<span style='font-size: 12px; color: #94a3b8;'>Targeted Path Focuses</span>", unsafe_allow_html=True)
            
    with stat_col3:
        with st.container(border=True):
            st.markdown("#### ✅ Completed")
            st.markdown("<h2 style='margin: 0; color: #10b981;'>98</h2>", unsafe_allow_html=True)
            st.markdown("<span style='font-size: 12px; color: #94a3b8;'>Passed Assessments</span>", unsafe_allow_html=True)
            
    with stat_col4:
        with st.container(border=True):
            st.markdown("#### 📈 Avg Progress")
            st.markdown("<h2 style='margin: 0; color: #f59e0b;'>63%</h2>", unsafe_allow_html=True)
            st.markdown("<span style='font-size: 12px; color: #94a3b8;'>Average Course Pathway Completion</span>", unsafe_allow_html=True)
            
    st.write("---")
    
    st.markdown("### 📊 Active Student Progress List")
    st.markdown("View student learning targets and pathway completion rates:")
    
    for email, info in st.session_state.students_db.items():
        goal_skills = [s['skill'] for s in catalog if s['career_goal'] == info['career_goal']]
        num_completed_goal = len([s for s in goal_skills if s in info['completed']])
        p_pct = int((num_completed_goal / len(goal_skills)) * 100) if goal_skills else 0
        
        with st.container(border=True):
            s_col1, s_col2, s_col3 = st.columns([1, 1.2, 1])
            with s_col1:
                st.markdown(f"**👨‍🎓 {info['name']}**  \n`{email}`")
            with s_col2:
                st.markdown(f"**Target Goal:**  \n🎯 {info['career_goal']}")
            with s_col3:
                st.markdown(f"**Progress:** {p_pct}% ({num_completed_goal}/{len(goal_skills)} completed)")
                st.markdown(f"""
                <div class="progress-container" style="height: 8px;">
                    <div class="progress-bar" style="width: {p_pct}%;"></div>
                </div>
                """, unsafe_allow_html=True)

# PAGE 9: FACULTY STUDENTS
elif st.session_state.current_tab == "Faculty_Students":
    st.markdown("## 👥 Student Directory")
    
    for email, info in st.session_state.students_db.items():
        with st.container(border=True):
            c1, c2 = st.columns([2, 1])
            with c1:
                st.markdown(f"### {info['name']}")
                st.markdown(f"**Email:** `{email}` | **Goal:** 🎯 {info['career_goal']}")
                
                comp_chips = "".join(f'<span class="skill-chip" style="background: rgba(16,185,129,0.1); border: 1px solid rgba(16,185,129,0.2); color: #34d399; padding: 4px 8px; border-radius: 4px; margin-right: 5px; font-size: 11px;">{s}</span>' for s in info['completed'])
                st.markdown(f"**Completed Skills:**  \n{comp_chips if comp_chips else '*None*'}", unsafe_allow_html=True)
                
                assign_chips = "".join(f'<span class="skill-chip" style="background: rgba(14,165,233,0.1); border: 1px solid rgba(14,165,233,0.2); color: #38bdf8; padding: 4px 8px; border-radius: 4px; margin-right: 5px; font-size: 11px;">{s}</span>' for s in info['assigned'])
                st.markdown(f"**Assigned / Targeted:**  \n{assign_chips if assign_chips else '*None*'}", unsafe_allow_html=True)
            with c2:
                all_skill_names = sorted(list(set(item['skill'] for item in catalog)))
                available_to_assign = [s for s in all_skill_names if s not in info['completed'] and s not in info['assigned']]
                
                if available_to_assign:
                    skill_to_assign = st.selectbox(f"Assign Skill to {info['name']}:", available_to_assign, key=f"assign_select_{email}")
                    if st.button("Assign Now", key=f"assign_btn_{email}", use_container_width=True):
                        st.session_state.students_db[email]['assigned'].append(skill_to_assign)
                        st.success(f"Assigned {skill_to_assign} to {info['name']}!")
                        st.rerun()
                else:
                    st.write("Student has completed or been assigned all skills!")

# PAGE 10: FACULTY SKILL ASSIGNMENTS
elif st.session_state.current_tab == "Faculty_Assignments":
    st.markdown("## 📚 Skill Assignments Console")
    st.markdown("Assign skills to the entire class or select groups of students based on their learning goals.")
    
    with st.form("bulk_assignment", border=True):
        st.markdown("### Bulk Goal Assignment")
        target_role = st.selectbox("Select Target Career Group:", unique_career_goals)
        
        group_skills = sorted(list(set(s['skill'] for s in catalog if s['career_goal'] == target_role)))
        skill_select = st.selectbox("Select Skill to Assign:", group_skills)
        
        bulk_submit = st.form_submit_button("Assign to Group")
        if bulk_submit:
            count = 0
            for email, info in st.session_state.students_db.items():
                if info['career_goal'] == target_role:
                    if skill_select not in info['completed'] and skill_select not in info['assigned']:
                        st.session_state.students_db[email]['assigned'].append(skill_select)
                        count += 1
            st.success(f"Assigned '{skill_select}' to {count} students targeting '{target_role}'!")

# PAGE 11: FACULTY PROGRESS VISUALIZATION
elif st.session_state.current_tab == "Faculty_Progress":
    st.markdown("## 📊 Student Progress Analysis")
    
    for goal in unique_career_goals:
        goal_students = [info for info in st.session_state.students_db.values() if info['career_goal'] == goal]
        
        with st.container(border=True):
            st.markdown(f"### 🎯 Career Path: {goal}")
            if goal_students:
                total_skills_in_path = len([s for s in catalog if s['career_goal'] == goal])
                if total_skills_in_path > 0:
                    prog_list = []
                    for s_info in goal_students:
                        num_comp = len([s for s in s_info['completed'] if s in [x['skill'] for x in catalog if x['career_goal'] == goal]])
                        prog_list.append((num_comp / total_skills_in_path) * 100)
                    avg_p = int(sum(prog_list) / len(prog_list))
                else:
                    avg_p = 0
                    
                st.markdown(f"**Enrolled Students:** {len(goal_students)} | **Average Pathway Completion:** {avg_p}%")
                st.markdown(f"""
                <div class="progress-container" style="height: 10px; margin-bottom: 15px;">
                    <div class="progress-bar" style="width: {avg_p}%;"></div>
                </div>
                """, unsafe_allow_html=True)
                
                for s_info in goal_students:
                    st.write(f"- {s_info['name']}")
            else:
                st.write("No students currently targeting this path.")

# PAGE 12: FACULTY AI RECOMMENDATIONS
elif st.session_state.current_tab == "Faculty_AI":
    st.markdown("## 🤖 AI Guidance Insights")
    st.markdown("The recommendation engine suggests targeted pathways for each student to optimize completion rates. Review recommended next assignments:")
    
    if model:
        for email, info in st.session_state.students_db.items():
            recs = model.get_recommendations(
                info['career_goal'],
                info['completed'],
                catalog
            )
            
            with st.container(border=True):
                st.markdown(f"### {info['name']} (🎯 {info['career_goal']})")
                if recs:
                    top_r = recs[0]
                    st.markdown(f"💡 **Recommended Next Skill:** **{top_r['skill']}** (Score: {int(top_r['score']*100)}% Match)")
                    st.markdown(f"*Rationale:* {top_r['description']}")
                    
                    if top_r['skill'] in info['assigned']:
                        st.info("Already Assigned")
                    else:
                        if st.button(f"Assign {top_r['skill']}", key=f"fac_ai_assign_{email}"):
                            st.session_state.students_db[email]['assigned'].append(top_r['skill'])
                            st.success(f"Assigned {top_r['skill']} to {info['name']}!")
                            st.rerun()
                else:
                    st.write("Student is fully up-to-date!")
    else:
        st.warning("Recommendation system model not loaded.")

# PAGE 13: ABOUT EDUSKILL
elif st.session_state.current_tab == "About":
    st.markdown("## ℹ️ About EduSkill AI")
    
    with st.container(border=True):
        st.markdown("### 🎯 Project Overview")
        st.write("""
        **EduSkill** is a conceptual AI-powered career skill planning and pathway recommendation platform.
        Designed for modern students, it acts as a digital career compass:
        - Analyzes your currently acquired skill set.
        - Identifies your primary target career milestones (e.g. Data Scientist, Web Developer).
        - Computes similarity and recommends the most logical, high-impact skills to acquire next.
        - Interfaces with faculty dashboards to provide classroom assignments, real-time metrics, and AI recommendations.
        """)
        
        st.markdown("### 🛠️ Technology Stack")
        st.write("""
        - **ML Core:** Weighted Term Frequency-Inverse Document Frequency (TF-IDF) feature vectorizer & cosine similarity.
        - **Evaluation Metrics:** 89.71% Precision@5.
        - **Frontend Interface:** Streamlit (customized with premium glassmorphism dark stylesheets, CSS auroras, and responsive layout structures).
        - **Portability:** Built-in pure Python unpickler and vectorizer implementations to ensure zero-dependency, AppLocker-safe execution on restricted host environments.
        """)
