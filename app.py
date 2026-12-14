import os
import streamlit as st
from google import genai
from langchain_core.prompts import PromptTemplate

# Konfigurasi Halaman Streamlit
st.set_page_config(
    page_title="SainsData Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom Styling sederhana dan elegan
st.markdown(
    """
    <style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1E88E5;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1rem;
        color: #6c757d;
        margin-bottom: 1.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar: Pengaturan & Konfigurasi API Key
with st.sidebar:
    st.title("⚙️ Pengaturan")
    
    # Deteksi API Key dari environment variable atau input pengguna
    env_api_key = os.environ.get("GEMINI_API_KEY", "")
    api_key_input = st.text_input(
        "Gemini API Key",
        value=env_api_key,
        type="password",
        help="Masukkan Google Gemini API Key Anda. Jika sudah diset di environment variable GEMINI_API_KEY, akan terisi otomatis.",
    )
    
    model_choice = st.selectbox(
        "Pilih Model",
        options=["gemini-2.5-flash", "gemini-2.5-pro"],
        index=0,
        help="Pilih model Gemini yang ingin digunakan.",
    )
    
    temperature = st.slider(
        "Temperature (Kreativitas)",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.05,
    )
    
    system_instruction = st.text_area(
        "Instruksi Sistem (System Prompt)",
        value="Anda adalah asisten AI ramah dan cerdas yang berspesialisasi dalam Sains Data, Statistik, Machine Learning, dan Pemrograman Python. Jawablah pertanyaan pengguna dengan jelas, terstruktur, dan solutif.",
        height=120,
    )
    
    st.divider()
    if st.button("🗑️ Hapus Riwayat Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Header Utama
st.markdown('<div class="main-title">🤖 SainsData AI Chatbot</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Asisten Cerdas Analisis Data, Machine Learning & Sains Data</div>', unsafe_allow_html=True)

# Inisialisasi Riwayat Pesan di Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Halo! Saya asisten Sains Data Anda. Ada yang bisa saya bantu terkait analisis data, Python, atau machine learning hari ini?"}
    ]

# Tampilkan Riwayat Pesan
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input Pesan Pengguna
user_prompt = st.chat_input("Ketik pertanyaan atau topik sains data di sini...")

if user_prompt:
    # Simpan dan tampilkan pesan pengguna
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Validasi API Key
    active_api_key = api_key_input.strip()
    if not active_api_key:
        with st.chat_message("assistant"):
            warning_msg = (
                "⚠️ **Gemini API Key belum dimasukkan.**\n\n"
                "Silakan masukkan Gemini API Key Anda pada bilah samping (sidebar) "
                "atau atur environment variable `GEMINI_API_KEY` untuk mulai berinteraksi dengan model."
            )
            st.warning(warning_msg)
            st.session_state.messages.append({"role": "assistant", "content": warning_msg})
    else:
        # Panggil Gemini API menggunakan google-genai SDK 3.0.0
        with st.chat_message("assistant"):
            response_container = st.empty()
            full_response = ""
            
            try:
                # Inisialisasi client google-genai
                client = genai.Client(api_key=active_api_key)
                
                # Format prompt dengan LangChain PromptTemplate
                langchain_prompt = PromptTemplate(
                    template="{system_instruction}\n\nPertanyaan: {query}",
                    input_variables=["system_instruction", "query"]
                )
                formatted_input = langchain_prompt.format(
                    system_instruction=system_instruction,
                    query=user_prompt
                )
                
                # Generate response dengan streaming
                response_stream = client.models.generate_content_stream(
                    model=model_choice,
                    contents=formatted_input,
                )
                
                for chunk in response_stream:
                    if chunk.text:
                        full_response += chunk.text
                        response_container.markdown(full_response + "▌")
                        
                response_container.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
                
            except Exception as e:
                err_text = f"❌ Terjadi kesalahan saat memproses permintaan: `{str(e)}`"
                response_container.error(err_text)
                st.session_state.messages.append({"role": "assistant", "content": err_text})

