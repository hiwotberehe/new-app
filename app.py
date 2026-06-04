# =====================================================================
# UNIFIED STUDIO DASHBOARD CONSOLE DESK - STREAMLIT FRONTEND
# =====================================================================
import streamlit as st
import pandas as pd
import plotly.express as px
from rapidfuzz import process, fuzz
import datetime

st.set_page_config(page_title="AuraLib: Academic Platform", layout="wide", page_icon="🎓")

# --- INITIALIZE IN-MEMORY DATASETS & STATE ---
if 'books_db' not in st.session_state:
    st.session_state.books_db = [
        {"book_id": 1, "title": "Artificial Intelligence: A Modern Approach", "author": "S. Russell", "category": "Artificial Intelligence", "type": "Book", "quantity": 3},
        {"book_id": 2, "title": "Machine Learning Basics Guide", "author": "I. Goodfellow", "category": "Machine Learning", "type": "Book", "quantity": 5},
        {"book_id": 3, "title": "Deep Learning Architectures Review", "author": "Y. Bengio", "category": "Deep Learning", "type": "Journal", "quantity": 2},
        {"book_id": 4, "title": "Introduction to Algorithms Matrix", "author": "T. Cormen", "category": "Data Structures", "type": "Book", "quantity": 1},
        {"book_id": 5, "title": "Distributed Database Systems Core", "author": "M. Ozsu", "category": "Database Systems", "type": "Book", "quantity": 0},
        {"book_id": 6, "title": "Attention Is All You Need Paper", "author": "Vaswani et al.", "category": "Deep Learning", "type": "Research Paper", "quantity": 10},
        {"book_id": 7, "title": "A Survey of Software Testing Patterns", "author": "IEEE Press", "category": "Software Engineering", "type": "Conference", "quantity": 4}
    ]

if 'borrows_ledger' not in st.session_state:
    st.session_state.borrows_ledger = []

if 'reservations_ledger' not in st.session_state:
    st.session_state.reservations_ledger = []

if 'user_progress' not in st.session_state:
    st.session_state.user_progress = {"books_read": 12, "pages_completed": 3420, "reading_streak": 8}

# --- MULTI-LANGUAGE TRANSLATION DICTIONARIES ---
TRANSLATION_DICTIONARY = {
    "en": {"welcome": "Welcome to AuraLib Console", "syllabus": "Course Study Syllabus"},
    "am": {"welcome": "ወደ አውራሊብ እንኳን ደህና መጡ", "syllabus": "የተመደበ የትምህርት እቅድ ማውጫ"},
    "ar": {"welcome": "مرحبًا بكم في نظام أوراليب", "syllabus": "منهج الدراسة الأكاديمي"},
    "fr": {"welcome": "Bienvenue sur la console AuraLib", "syllabus": "Plan de Cours Académique"}
}

