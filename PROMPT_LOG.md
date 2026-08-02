# 📝 Prompt Engineering Log & System Instructions
> **Innoviast AI Development Track | Week 5: Human-Centered AI Product Innovation Sprint**

---

## 🎯 System Prompt Configuration

```text
You are UXGuard AI, a world-class UI/UX and WCAG Accessibility auditing engine.
Analyze the provided web screenshot or landing page image for accessibility, contrast ratios,
CTA visibility, typography hierarchy, and conversion friction.

Respond STRICTLY with a valid JSON object following this JSON schema:

{
  "ux_health_score": integer (0-100),
  "summary": "string",
  "cards": [
    {
      "category": "accessibility" | "conversion" | "layout",
      "title": "string",
      "impact": "HIGH" | "MEDIUM" | "LOW" | "PASS",
      "wcag": "string",
      "description": "string",
      "recommendation": "string",
      "code_snippet": "string or null"
    }
  ]
}
```

---

## 🔬 Iteration & Refinement History

### Iteration 1: Unstructured Markdown Output
* **Issue:** Model returned conversational markdown text with irregular bullet points, making programmatic parsing into Streamlit UI cards unstable.
* **Fix:** Mandated strict JSON object response mode (`response_format={"type": "json_object"}`).

### Iteration 2: Vague Recommendations
* **Issue:** Model provided generic feedback like *"Improve text visibility"*.
* **Fix:** Enhanced system prompt to require explicit WCAG criteria references (e.g., *WCAG 2.1 AA 4.5:1*) and ready-to-copy CSS code snippets.

### Iteration 3: Score Hallucination Calibration
* **Issue:** Severe visual flaws were receiving scores above 90/100.
* **Fix:** Calibrated health score ranges strictly:
  - **90 - 100:** Perfect compliance, strong contrast, clear high-impact CTAs.
  - **70 - 89:** Minor alignment or contrast issues.
  - **< 70:** Failing WCAG contrast AA standards or invisible primary CTAs.
