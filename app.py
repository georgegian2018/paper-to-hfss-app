import ast
import io
import streamlit as st
from pypdf import PdfReader
from google import genai

st.set_page_config(page_title="Paper to HFSS Script Generator", layout="wide")

st.title("📄 Paper to Ansys HFSS Python Script")
st.write(
    "Upload a research paper, article, or technical document (PDF/TXT/MD) to "
    "generate a complete, syntax-checked PyAEDT (`ansys.aedt.core`) script."
)

# Sidebar for API key & model settings
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input(
        "Gemini API Key",
        value=st.secrets.get("GEMINI_API_KEY", ""),
        type="password",
        help="Add GEMINI_API_KEY to Streamlit Secrets so you don't have to paste it every time.",
    )
    model_name = st.selectbox(
    "Model (Free Tier)",
    ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-helium"],
    index=0,
)
    freq_override = st.text_input(
        "Target Frequency / Sweep (optional)",
        placeholder="e.g., 26 GHz setup, 15-30 GHz sweep",
    )

uploaded_file = st.file_uploader(
    "Upload document",
    type=["pdf", "txt", "md"],
)

def extract_text(file) -> str:
    if file.name.lower().endswith(".pdf"):
        reader = PdfReader(io.BytesIO(file.read()))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n\n".join(pages)
    return file.read().decode("utf-8", errors="ignore")

if uploaded_file is not None:
    raw_text = extract_text(uploaded_file)
    st.success(f"Loaded `{uploaded_file.name}` ({len(raw_text):,} characters extracted).")

    with st.expander("Preview extracted text"):
        st.text_area("Extracted Content", raw_text[:8000], height=250)

    if st.button("Generate PyAEDT Python Script", type="primary"):
        if not api_key:
            st.error("Please enter your Gemini API Key in the sidebar (or configure it in Streamlit Secrets).")
        else:
            with st.spinner("Analyzing document and generating complete PyAEDT script..."):
                client = genai.Client(api_key=api_key)
                prompt = f"""You are an expert RF/microwave engineer and Python developer specializing in Ansys HFSS and PyAEDT (`ansys.aedt.core`).

Read the following document carefully and write ONE complete, self-contained, executable Python script that replicates the antenna/RF structure described in it.

Strict requirements:
1. Use `from ansys.aedt.core import Hfss`.
2. Initialize HFSS cleanly with `version=None` so it binds to the installed Ansys version without hardcoded version mismatch errors.
3. Parameterize all key dimensions (substrate length/width/height, patch/slot/feed dimensions, relative permittivity, loss tangent) as HFSS design variables.
4. Create the geometry, assign materials, excitations/ports, radiation boundary, and solution setup + frequency sweep.
5. Include far-field / S11 report creation and save the project.
6. Output ONLY valid Python code (no markdown fences, no commentary outside Python comments).

Additional user instructions: {freq_override or "Follow the document specifications."}

Document text:
{raw_text[:60000]}
"""
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                )
                code = response.text.strip()
                # Strip accidental markdown code fences if present
                if code.startswith("```"):
                    lines = code.splitlines()
                    if lines[0].startswith("```"):
                        lines = lines[1:]
                    if lines and lines[-1].strip() == "```":
                        lines = lines[:-1]
                    code = "\n".join(lines).strip()

                # Static syntax validation
                try:
                    ast.parse(code)
                    st.success("Syntax check passed (`ast.parse`).")
                except SyntaxError as e:
                    st.warning(f"Syntax warning: {e}")

                st.code(code, language="python")

                col1, col2 = st.columns(2)
                base_name = uploaded_file.name.rsplit(".", 1)[0]
                with col1:
                    st.download_button(
                        label="Download .py script",
                        data=code,
                        file_name=f"{base_name}_hfss.py",
                        mime="text/x-python",
                    )
                with col2:
                    st.download_button(
                        label="Download as .txt (email-safe)",
                        data=code,
                        file_name=f"{base_name}_hfss.txt",
                        mime="text/plain",
                    )
