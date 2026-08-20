# 🎓 EduSkill: AI-Powered Career Pathway Platform

🚀 **Live Deployment Link:** [eduskill-xgcmlcmo6myv6936jfo4vr.streamlit.app](https://eduskill-xgcmlcmo6myv6936jfo4vr.streamlit.app/)

EduSkill is an interactive EdTech platform built with Streamlit that helps students discover, track, and complete personalized skill paths to achieve their career goals. Equipped with a custom-engineered, pure-Python recommendation engine, the platform bridges the gap between student aspirations and curriculum planning.

---

## ✨ Key Features

- 🎯 **AI Skill Recommendations:** Recommends next-step skills by mapping student progress against career goals using a Weighted TF-IDF recommendation engine.
- 👥 **Student & Faculty Portals:**
  - **Students:** Track progress percentage milestones, explore active pathways, and add recommended skills to their focused learning path.
  - **Faculty:** Monitor student enrollment analytics, assign targeted skills to specific learning groups, and view class pathway completion metrics.
- 💎 **Premium Glassmorphic UI:** Styled with a clean, light-mode glassmorphic aesthetic focusing on readability, bold typography, and smooth hover scales.
- 🔒 **Tabbed Security Console:** Complete container-based Login and Account Creation (Sign Up) portal with zero intrusive input overlays.
- ⚡ **1-Click Demo Login:** Features dropdown-based instant sign-in profiles for frictionless testing of different student/faculty roles.
- ☁️ **Zero-Dependency Core:** Includes a custom-written pickle unpickler that runs without external heavy binary dependencies, making deployments incredibly fast.

---

## 🧠 How the AI Engine Thinks

The recommendation engine translates career goals and completed course histories into TF-IDF vector representations. Compatibility matching follows a three-stage heuristic:
1. **Direct Alignment:** Prioritizes core competencies belonging to the user's selected career target (e.g., *Data Scientist*, *AI Engineer*).
2. **Prerequisite Analysis:** Resolves sequential learning gaps by checking prerequisite mappings (e.g., suggesting *NumPy* and *Pandas* only after *Python* is completed).
3. **Cross-Domain Trends:** Recommends highly compatible skills trending across similar technological sectors.

---

## 🚀 Local Installation & Run

1. Clone the repository:
   ```bash
   git clone <your-repository-url>
   cd EduSkill
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   streamlit run app.py
   ```
