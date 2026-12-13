"""Streamlit interface for the local-first content repurposing assistant."""
import streamlit as st

from src.assistant import DEMO_ARTICLE, generate_posts


def reset_sample() -> None:
    st.session_state.source_text = DEMO_ARTICLE

st.set_page_config(page_title="Content repurposing assistant", page_icon="✳️", layout="wide")

st.markdown("""<style>
.block-container{max-width:1120px;padding-top:2.4rem}.eyebrow{color:#5472d3;font-weight:700;letter-spacing:.12em;text-transform:uppercase;font-size:.76rem}
h1{letter-spacing:-.04em}.hint{color:#65718a}.stButton>button{border-radius:10px;font-weight:650}
</style>""", unsafe_allow_html=True)
st.markdown('<div class="eyebrow">LOCAL FIRST · CONTENT WORKFLOW</div>', unsafe_allow_html=True)
st.title("One article. Ready-to-share posts.")
st.markdown('<p class="hint">Turn approved source material into concise social copy. Source text is treated as data; unsupported claims stay out.</p>', unsafe_allow_html=True)

with st.sidebar:
    st.header("Generation settings")
    mode = st.radio("Engine", ["Local mock (offline)", "OpenAI-compatible API"], help="The local mock is deterministic and needs no credentials.")
    tone = st.selectbox("Voice", ["Clear and helpful", "Warm and conversational", "Professional", "Energetic"])
    platforms = st.multiselect("Post formats", ["LinkedIn", "X", "Instagram"], default=["LinkedIn", "X", "Instagram"])
    st.caption("No company integration. Review every post before publishing.")

left, right = st.columns([1.05, .95], gap="large")
with left:
    st.subheader("Approved source")
    st.caption("Paste a source you have permission to reuse. The assistant will not add facts.")
    source = st.text_area("Article text", value=DEMO_ARTICLE, key="source_text", height=330, label_visibility="collapsed", placeholder="Paste an approved article here…")
    st.button("Reset to sample article", on_click=reset_sample, use_container_width=False)
with right:
    st.subheader("Output contract")
    st.info("Short platform-ready posts · grounded only in source · JSON-shaped result · uncertainty flagged")
    max_chars = st.slider("Character limit", 100, 500, 280, 10)
    st.caption("X defaults to 280 characters. Limits apply to all selected formats.")
    go = st.button("Generate posts", type="primary", use_container_width=True)
    if go:
        result = generate_posts(source, platforms or ["LinkedIn"], tone=tone, max_chars=max_chars, engine=mode)
        st.session_state["result"] = result

if "result" in st.session_state:
    result = st.session_state["result"]
    st.divider()
    if result["status"] == "error":
        st.error(result["message"])
    else:
        st.subheader("Drafts")
        if result["uncertainty"]:
            st.warning(result["uncertainty"])
        for post in result["posts"]:
            with st.container(border=True):
                st.markdown(f"**{post['platform']}** · {len(post['text'])}/{max_chars} characters")
                st.write(post["text"])
        with st.expander("Structured output"):
            st.json(result)
        st.download_button("Download JSON", result["json"], "content_posts.json", "application/json")
        st.caption(f"Engine: {result['engine']} · No external publishing or company systems are connected.")
