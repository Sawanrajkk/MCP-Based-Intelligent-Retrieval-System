import streamlit as st
import os
import sys
from pathlib import Path
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from main import coordinator

st.set_page_config(
    page_title="Agentic RAG Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* ── Main background ── */
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        min-height: 100vh;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
        border-right: 1px solid rgba(99,102,241,0.3);
    }
    [data-testid="stSidebar"] * { color: #e2e8f0 !important; }

    /* ── Hero banner ── */
    .hero-banner {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        border-radius: 20px;
        padding: 2.5rem 2rem;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 0 20px 60px rgba(102,126,234,0.4);
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {
        content: '';
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.08) 0%, transparent 60%);
        animation: shimmer 4s infinite;
    }
    @keyframes shimmer {
        0%   { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    .hero-title {
        font-size: 2.8rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
        text-shadow: 0 2px 20px rgba(0,0,0,0.3);
        letter-spacing: -0.5px;
    }
    .hero-subtitle {
        font-size: 1.1rem;
        color: rgba(255,255,255,0.85);
        margin-top: 0.5rem;
        font-weight: 300;
        letter-spacing: 0.5px;
    }

    /* ── Section headers ── */
    .section-header {
        display: flex;
        align-items: center;
        gap: 0.6rem;
        font-size: 1.15rem;
        font-weight: 600;
        color: #a78bfa;
        margin: 1.5rem 0 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid rgba(167,139,250,0.25);
    }

    /* ── Glass cards ── */
    .glass-card {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
    }

    /* ── Chat bubbles ── */
    .chat-user {
        background: linear-gradient(135deg, #667eea, #764ba2);
        border-radius: 18px 18px 4px 18px;
        padding: 1rem 1.25rem;
        margin: 0.75rem 0 0.25rem auto;
        max-width: 80%;
        color: #ffffff;
        font-size: 0.95rem;
        box-shadow: 0 4px 20px rgba(102,126,234,0.35);
        position: relative;
    }
    .chat-user-label {
        font-size: 0.72rem;
        font-weight: 600;
        color: rgba(255,255,255,0.7);
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.35rem;
    }
    .chat-assistant {
        background: rgba(255,255,255,0.07);
        border: 1px solid rgba(167,139,250,0.25);
        border-radius: 18px 18px 18px 4px;
        padding: 1rem 1.25rem;
        margin: 0.25rem auto 0.75rem 0;
        max-width: 85%;
        color: #e2e8f0;
        font-size: 0.95rem;
        box-shadow: 0 4px 20px rgba(0,0,0,0.2);
        line-height: 1.65;
    }
    .chat-assistant-label {
        font-size: 0.72rem;
        font-weight: 600;
        color: #a78bfa;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.35rem;
    }

    /* ── Source pills ── */
    .source-card {
        background: rgba(99,102,241,0.12);
        border: 1px solid rgba(99,102,241,0.3);
        border-left: 3px solid #6366f1;
        border-radius: 10px;
        padding: 0.75rem 1rem;
        margin: 0.4rem 0;
        font-size: 0.85rem;
        color: #c4b5fd;
    }
    .source-filename {
        font-weight: 600;
        color: #a78bfa;
        font-size: 0.8rem;
        margin-bottom: 0.3rem;
    }
    .source-preview {
        color: #94a3b8;
        font-size: 0.82rem;
        line-height: 1.5;
    }

    /* ── Metric cards ── */
    .metric-row {
        display: flex;
        gap: 0.75rem;
        margin: 0.75rem 0;
    }
    .metric-card {
        flex: 1;
        background: linear-gradient(135deg, rgba(99,102,241,0.2), rgba(167,139,250,0.1));
        border: 1px solid rgba(99,102,241,0.3);
        border-radius: 12px;
        padding: 0.75rem;
        text-align: center;
    }
    .metric-value {
        font-size: 1.6rem;
        font-weight: 700;
        color: #a78bfa;
        line-height: 1;
    }
    .metric-label {
        font-size: 0.7rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 0.25rem;
    }

    /* ── Agent flow card ── */
    .agent-step {
        display: flex;
        align-items: flex-start;
        gap: 0.75rem;
        padding: 0.75rem;
        margin: 0.5rem 0;
        background: rgba(255,255,255,0.04);
        border-radius: 12px;
        border: 1px solid rgba(255,255,255,0.07);
        transition: all 0.2s;
    }
    .agent-step:hover {
        background: rgba(99,102,241,0.12);
        border-color: rgba(99,102,241,0.3);
    }
    .agent-icon {
        font-size: 1.4rem;
        min-width: 2rem;
        text-align: center;
    }
    .agent-name {
        font-weight: 600;
        color: #c4b5fd;
        font-size: 0.88rem;
    }
    .agent-desc {
        color: #94a3b8;
        font-size: 0.78rem;
        margin-top: 0.15rem;
    }

    /* ── Format badges ── */
    .badge-row { display: flex; flex-wrap: wrap; gap: 0.4rem; margin: 0.5rem 0; }
    .badge {
        background: linear-gradient(135deg, rgba(99,102,241,0.3), rgba(167,139,250,0.2));
        border: 1px solid rgba(167,139,250,0.4);
        border-radius: 20px;
        padding: 0.2rem 0.65rem;
        font-size: 0.75rem;
        font-weight: 600;
        color: #c4b5fd;
    }

    /* ── Status badge ── */
    .status-ready {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: rgba(16,185,129,0.15);
        border: 1px solid rgba(16,185,129,0.4);
        border-radius: 20px;
        padding: 0.35rem 0.9rem;
        color: #34d399;
        font-size: 0.82rem;
        font-weight: 600;
    }
    .status-waiting {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: rgba(245,158,11,0.15);
        border: 1px solid rgba(245,158,11,0.4);
        border-radius: 20px;
        padding: 0.35rem 0.9rem;
        color: #fbbf24;
        font-size: 0.82rem;
        font-weight: 600;
    }
    .pulse {
        width: 8px; height: 8px;
        border-radius: 50%;
        background: #34d399;
        animation: pulse 1.5s infinite;
        display: inline-block;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; transform: scale(1); }
        50%       { opacity: 0.5; transform: scale(1.4); }
    }

    /* ── Input & button overrides ── */
    .stTextInput > div > div > input {
        background: rgba(255,255,255,0.07) !important;
        border: 1px solid rgba(167,139,250,0.4) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
        padding: 0.75rem 1rem !important;
        font-size: 0.95rem !important;
    }
    .stTextInput > div > div > input:focus {
        border-color: #a78bfa !important;
        box-shadow: 0 0 0 3px rgba(167,139,250,0.2) !important;
    }
    .stTextInput > div > div > input::placeholder { color: #64748b !important; }

    .stButton > button {
        background: linear-gradient(135deg, #667eea, #764ba2) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        transition: all 0.2s !important;
        box-shadow: 0 4px 15px rgba(102,126,234,0.4) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 25px rgba(102,126,234,0.5) !important;
    }

    /* ── File uploader ── */
    [data-testid="stFileUploader"] {
        background: rgba(255,255,255,0.04) !important;
        border: 2px dashed rgba(167,139,250,0.4) !important;
        border-radius: 14px !important;
        padding: 1rem !important;
    }

    /* ── Divider ── */
    hr { border-color: rgba(255,255,255,0.08) !important; }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: rgba(167,139,250,0.4); border-radius: 3px; }

    /* ── Empty state ── */
    .empty-state {
        text-align: center;
        padding: 3rem 2rem;
        color: #64748b;
    }
    .empty-state-icon { font-size: 3.5rem; margin-bottom: 1rem; }
    .empty-state-text { font-size: 1rem; color: #94a3b8; }

    /* hide default streamlit elements */
    #MainMenu, footer, header { visibility: hidden; }
    .block-container { padding-top: 1.5rem !important; }
</style>
""", unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────────────────────
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'documents_uploaded' not in st.session_state:
    st.session_state.documents_uploaded = False
if 'processing' not in st.session_state:
    st.session_state.processing = False


def save_uploaded_file(uploaded_file):
    upload_dir = Path("uploads")
    upload_dir.mkdir(exist_ok=True)
    file_path = upload_dir / uploaded_file.name
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return str(file_path)


def display_sources(sources):
    if sources:
        st.markdown("<div style='margin-top:0.75rem;'>", unsafe_allow_html=True)
        st.markdown("<div style='font-size:0.78rem;color:#a78bfa;font-weight:600;margin-bottom:0.4rem;'>📎 SOURCES USED</div>", unsafe_allow_html=True)
        for i, source in enumerate(sources):
            st.markdown(f"""
            <div class="source-card">
                <div class="source-filename">📄 {source['filename']}
                    <span style="float:right;background:rgba(99,102,241,0.3);padding:0.1rem 0.5rem;border-radius:10px;font-size:0.7rem;">
                        {source['score']:.2f} relevance
                    </span>
                </div>
                <div class="source-preview">{source['preview']}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)


def main():
    # ── SIDEBAR ───────────────────────────────────────────────────────────────
    with st.sidebar:
        st.markdown("""
        <div style="text-align:center;padding:1.25rem 0 0.5rem;">
            <div style="font-size:2.5rem;">🤖</div>
            <div style="font-size:1.1rem;font-weight:700;color:#c4b5fd;margin-top:0.3rem;">RAG Chatbot</div>
            <div style="font-size:0.75rem;color:#64748b;margin-top:0.2rem;">Powered by Gemini 2.0 Flash</div>
        </div>
        <hr style="margin:1rem 0;">
        """, unsafe_allow_html=True)

        # Status
        status = coordinator.get_system_status()
        if status['documents_processed']:
            st.markdown('<div class="status-ready"><span class="pulse"></span> System Ready</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="status-waiting">⏳ Awaiting Documents</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-header">📁 Upload Documents</div>', unsafe_allow_html=True)

        uploaded_files = st.file_uploader(
            "Drop files here",
            type=['pdf', 'pptx', 'docx', 'csv', 'txt', 'md'],
            accept_multiple_files=True,
            help="Supported: PDF, PPTX, DOCX, CSV, TXT, MD",
            label_visibility="collapsed"
        )

        st.markdown("""
        <div class="badge-row">
            <span class="badge">PDF</span><span class="badge">PPTX</span>
            <span class="badge">DOCX</span><span class="badge">CSV</span>
            <span class="badge">TXT</span><span class="badge">MD</span>
        </div>
        """, unsafe_allow_html=True)

        if uploaded_files and not st.session_state.processing:
            if st.button("🚀 Process Documents", type="primary", use_container_width=True):
                st.session_state.processing = True
                with st.spinner("⚙️ Processing documents..."):
                    file_paths = []
                    for uploaded_file in uploaded_files:
                        file_path = save_uploaded_file(uploaded_file)
                        file_paths.append(file_path)
                        st.success(f"✅ {uploaded_file.name}")

                    success = coordinator.process_documents(file_paths)

                    if success:
                        st.session_state.documents_uploaded = True
                        st.session_state.processing = False
                        st.success("✅ Documents processed successfully!")
                        st.rerun()
                    else:
                        st.session_state.processing = False
                        st.error("❌ Failed to process documents")

        # Stats
        if status['documents_processed']:
            ingestion_stats = status['ingestion_stats']
            vector_stats = status['vector_store_stats']

            st.markdown('<div class="section-header">📊 Statistics</div>', unsafe_allow_html=True)
            st.markdown(f"""
            <div class="metric-row">
                <div class="metric-card">
                    <div class="metric-value">{ingestion_stats['total_documents']}</div>
                    <div class="metric-label">Docs</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">{ingestion_stats['total_chunks']}</div>
                    <div class="metric-label">Chunks</div>
                </div>
                <div class="metric-card">
                    <div class="metric-value">{vector_stats.get('dimension', 'N/A')}</div>
                    <div class="metric-label">Dim</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if ingestion_stats['formats_processed']:
                st.markdown('<div class="section-header">🗂️ Formats</div>', unsafe_allow_html=True)
                badges = "".join([f'<span class="badge">{fmt.upper()} × {count}</span>' for fmt, count in ingestion_stats['formats_processed'].items()])
                st.markdown(f'<div class="badge-row">{badges}</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🗑️ Clear System", use_container_width=True):
            coordinator.clear_system()
            st.session_state.documents_uploaded = False
            st.session_state.chat_history = []
            st.success("System cleared!")
            st.rerun()

    # ── MAIN AREA ─────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-title">🤖 Agentic RAG Chatbot</div>
        <div class="hero-subtitle">Multi-Format Document QA · Model Context Protocol · Gemini 2.0 Flash</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])

    with col1:
        st.markdown('<div class="section-header">💬 Conversation</div>', unsafe_allow_html=True)

        # Chat history
        if st.session_state.chat_history:
            for question, answer, sources in st.session_state.chat_history:
                # User bubble
                st.markdown(f"""
                <div style="display:flex;justify-content:flex-end;">
                    <div class="chat-user">
                        <div class="chat-user-label">👤 You</div>
                        {question}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                # Assistant bubble
                st.markdown(f"""
                <div style="display:flex;justify-content:flex-start;">
                    <div class="chat-assistant">
                        <div class="chat-assistant-label">🤖 Assistant</div>
                        {answer}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                display_sources(sources)
                st.markdown("<hr>", unsafe_allow_html=True)
        else:
            if st.session_state.documents_uploaded:
                st.markdown("""
                <div class="empty-state">
                    <div class="empty-state-icon">💡</div>
                    <div class="empty-state-text">Documents ready! Ask your first question below.</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="empty-state">
                    <div class="empty-state-icon">📂</div>
                    <div class="empty-state-text">Upload documents from the sidebar to get started.</div>
                </div>
                """, unsafe_allow_html=True)

        # Query form
        if st.session_state.documents_uploaded:
            with st.form("query_form", clear_on_submit=True):
                query = st.text_input(
                    "Ask a question",
                    placeholder="💬  What are the key findings in the uploaded documents?",
                    label_visibility="collapsed"
                )
                submit_button = st.form_submit_button("✨ Ask Question", type="primary", use_container_width=True)

                if submit_button and query.strip():
                    with st.spinner("🔍 Searching & generating answer..."):
                        response = coordinator.answer_question(query.strip())
                        st.session_state.chat_history.append((
                            query.strip(),
                            response['answer'],
                            response.get('sources', [])
                        ))
                        st.rerun()

    with col2:
        st.markdown('<div class="section-header">🏗️ Agent Pipeline</div>', unsafe_allow_html=True)

        for icon, name, desc in [
            ("🔄", "IngestionAgent", "Parses docs · Creates chunks"),
            ("🔍", "RetrievalAgent", "Builds FAISS · Semantic search"),
            ("🤖", "LLMResponseAgent", "Gemini 2.0 Flash · Answers"),
            ("🎯", "CoordinatorAgent", "MCP orchestration · Tracing"),
        ]:
            st.markdown(f"""
            <div class="agent-step">
                <div class="agent-icon">{icon}</div>
                <div>
                    <div class="agent-name">{name}</div>
                    <div class="agent-desc">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('<div class="section-header">⚙️ Tech Stack</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="glass-card" style="padding:1rem;">
            <div style="display:flex;flex-direction:column;gap:0.5rem;">
                <div style="display:flex;justify-content:space-between;font-size:0.8rem;">
                    <span style="color:#94a3b8;">LLM</span>
                    <span style="color:#c4b5fd;font-weight:600;">Gemini 2.0 Flash</span>
                </div>
                <div style="display:flex;justify-content:space-between;font-size:0.8rem;">
                    <span style="color:#94a3b8;">Vector DB</span>
                    <span style="color:#c4b5fd;font-weight:600;">FAISS</span>
                </div>
                <div style="display:flex;justify-content:space-between;font-size:0.8rem;">
                    <span style="color:#94a3b8;">Embeddings</span>
                    <span style="color:#c4b5fd;font-weight:600;">SentenceTransformers</span>
                </div>
                <div style="display:flex;justify-content:space-between;font-size:0.8rem;">
                    <span style="color:#94a3b8;">Protocol</span>
                    <span style="color:#c4b5fd;font-weight:600;">MCP</span>
                </div>
                <div style="display:flex;justify-content:space-between;font-size:0.8rem;">
                    <span style="color:#94a3b8;">Frontend</span>
                    <span style="color:#c4b5fd;font-weight:600;">Streamlit</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
