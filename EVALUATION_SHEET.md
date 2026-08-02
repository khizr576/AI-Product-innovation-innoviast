# 🧪 Evaluation Sheet & Test Suite (10+ Cases)
> **Innoviast AI Development Track | Week 5: Human-Centered AI Product Innovation Sprint**

Evaluation testing matrix across 10 diverse UI screenshot layouts, contrast profiles, and resolution conditions.

---

## 📊 Summary Results Table

| ID | Test Case Description | Input Type | Target Criteria | Expected Result | Pass / Fail | Engine Used |
| :---: | :--- | :---: | :--- | :--- | :---: | :---: |
| **TC-01** | Light gray text (`#B4B4B4`) on white background | Image Upload | WCAG AA 4.5:1 | Flag low contrast (< 2.5:1), deduct score, generate dark text CSS fix | **PASS** | Dual / Heuristic |
| **TC-02** | Faint dark grey button (`#1E293B`) on dark navy hero (`#0F172A`) | Image Upload | CTA Visibility | Flag invisible CTA friction, recommend `#2563EB` electric blue | **PASS** | Dual / Heuristic |
| **TC-03** | WCAG compliant dashboard (`#0F172A` text on white, electric blue CTA) | Image Upload | WCAG AA & AAA | High score (85-100), all pass action cards | **PASS** | Dual / Heuristic |
| **TC-04** | Small image thumbnail (350x200px) | Low-Res Image | Resolution Guard | Trigger resolution warning indicator (< 600px width) | **PASS** | Heuristic Guard |
| **TC-05** | Standard 1920x1080 Full HD Landing Page | Image Upload | Full HD Audit | Clean scan with high pixel fidelity | **PASS** | Dual / Vision |
| **TC-06** | Dark mode text (`#94A3B8`) on black background | Image Upload | Contrast Ratio | Measure contrast ~6.2:1 (PASS WCAG AA) | **PASS** | Heuristic |
| **TC-07** | Yellow text (`#FFFF00`) on white background | Image Upload | Extreme Low Contrast | Flag severe failure (1.07:1 ratio), urgent alert card | **PASS** | Heuristic |
| **TC-08** | Offline execution (No API key present) | App Launch | Fallback Mechanics | Seamless fallback to local Python WCAG relative luminance math | **PASS** | Offline Engine |
| **TC-09** | Live API Key provided (`OPENAI_API_KEY`) | Vision API | LLM Schema Parsing | Return strict JSON schema response via GPT-4o Vision | **PASS** | Vision Engine |
| **TC-10** | Copy-to-clipboard code snippet request | UI Click | Code Snippet Gen | Provide formatted CSS fix inside code block | **PASS** | UI Component |

---

## 🔍 Detailed Failure Pattern & Improvement Case Study

* **Failure Pattern Identified:** When analyzing low-contrast text on white backgrounds, low-resolution uploads (< 600px) caused edge blurring that produced false border contrast calculations.
* **Systemic Improvement Made:** Added the `validate_image_resolution()` pre-check module which flags low-resolution images with a clear warning banner (`⚠️ Image resolution below recommended threshold`), preserving transparency and preventing false visual conclusions.
