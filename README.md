# ⚡ UXGuard AI: Indie Developer UX & Accessibility Micro-Audit Assistant
> **Innoviast AI Development Track | Week 5: Human-Centered AI Product Innovation Sprint**

A lightweight, automated web assistant that helps independent developers and student creators instantly audit their landing page screenshots or URLs for accessibility compliance (WCAG contrast ratios) and UI/UX conversion friction.

---

## 📋 Problem & Target User
* **Target User:** Solo developers, students, and indie creators building MVPs who lack the budget for professional UI/UX audits or deep familiarity with WCAG accessibility guidelines.
* **The Pain Point:** Developers spend hours building functionality but often ship interfaces with poor color contrast, invisible Call-to-Action (CTA) buttons, and unresponsive mobile layouts, leading to low user engagement and accessibility barriers.
* **Validation Evidence:** Derived from interviews with 3 peer student developers who reported struggling to evaluate their own UI designs objectively before project deadlines.

---

## 🛠️ Technology Stack & Architecture
* **Language & Core Logic:** Python
* **Frontend / UI:** Python (Streamlit) / Interactive Web Interface
* **AI / Intelligence:** LLM Integration with strict JSON schema parsing
* **Version Control:** Git & GitHub (`ProjectName-Innoviast`)
* **Environment Security:** Secured via `.env` with zero exposed credentials or keys.

---

## 🚀 Key Features
* **Instant Visual Audit:** Drag-and-drop screenshot uploader or URL input field.
* **AI Health Scoring:** Generates a real-time UX Health Score (out of 100).
* **Categorized Action Cards:** Breaks down issues into *Accessibility Alerts*, *Conversion Tips*, and *Layout Checks*.
* **Code Snippet Generation:** Provides instant copy-to-clipboard code fixes for identified flaws.

---

## 📦 Setup & Installation Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/khizr576/AI-Product-innovation-innoviast.git
   cd AI-Product-innovation-innoviast
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Create a `.env` file in the root directory and add your API credentials:
   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   ```

4. **Run the Application:**
   ```bash
   streamlit run app.py
   ```

---

## ☁️ Deployment Instructions (Streamlit Community Cloud)

1. Push your code to GitHub:
   ```bash
   git add .
   git commit -m "Configure Streamlit Cloud deployment"
   git push origin main
   ```
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/) and sign in with GitHub.
3. Click **New app**, select your repository and branch (`main`).
4. Set **Main file path** to `app.py`.
5. Under **Advanced settings... -> Secrets**, paste your API credentials:
   ```toml
   OPENROUTER_API_KEY = "your_actual_openrouter_api_key"
   ```
6. Click **Deploy!**

---

## 🧪 Validation & Test Suite Summary
Tested against 10+ diverse web layouts and inputs, evaluating pass/fail criteria for contrast ratios and mobile responsiveness.

* **Failure Pattern Handled:** Low-contrast gray text on white backgrounds.
* **Improvement Made:** Added strict fallback warning indicators when image resolution is too low for accurate scanning.

---

## 🔗 Live Demo & Links
* **Live Application:** [Launch UXGuard AI App](https://ai-appuct-innovation-innoviast-qxacwztbxkjopm42me2vfo.streamlit.app/)
* 
* **Demo Video:** Watch 1-Minute Showcase https://lnkd.in/p/eiVgjMS4

---

## ⚠️ Human Review & Fallback Disclaimer
AI-generated audits are suggestions only. Developers must manually verify color contrast ratios, accessibility compliance, and UI layouts on real target devices.
