import streamlit as st
import os

# Page Config
st.set_page_config(
    page_title="Asisten Skripsi UIN Alauddin",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/a/a2/Logo_UIN_Alauddin_Makassar.jpg/1200px-Logo_UIN_Alauddin_Makassar.jpg", width=100)
    st.title("Asisten Skripsi")
    st.markdown("---")
    st.markdown("**Fitur Utama:**")
    st.markdown("- 📝 **The Auditor** (Cek Format)")
    st.markdown("- 🧠 **The Mentor** (Analisis Isi)")
    st.markdown("- 🤖 **The Co-Pilot** (Tanya Jawab)")
    st.markdown("---")
    
    api_key = st.text_input("Masukkan Gemini API Key", type="password")
    if api_key:
        os.environ["GEMINI_API_KEY"] = api_key
        st.success("API Key tersimpan!")

from modules import parser, auditor, mentor, copilot

# Main Content
st.title("🎓 Asisten Bimbingan Skripsi Mandiri")
st.markdown("### UIN Alauddin Makassar - Hybrid AI System")

# File Uploader (Global)
st.sidebar.markdown("---")
uploaded_file = st.sidebar.file_uploader("Upload File Skripsi (.docx)", type=["docx"])

# Tabs for Modules
tab1, tab2, tab3 = st.tabs(["📝 The Auditor", "🧠 The Mentor", "🤖 The Co-Pilot"])

with tab1:
    st.header("The Auditor: Pengecekan Format Teknis")
    st.info("Modul ini akan memeriksa margin, font, spasi, dan sitasi sesuai pedoman UIN.")
    
    if uploaded_file:
        st.write("File uploaded:", uploaded_file.name)
        if st.button("Jalankan Audit"):
            with st.spinner("Sedang memeriksa dokumen..."):
                try:
                    # Parse Document
                    doc_data = parser.parse_document(uploaded_file)
                    
                    # Run Audit
                    results = auditor.run_audit(doc_data)
                    
                    # Display Results
                    st.subheader("Hasil Audit")
                    
                    # Margins
                    st.markdown("#### 1. Margin")
                    if results["margins"]["status"] == "Pass":
                        st.success(results["margins"]["message"])
                    else:
                        st.error(results["margins"]["message"])
                        
                    # Fonts
                    st.markdown("#### 2. Font")
                    if results["fonts"]["status"] == "Pass":
                        st.success(results["fonts"]["message"])
                    else:
                        st.warning(results["fonts"]["message"])
                        
                    # Citations
                    st.markdown("#### 3. Sitasi (APA 7)")
                    if results["citations"]["status"] == "Pass":
                        st.success(results["citations"]["message"])
                    else:
                        st.warning(results["citations"]["message"])
                        
                except Exception as e:
                    st.error(f"Terjadi kesalahan saat memproses file: {str(e)}")
    else:
        st.warning("Silakan upload file di sidebar terlebih dahulu.")

with tab2:
    st.header("The Mentor: Analisis Substansi")
    st.info("Modul ini memberikan masukan tentang alur, kejelasan, dan kualitas akademik.")
    
    if uploaded_file:
        section_type = st.selectbox("Pilih Bagian untuk Dianalisis", 
                                    ["Latar Belakang", "Rumusan Masalah", "Tinjauan Pustaka", "Metode Penelitian"])
        
        if st.button("Mulai Analisis Mentor"):
            doc_data = parser.parse_document(uploaded_file)
            text = doc_data["full_text"]
            
            # Simple heuristic to find section (in real app, we'd use smarter parsing)
            # For now, we send the whole text but ask AI to focus on the section
            response = mentor.analyze_content(text, section_type)
            st.markdown(response)
    else:
        st.warning("Silakan upload file di sidebar terlebih dahulu.")

with tab3:
    st.header("The Co-Pilot: Diskusi Interaktif")
    st.info("Tanyakan apa saja terkait skripsi Anda atau pedoman penulisan.")
    
    # Chat Interface
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Tanya Co-Pilot..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get Context
        doc_context = ""
        if uploaded_file:
            doc_data = parser.parse_document(uploaded_file)
            doc_context = doc_data["full_text"]
        
        with st.chat_message("assistant"):
            with st.spinner("Sedang berpikir..."):
                response = copilot.get_chat_response(prompt, doc_context)
                st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
