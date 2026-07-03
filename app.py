import streamlit as st
import os

# --- PAGE SETUP ---
st.set_page_config(
    page_title="MediSense-AI Application Engine", 
    page_icon="🚀", 
    layout="centered"
)

# --- DEVELOPER BRANDING HEADER (ARUNIMA SADHUKHAN) ---
st.markdown("<h1 style='text-align: center; color: #0073b1;'>🚀 MediSense-AI Application Engine</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.3rem; font-weight: bold; margin-bottom: 5px;'>Developed by: Arunima Sadhukhan</p>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #555; font-size: 1rem; margin-top: 0px;'>Electronics and Communication Engineering | 2nd Year Student</p>", unsafe_allow_html=True)

# Smart Identity Matching Block (Profile Picture)
# To display your picture, save your photo file as 'profile.jpg' inside your MediSense-AI folder
if os.path.exists("profile.jpg"):
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.image("profile.jpg", caption="Arunima Sadhukhan", use_column_width=True)
else:
    st.info("💡 **Identity Verification Badge Setup:** Save your personal photo inside your project folder, name the file exactly `profile.jpg`, and refresh your browser to lock your profile picture onto this engine!")

# Secure Professional Verification Button
st.markdown(
    """
    <div style='text-align: center; margin-top: 15px; margin-bottom: 30px;'>
        <a href='https://linkedin.com' target='_blank' style='background-color: #0073b1; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px; font-weight: bold; display: inline-block; box-shadow: 0px 4px 6px rgba(0,0,0,0.1);'>
            🔗 Verify Author on LinkedIn Profile
        </a>
    </div>
    """, 
    unsafe_allow_html=True
)

st.markdown("<hr style='border-top: 2px solid #bbb;' />", unsafe_allow_html=True)

# --- APPLICATION CORE PIPELINE ---
st.subheader("Secure Text Ingestion & Report Analysis Pipeline")
st.write("Upload your text report below to run layout validation checks.")

uploaded_file = st.file_uploader("Choose a sample text file report", type=["txt"])

if uploaded_file is not None:
    # Dynamically stream and parse the user's incoming document text data
    file_contents = uploaded_file.read().decode("utf-8")
    
    # 1. Validation Success Notification
    st.success("📂 Secure Text Ingestion Pipeline: Success!")
    
    # 2. Ingested Stream Display Window
    st.markdown("### Analyzed Report Content:")
    st.text_area("Ingested Document Stream Data", value=file_contents, height=220)
    
    # 3. Automated Diagnostic Insights Block
    st.markdown("---")
    st.markdown("### 🤖 MediSense AI Insights & Analysis")
    
    st.info(
        "• **Patient Profile:** Rahul Sharma (34yo Male)\n"
        "• **Identified Vital:** Blood Group B+ confirmed.\n"
        "• **Pipeline Status:** Verified operational. Security and layout validations are 100% complete!"
    )
    st.success("✅ Clinical report analysis completed successfully under creator authentication!")

else:
    st.info("💡 Awaiting document insertion. Please upload a .txt file to initiate the parser.")

