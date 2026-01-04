import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

# ==========================================
# 1. ADVANCED UI SETTINGS & GLASSMORPHISM
# ==========================================
st.set_page_config(
    page_title="WorkForce Pro | Enterprise EMS",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom High-End Professional CSS
st.markdown("""
    <style>
    /* Global Background */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Metric Card Styling */
    div[data-testid="stMetricValue"] {
        font-size: 32px;
        font-weight: 800;
        color: #1E3A8A;
    }
    div[data-testid="stMetric"] {
        background-color: rgba(255, 255, 255, 0.8);
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        border: 1px solid rgba(255,255,255,0.3);
    }
    
    /* Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: white;
        border-radius: 10px 10px 0 0;
        padding: 10px 20px;
        font-weight: 600;
        border: none;
    }
    .stTabs [aria-selected="true"] {
        background-color: #1E3A8A !important;
        color: white !important;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #0F172A !important;
    }
    section[data-testid="stSidebar"] .stMarkdown h1, h2, h3, p {
        color: #F8FAFC !important;
    }
    
    /* Button Customization */
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        background: linear-gradient(45deg, #1E3A8A, #3B82F6);
        color: white;
        border: none;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(59, 130, 246, 0.4);
        color: white;
    }
    
    /* Form Styling */
    [data-testid="stForm"] {
        border-radius: 20px;
        background-color: white;
        padding: 30px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)

# ==========================================
# 2. DATA ENGINE (Logic Untouched)
# ==========================================
FILE_NAME = "ems_database.csv"

def init_db():
    if not os.path.exists(FILE_NAME):
        df = pd.DataFrame(columns=["ID", "Name", "Department", "Role", "Salary", "JoinDate", "Status"])
        df.to_csv(FILE_NAME, index=False)

def load_data():
    return pd.read_csv(FILE_NAME)

def save_data(df):
    df.to_csv(FILE_NAME, index=False)

# ==========================================
# 3. CORE BUSINESS LOGIC (Logic Untouched)
# ==========================================
def add_employee(id, name, dept, role, sal, date):
    df = load_data()
    if id in df["ID"].values:
        return False, f"ID {id} already exists!"
    new_entry = pd.DataFrame([[id, name, dept, role, sal, date, "Active"]], 
                             columns=df.columns)
    df = pd.concat([df, new_entry], ignore_index=True)
    save_data(df)
    return True, "Employee added successfully!"

def delete_employee(id):
    df = load_data()
    if id in df["ID"].values:
        df = df[df["ID"] != id]
        save_data(df)
        return True, "Record deleted."
    return False, "ID not found."

# ==========================================
# 4. UI COMPONENTS (Enhanced Interface)
# ==========================================
init_db()
df = load_data()

# SIDEBAR NAVIGATION (Modern Look)
with st.sidebar:
    st.markdown("<h1 style='text-align: center; color: white;'>🏢 WORKFORCE</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; opacity: 0.7;'>Enterprise Management v3.0</p>", unsafe_allow_html=True)
    st.markdown("---")
    menu = st.radio("MAIN MENU", ["📊 Dashboard", "👥 Employee Directory", "⚙️ Operations"], label_visibility="collapsed")
    
    st.markdown("---")
    st.info("**Current Session:** Admin User")
    st.caption("Last Sync: " + datetime.now().strftime("%H:%M:%S"))

# --- PAGE 1: DASHBOARD ---
if menu == "📊 Dashboard":
    st.markdown("<h1 style='color: #1E3A8A;'>Executive Insights</h1>", unsafe_allow_html=True)
    
    if not df.empty:
        # High-End Metric Container
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Total Workforce", f"{len(df)} Staff")
        m2.metric("Monthly Payroll", f"₹{df['Salary'].sum():,.0f}")
        m3.metric("Avg Compensation", f"₹{df['Salary'].mean():,.0f}")
        m4.metric("Active Depts", df['Department'].nunique())

        st.markdown("<br>", unsafe_allow_html=True)
        
        # Grid for Charts
        c1, c2 = st.columns([6, 4])
        with c1:
            st.markdown("<div style='background-color: white; padding: 20px; border-radius: 15px;'>", unsafe_allow_html=True)
            fig2 = px.bar(df, x='Department', y='Salary', title="Salary Expenditure by Dept", 
                          labels={'Salary':'Total Salary'}, color='Department', template="plotly_white")
            st.plotly_chart(fig2, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
            
        with c2:
            st.markdown("<div style='background-color: white; padding: 20px; border-radius: 15px;'>", unsafe_allow_html=True)
            fig1 = px.pie(df, names='Department', title="Headcount Distribution", hole=0.6, 
                          color_discrete_sequence=px.colors.qualitative.Pastel)
            st.plotly_chart(fig1, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.info("System is ready. Awaiting data entry from the Operations Portal.")

# --- PAGE 2: DIRECTORY ---
elif menu == "👥 Employee Directory":
    st.markdown("<h1 style='color: #1E3A8A;'>Master Directory</h1>", unsafe_allow_html=True)
    
    # Modern Filter Panel
    with st.container():
        f1, f2 = st.columns([2, 1])
        search_query = f1.text_input("🔍 Quick Search", placeholder="Search by name or ID...")
        dept_filter = f2.multiselect("Department", df['Department'].unique())
    
    filtered_df = df.copy()
    if search_query:
        filtered_df = filtered_df[filtered_df['Name'].str.contains(search_query, case=False) | 
                                 (filtered_df['ID'].astype(str) == search_query)]
    if dept_filter:
        filtered_df = filtered_df[filtered_df['Department'].isin(dept_filter)]

    # Clean Styled Table
    st.markdown("### Staff Records")
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    col_dl, _ = st.columns([1, 4])
    csv_data = filtered_df.to_csv(index=False).encode('utf-8')
    col_dl.download_button("📥 Download Records", data=csv_data, file_name="staff_report.csv", mime='text/csv')

# --- PAGE 3: OPERATIONS ---
elif menu == "⚙️ Operations":
    st.markdown("<h1 style='color: #1E3A8A;'>Control Center</h1>", unsafe_allow_html=True)
    
    action = st.tabs(["✨ Onboard New Personnel", "🚫 Terminate Record"])
    
    with action[0]:
        st.markdown("### New Employee Registration")
        with st.form("add_form", clear_on_submit=True):
            r1, r2 = st.columns(2)
            new_id = r1.number_input("Assign ID*", min_value=1, step=1)
            new_name = r2.text_input("Full Legal Name*")
            new_dept = r1.selectbox("Primary Department", ["Engineering", "HR", "Marketing", "Finance", "Sales"])
            new_role = r2.text_input("Official Designation*")
            new_sal = r1.number_input("Monthly Fixed Salary", min_value=0)
            new_date = r2.date_input("Date of Commencement", datetime.now())
            
            st.markdown("<br>", unsafe_allow_html=True)
            if st.form_submit_button("VALIDATE & COMMIT"):
                if new_name and new_role:
                    success, msg = add_employee(new_id, new_name, new_dept, new_role, new_sal, str(new_date))
                    if success: 
                        st.success(f"**{msg}** - Personnel successfully added to database.")
                        st.balloons()
                    else: 
                        st.error(msg)
                else:
                    st.warning("Validation Error: Please ensure all mandatory fields (*) are populated.")

    with action[1]:
        st.markdown("### Record Termination")
        st.warning("Caution: Deleting a record is permanent and cannot be undone.")
        
        with st.container():
            del_col1, del_col2 = st.columns([2, 1])
            del_id = del_col1.number_input("Enter Target Employee ID", min_value=1)
            if del_col2.button("AUTHORIZE DELETION", type="primary"):
                success, msg = delete_employee(del_id)
                if success: 
                    st.success(msg)
                    st.rerun()
                else: 
                    st.error(msg)