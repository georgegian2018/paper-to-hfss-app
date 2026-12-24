# Paper to Ansys HFSS Python Script Generator

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://georgegian2018-paper-to-hfss-app-app-5u0068.streamlit.app)

An AI-powered web application that converts research papers, articles, and technical documents (**PDF**, **TXT**, **Markdown**) into complete, parameterized, syntax-checked **PyAEDT (`ansys.aedt.core`)** Python scripts for **Ansys HFSS**.

Built with **Streamlit Community Cloud** and the **Google Gemini API** (free tier)—completely independent of local servers or Ollama.

---

## Features

- **Document Ingestion:** Upload research papers or technical docs (up to 200 MB) in `.pdf`, `.txt`, or `.md` format with live text extraction and preview.
- **Zero Local AI Server Required:** Powered by free-tier Google Gemini models (`gemini-3.5-flash-lite`, `gemini-3.8-flash`, `gemini-helium`) via the `google-genai` SDK.
- **HFSS-Ready Code Generation:** Generates self-contained scripts using `from ansys.aedt.core import Hfss` and `version=None` to bind cleanly to your installed Ansys version.
- **Parameterized Designs:** Extracts substrate, patch, slot, feed, and material properties ($\varepsilon_r$, $\tan\delta$) as HFSS design variables.
- **Optional Frequency Override:** Specify a custom target frequency or sweep range directly from the sidebar.
- **Built-in Syntax Validation:** Automatically checks generated code with Python's `ast.parse()` before download.
- **Flexible Export:** One-click download as either **`.py`** or email-safe **`.txt`**.

---

## How to Use

1. Open the live app on Streamlit Community Cloud.
2. Upload your research paper or document (`.pdf`, `.txt`, or `.md`).
3. *(Optional)* Enter a target frequency or sweep override in the sidebar, or switch the Gemini model.
4. Click **Generate PyAEDT Python Script**.
5. Review the syntax check confirmation (`ast.parse`) and the generated script.
6. Download the `.py` (or `.txt`) file and run it inside your Python/PyAEDT environment connected to Ansys HFSS.

> **Tip:** Always double-check extracted geometric dimensions and units against the original paper's tables before launching a full sweep in HFSS. Change `non_graphical=True` to `non_graphical=False` in the generated script if you want to watch the 3D geometry build interactively.

---

## Repository Structure

```text
paper-to-hfss-app/
├── app.py              # Main Streamlit application & Gemini prompt pipeline
├── requirements.txt    # Python dependencies (streamlit, pypdf, google-genai)
└── README.md           # Project documentation
```

---

## Deployment (Run Your Own Copy)

1. **Fork** this repository on GitHub.
2. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/).
3. Go to [Streamlit Community Cloud](https://share.streamlit.io/), click **Create app**, and select your forked repo (`app.py` on branch `main`).
4. Under **Advanced settings**:
   - Select **Python version** `3.12` (recommended).
   - Add your API key in **Secrets**:
     ```toml
     GEMINI_API_KEY = "your-api-key-here"
     ```
5. Click **Deploy!**.

---

## Troubleshooting

- **Model `404 NOT_FOUND` error:** Older Gemini model names are occasionally retired. Update the model list in `app.py` to current free-tier models (e.g., `gemini-3.5-flash-lite`) and commit the change—Streamlit will redeploy automatically.
- **App sleeping:** Free-tier Streamlit Community Cloud apps sleep after 12 hours of inactivity. Simply open the URL and click to wake it back up.
- **Local testing:** To run the app locally instead of in the cloud:
  ```bash
  pip install -r requirements.txt
  streamlit run app.py
  ```

---

## Tech Stack

- **Frontend / Hosting:** [Streamlit](https://streamlit.io/) & Streamlit Community Cloud
- **PDF Parsing:** [pypdf](https://pypdf.readthedocs.io/)
- **LLM API:** [Google GenAI SDK](https://ai.google.dev/) (`google-genai`)
- **Target Simulation Tool:** Ansys HFSS via [PyAEDT](https://aedt.docs.pyansys.com/) (`ansys.aedt.core`)
