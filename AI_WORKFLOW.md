# 🔄 AI Workflow Architecture & Fallback Mechanics
> **Innoviast AI Development Track | Week 5: Human-Centered AI Product Innovation Sprint**

---

## 📐 System Architecture Diagram

```mermaid
flowchart TD
    A[User Screenshot / URL Input] --> B{Resolution Validation Check}
    B -- Width < 600px --> C[Flag Low-Res Warning Indicator]
    B -- Width >= 600px --> D[Proceed to Audit Engine]
    
    C --> D
    
    D --> E{OpenAI API Key Available?}
    
    E -- Yes --> F[AI Vision Engine GPT-4o]
    E -- No / API Error --> G[Rule-Based Heuristic Contrast Engine]
    
    F --> H[Parse Strict JSON Schema]
    G --> H
    
    H --> I[Compute UX Health Score /100]
    I --> J[Render Pinned Action Cards & CSS Fixes]
    J --> K[Human Review & Fallback Disclaimer]
```

---

## ⚙️ Step-by-Step Execution Sequence

1. **User Input Stage:**
   - User uploads a screenshot (PNG/JPG/WEBP) or selects a pre-loaded sample UI.
2. **Resolution & Preprocessing Validation:**
   - `validate_image_resolution()` verifies image dimensions. If image width is below 600px, a prominent warning indicator is injected into the report to inform the user of potential scan fidelity degradation.
3. **Dual Audit Engine Execution:**
   - **Primary (AI Vision Engine):** Sends Base64 image encoding to GPT-4o Vision with strict system instructions and JSON format enforcement.
   - **Fallback (Heuristic Engine):** Runs Pillow image quantizing and WCAG relative luminance math ($L = 0.2126 R' + 0.7152 G' + 0.0722 B'$) to measure pixel-level contrast ratios between text, background, and CTA elements.
4. **JSON Schema Enforcement:**
   - Standardizes findings into structured fields: `ux_health_score`, `category`, `title`, `impact`, `wcag`, `description`, `recommendation`, and `code_snippet`.
5. **UI Rendering:**
   - Dynamically displays the score gauge and pinned sticky notes (*Accessibility Alerts*, *Conversion Tips*, *Layout Checks*) with copyable CSS code blocks.
6. **Human Verification & Disclaimer:**
   - Prominently advises developers to conduct final manual verification on target devices.
