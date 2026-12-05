
import streamlit as st
from resume_service import process_resume

st.set_page_config(
    page_title="SKILLBRIDGE AI",
    page_icon="🌉",
    layout="wide"
)

# Custom colour theme
st.markdown("""
<style>
.stApp {
    background-color: #FAF8FF;
    color: #000000;
}

[data-testid="stSidebar"] {
    background-color: #E9DDFB;
}

h1, h2, h3 {
    color: #59358C !important;
}

p, label, .stMarkdown, .stText,
[data-testid="stWidgetLabel"] {
    color: #000000 !important;
}
/* Make text inside info boxes white */
[data-testid="stAlert"] p {
    color: #FFFFFF !important;
    font-weight: 600;
}

.stButton > button {
    background-color: #7046A5;
    color: white;
    border-radius: 8px;
    border: none;
}

.stButton > button:hover {
    background-color: #59358C;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# Navigation
if "page" not in st.session_state:
    st.session_state.page = "Home"

def navigate_to(page_name):
    st.session_state.page = page_name

page = st.session_state.page

# Home Page
if page == "Home":

    st.title("Welcome to SKILLBRIDGE AI 👋")
    st.subheader("Your skills. Your opportunities. Your future.")

    st.write(
        "Discover opportunities that match your skills "
        "and build your career with confidence."
    )

    st.divider()
    st.header("Your Career Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        st.info("👤 My Profile")
        st.write("Upload your resume and explore your skills.")

        if st.button("Open My Profile"):
            navigate_to("My Profile")
            st.rerun()

        st.info("💼 Opportunities")
        st.write("Discover internships, scholarships and events.")

        if st.button("Explore Opportunities"):
            navigate_to("Opportunities")
            st.rerun()

    with col2:
        st.info("📊 Match Analysis")
        st.write("Understand how well opportunities match your skills.")

        if st.button("View Match Analysis"):
            navigate_to("Match Analysis")
            st.rerun()

        st.info("🎯 My Growth")
        st.write("Identify missing skills and explore learning paths.")

        if st.button("Explore My Growth"):
            navigate_to("My Growth")
            st.rerun()




# My Profile
elif page == "My Profile":

    if st.button("← Back to Home"):
        navigate_to("Home")
        st.rerun()

    st.title("👤 My Profile")
    st.write("Create your student profile to discover suitable opportunities.")

    st.divider()

    st.subheader("Personal Details")

    name = st.text_input("Full Name")
    college = st.text_input("College Name")
    branch = st.text_input("Branch / Department")

    year = st.selectbox(
        "Year of Study",
        ["1st Year", "2nd Year", "3rd Year", "4th Year"]
    )

    st.divider()

    st.subheader("Upload Resume")

    resume = st.file_uploader(
        "Upload your resume",
        type=["pdf"]
    )

    if st.button("Save Profile"):
        if name and college and branch and resume:
            try:
                result = process_resume(resume)

                st.session_state["candidate_result"] = result
                st.session_state["student_profile"] = {
                    "name": name,
                    "college": college,
                    "branch": branch,
                    "year": year
                }

                st.success("Profile and resume processed successfully!")

                st.subheader("Extracted Candidate Details")

                candidate = result["candidate"]

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.write("**Name**")
                    st.write(candidate["name"])

                with col2:
                    st.write("**Email**")
                    st.write(candidate["email"])

                with col3:
                    st.write("**Phone**")
                    st.write(candidate["phone"])

                st.subheader("Extracted Skills")

                for category, skills in result["skills"]["by_category"].items():
                    st.write(f"**{category}:** {', '.join(skills)}")

            except Exception as e:
                st.error(f"Resume processing failed: {e}")

        else:
            st.warning("Please fill in all details and upload your resume.")


# Opportunities Page
elif page == "Opportunities":

    if st.button("← Back to Home"):
        navigate_to("Home")
        st.rerun()

    st.title("💼 Opportunities")

    st.write("Explore opportunities suited to your interests.")

    st.info("Recommended internships will appear here.")

    st.info("Scholarships and events will appear here.")


# Match Analysis Page
elif page == "Match Analysis":

    if st.button("← Back to Home"):
        navigate_to("Home")
        st.rerun()

    st.title("📊 Match Analysis")

    st.write("Understand your compatibility with opportunities.")

    st.info("Your AI-powered match analysis will appear here.")


# My Growth Page
elif page == "My Growth":

    if st.button("← Back to Home"):
        navigate_to("Home")
        st.rerun()

    st.title("🎯 My Growth")

    st.write("Identify skill gaps and plan your learning journey.")

    st.info("Your personalized learning roadmap will appear here.")