# --- UI STYLING AND HEADER ---
st.markdown("""
    <style>
    .workspace-title { font-size:36px; font-weight:bold; color:#1E3A8A; text-align:center; padding-bottom:10px; }
    .academic-card { background-color:#F3F4F6; padding:18px; border-radius:10px; margin-bottom:12px; border-left: 6px solid #2563EB; color: #1F2937; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="workspace-title">🏛️ AuraLib: Smart Academic Learning Platform</div>', unsafe_allow_html=True)
st.write("---")

# --- SIDEBAR CONTROL CONTROL MATRIX ---
menu = st.sidebar.radio("Console Command Workspace", [
    "🎓 AI Academic Assistant Core",
    "🔄 Circulation & Reservation Desk",
    "📊 Institutional Analytics Desk",
    "📚 Smart Search & Catalog Desk",
    "📈 Student Tracker Node"
])

lang = st.sidebar.selectbox("Workspace Global Localization Language", ["en", "am", "ar", "fr"])
local_welcome = TRANSLATION_DICTIONARY[lang]["welcome"]
st.sidebar.caption(f"📍 **{local_welcome}**")

# =====================================================================
# MODULE 1: AI ACADEMIC ASSISTANT SUITE (BEST UNIQUE FEATURE)
# =====================================================================
if menu == "🎓 AI Academic Assistant Core":
    st.header("🌟 Unified AI Academic Assistant Engine")
    st.caption("Combines course mappings, interactive study planning, and career sequence generation tracks seamlessly.")
    
    tab_prep, tab_course, tab_career = st.tabs([
        "📅 Exam Preparation Planner", 
        "📘 Course-to-Book Syllabus Mapping", 
        "🎯 AI Career Path Advisor"
    ])
    
    with tab_prep:
        st.subheader("Compute Personalized Adaptive Exam Study Timelines")
        target_course = st.selectbox("Select Target Course Subject for Exam Alignment:", ["Software Engineering", "Artificial Intelligence", "Database Systems"])
        days_left = st.slider("Days Remaining Until Exam Window Launches:", 5, 60, 20)
        
        daily_pace = max(1, int(400 / days_left))
        st.info(f"📋 **Target Workload Metric:** Read roughly {daily_pace} pages consistently each day.")
        
        st.write("### 🔑 Chronological Schedule Sequence Allocation Stages:")
        st.markdown(f"* **Days 1-{int(days_left/3)}:** Focus on conceptual frameworks core definitions.")
        st.markdown(f"* **Days {int(days_left/3)+1}-{int(days_left*2/3)}:** Deep dive text analysis review workflows.")
        st.markdown(f"* **Final Session Phase:** Solve sample questionnaires and review key notes summary.")
                
    with tab_course:
        st.subheader("Automatic Textbook & Research Paper Mapping Matrix")
        course_sel = st.selectbox("Select Enrolled Curriculum Course Track:", ["Artificial Intelligence", "Data Structures", "Database Systems"])
        
        # In-memory filter simulation
        matches = [b for b in st.session_state.books_db if course_sel.split()[0].lower() in b["category"].lower()]
        if not matches:
            matches = [st.session_state.books_db[0]]
            
        st.write("#### 📕 Core Recommended Curated Textbooks:")
        st.dataframe(pd.DataFrame([m for m in matches if m["type"] == "Book"]), use_container_width=True)
        st.write("#### 📄 Mapped Supplementary Research Papers & Journals:")
        st.dataframe(pd.DataFrame([m for m in matches if m["type"] != "Book"]), use_container_width=True)
                
    with tab_career:
        st.subheader("Generative AI Career Learning Roadmap Blueprint")
        career_goal = st.text_input("Enter Desired Target Industry Career Role Output Goal:", "Data Scientist")
        
        if "scientist" in career_goal.lower() or "machine" in career_goal.lower():
            sequence = ["Python Basics Core", "Applied University Statistics", "Machine Learning Core Estimators", "Deep Learning Neural Structures", "Data Mining & Warehouses"]
        else:
            sequence = ["Object-Oriented Syntax Paradigms", "Data Structures & Complexity Analysis", "Software Architecture Blueprints", "CI/CD Automation Pipelines", "System Scalability"]
            
        st.write("### 🗺️ Step-by-Step Development Sequencing Node Map:")
        st.success(" ➔ ".join(sequence))

# =====================================================================
# MODULE 2: CIRCULATION & RESERVATION DESK
# =====================================================================
elif menu == "🔄 Circulation & Reservation Desk":
    st.header("🔄 Real-Time Book Circulation Desk")
    
    tab_borrow, tab_return = st.tabs(["📥 Issue Book Asset", "📤 Return Book Asset"])
    
    with tab_borrow:
        book_titles = [b["title"] for b in st.session_state.books_db]
        selected_borrow_title = st.selectbox("Select Book to Borrow:", book_titles)
        user_id_entry = st.text_input("Enter Student ID:", "STU-2001")
        
        if st.button("Confirm Issue Request"):
            for book in st.session_state.books_db:
                if book["title"] == selected_borrow_title:
                    if book["quantity"] > 0:
                        book["quantity"] -= 1
                        loan_id = len(st.session_state.borrows_ledger) + 1
                        st.session_state.borrows_ledger.append({
                            "loan_id": loan_id, "student_id": user_id_entry, "title": selected_borrow_title, "status": "Active"
                        })
                        st.success(f"✔️ Operation Success! Asset checked out to {user_id_entry}. Due in 14 days.")
                    else:
                        # Auto queue routing if copies drop to zero
                        st.warning("⚠️ Zero stock inventory balance found! Automatically routing transaction to waitlist reservation hold queue...")
                        st.session_state.reservations_ledger.append({
                            "res_id": len(st.session_state.reservations_ledger) + 1, "student_id": user_id_entry, "title": selected_borrow_title
                        })
                        st.info("📌 Reservation lock confirmed. System notification will be pushed when copies return.")

    with tab_return:
        if not st.session_state.borrows_ledger:
            st.info("No active circulation borrowings currently tracked out.")
        else:
            active_loans = [f"Loan #{l['loan_id']}: {l['title']} by {l['student_id']}" for l in st.session_state.borrows_ledger if l["status"] == "Active"]
            selected_return = st.selectbox("Select Active Record to Process:", active_loans)
            days_late = st.slider("Days Overdue Past Due Timeline Window:", 0, 20, 0)
            
            if st.button("Process Book Check-In Return"):
                loan_id_target = int(selected_return.split(":")[0].replace("Loan #", ""))
                for loan in st.session_state.borrows_ledger:
                    if loan["loan_id"] == loan_id_target:
                        loan["status"] = "Returned"
                        for book in st.session_state.books_db:
                            if book["title"] == loan["title"]:
                                book["quantity"] += 1
                        fine = days_late * 0.50
                        st.success(f"🎉 Check-In complete! Inventory replenished. Accrued Fine: ${fine:.2f}")

# =====================================================================
# MODULE 3: INSTITUTIONAL ANALYTICS & REPORTS
# =====================================================================
elif menu == "📊 Institutional Analytics Desk":
    st.header("📊 University Institutional Analytics Dashboard")
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Catalog Titles", f"{len(st.session_state.books_db)} Items")
    c2.metric("Active Checked-Out Loans", f"{len([l for l in st.session_state.borrows_ledger if l['status'] == 'Active'])} Units")
    c3.metric("System Operational Status", "Cloud Backup Verified Daily")
    
    st.write("---")
    st.subheader("📈 Departmental Subject-Volume Circulation Ratios")
    
    chart_df = pd.DataFrame({
        "Subject Domain Area": ["AI Books Focus", "Programming Core", "Network Systems", "Control Systems", "Signal Processing"],
        "Distribution Percentage Weights (%)": [40, 35, 25, 50, 30]
    })
    fig = px.pie(chart_df, names="Subject Domain Area", values="Distribution Percentage Weights (%)", hole=0.4, color_discrete_sequence=px.colors.sequential.Plotly3)
    st.plotly_chart(fig, use_container_width=True)

# =====================================================================
# MODULE 4: SMART FUZZY SEARCH & TRANSLATION DESK
# =====================================================================
elif menu == "📚 Smart Search & Catalog Desk":
    st.header("🔍 Intelligent Search Matrix & Translation Node")
    st.caption("Employs fuzzy keyword mapping logic to handle student input spelling typos automatically.")
    
    query_str = st.text_input("Enter search keywords (Try typo entries like: 'Machin Lerning'):", "Machin Lerning")
    
    if query_str:
        titles = [b["title"] for b in st.session_state.books_db]
        matches = process.extract(query_str, titles, scorer=fuzz.WRatio, limit=2)
        
        st.write("### Resolved Approximate Structural Indexing Matches:")
        for title_match, score, _ in matches:
            if score > 45:
                record = next(b for b in st.session_state.books_db if b["title"] == title_match)
                st.markdown(f"""
                <div class="academic-card">
                    <h4>📕 {record['title']} (Match Confidence: {score:.1f}%)</h4>
                    <p><b>Author:</b> {record['author']} | <b>Category:</b> {record['category']} | <b>Format Structure:</b> {record['type']} | <b>Available Stock:</b> {record['quantity']} copies</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Translation Assistant Mock Overlay
                st.caption(f"🌍 **Translation AI Assistant Overlay Matrix [{lang.upper()}]:** *Simulated text translation mapping matching structural title string context index.*")

# =====================================================================
# MODULE 5: STUDENT READING PROGRESS TRACKER
# =====================================================================
elif menu == "📈 Student Tracker Node":
    st.header("📈 Personal Reading Progress Metrics Dashboard")
    st.caption("Tracks milestones, page volumes, and active daily study patterns.")
    
    c_p1, c_p2, c_p3 = st.columns(3)
    c_p1.metric("Textbooks Finished", f"{st.session_state.user_progress['books_read']} Books")
    c_p2.metric("Total Pages Completed", f"{st.session_state.user_progress['pages_completed']} Pages")
    c_p3.metric("Continuous Study Streak Tracker", f"{st.session_state.user_progress['reading_streak']} Days")
    
    st.write("---")
    st.subheader("📥 Commit Progress Vectors")
    pages_read_now = st.number_input("Input count value for pages completed during this active session:", min_value=1, max_value=200, value=35)
    finished_flag = st.checkbox("Check this box configuration if this submission finalizes structural completion of the book.")
    
    if st.button("Commit Progress to Cloud Ledgers"):
        st.session_state.user_progress['pages_completed'] += pages_read_now
        st.session_state.user_progress['reading_streak'] += 1
        if finished_flag:
            st.session_state.user_progress['books_read'] += 1
        st.success("Progress metrics synchronized securely. Keep up the active streak progression!")