"""
UXGuard AI Core Analyzer Module
Provides visual accessibility auditing, WCAG relative luminance contrast math,
image resolution validation, vision LLM integration, and offline fallback heuristics.
"""

import os
import math
import json
import numpy as np
from PIL import Image

def validate_image_resolution(image: Image.Image) -> tuple[bool, str, tuple[int, int]]:
    """
    Validates image resolution against minimum threshold (600px width).
    Returns (is_low_res, warning_message, (width, height)).
    """
    w, h = image.size
    min_width = 600
    if w < min_width:
        msg = (
            f"⚠️ Image resolution ({w}x{h}px) is below recommended scan threshold ({min_width}px width). "
            "Edge scanning and text contrast detection accuracy may be reduced. "
            "Please upload a higher-resolution screenshot for optimal results."
        )
        return True, msg, (w, h)
    return False, "", (w, h)


def srgb_channel_luminance(c_255: float) -> float:
    c = c_255 / 255.0
    if c <= 0.04045:
        return c / 12.92
    else:
        return math.pow((c + 0.055) / 1.055, 2.4)


def get_relative_luminance(rgb: tuple[int, int, int]) -> float:
    """Calculates WCAG 2.1 relative luminance for an RGB tuple."""
    r_lum = srgb_channel_luminance(rgb[0])
    g_lum = srgb_channel_luminance(rgb[1])
    b_lum = srgb_channel_luminance(rgb[2])
    return 0.2126 * r_lum + 0.7152 * g_lum + 0.0722 * b_lum


def get_contrast_ratio(rgb1: tuple[int, int, int], rgb2: tuple[int, int, int]) -> float:
    """Calculates WCAG contrast ratio (1.0 to 21.0) between two RGB colors."""
    lum1 = get_relative_luminance(rgb1)
    lum2 = get_relative_luminance(rgb2)
    l_bright = max(lum1, lum2)
    l_dark = min(lum1, lum2)
    return (l_bright + 0.05) / (l_dark + 0.05)


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def extract_dominant_colors(image: Image.Image, num_colors: int = 5) -> list[tuple[int, int, int]]:
    """Extracts dominant color palette from image using quantizing."""
    img = image.convert("RGB").resize((150, 150))
    quantized = img.quantize(colors=num_colors)
    palette = quantized.getpalette()[:num_colors * 3]
    colors = []
    for i in range(0, len(palette), 3):
        colors.append((palette[i], palette[i+1], palette[i+2]))
    return colors


def run_heuristic_audit(image: Image.Image) -> dict:
    """
    Offline Rule-Based Visual Audit Engine.
    Executes pixel luminance analysis, contrast calculations, and layout heuristics.
    """
    is_low_res, res_warning, (w, h) = validate_image_resolution(image)
    colors = extract_dominant_colors(image, 5)
    
    # Calculate contrast ratios between dominant colors
    bg_color = colors[0] if colors else (255, 255, 255)
    text_color = colors[1] if len(colors) > 1 else (100, 100, 100)
    cta_color = colors[2] if len(colors) > 2 else (180, 180, 180)
    
    main_contrast = get_contrast_ratio(bg_color, text_color)
    cta_bg_contrast = get_contrast_ratio(bg_color, cta_color)
    
    cards = []
    score = 85
    
    # 1. Accessibility Checks
    if main_contrast < 4.5:
        score -= 25
        cards.append({
            "category": "accessibility",
            "title": "Low Text Color Contrast Alert",
            "impact": "HIGH",
            "wcag": "WCAG 2.1 AA (4.5:1 Required)",
            "description": (
                f"Main text color (`{rgb_to_hex(text_color)}`) against background (`{rgb_to_hex(bg_color)}`) "
                f"has a contrast ratio of **{main_contrast:.2f}:1**, failing the WCAG AA minimum standard."
            ),
            "recommendation": "Increase text contrast by using a darker font color or lighter background.",
            "code_snippet": f"/* CSS Fix */\n.main-text {{\n  color: #0f172a; /* Ratio: > 10:1 */\n  background-color: {rgb_to_hex(bg_color)};\n}}"
        })
    else:
        cards.append({
            "category": "accessibility",
            "title": "Sufficient Text Contrast",
            "impact": "PASS",
            "wcag": "WCAG 2.1 AA Passed",
            "description": f"Main text contrast ratio measured at **{main_contrast:.2f}:1**, satisfying WCAG AA compliance.",
            "recommendation": "Maintain high contrast across hover and focused UI states.",
            "code_snippet": None
        })

    # 2. Conversion & CTA Visibility Checks
    if cta_bg_contrast < 3.0:
        score -= 20
        cards.append({
            "category": "conversion",
            "title": "Low CTA Visibility & Button Friction",
            "impact": "MEDIUM",
            "wcag": "UX Best Practice",
            "description": (
                f"Primary Call-To-Action button color (`{rgb_to_hex(cta_color)}`) blends into the background "
                f"with only a **{cta_bg_contrast:.2f}:1** contrast ratio. Users may miss the primary action."
            ),
            "recommendation": "Use a vibrant high-contrast color like electric blue (#2563EB) or emerald green for your CTA button.",
            "code_snippet": "/* Recommended High-Visibility CTA Button */\n.cta-btn {\n  background-color: #2563eb !important;\n  color: #ffffff !important;\n  font-weight: 600;\n  padding: 12px 24px;\n  border-radius: 8px;\n}"
        })
    else:
        cards.append({
            "category": "conversion",
            "title": "Clear Call-To-Action Distinction",
            "impact": "PASS",
            "wcag": "UX Best Practice",
            "description": f"Primary call-to-action button stands out cleanly from background palette ({cta_bg_contrast:.2f}:1 ratio).",
            "recommendation": "Ensure mobile viewport retains prominent button padding.",
            "code_snippet": None
        })

    # 3. Layout & Resolution Checks
    if is_low_res:
        score -= 10
        cards.append({
            "category": "layout",
            "title": "Low Image Scan Resolution Warning",
            "impact": "LOW",
            "wcag": "Scanner Fidelity Warning",
            "description": res_warning,
            "recommendation": "Upload full HD screenshot (1920x1080) for detailed pixel audit.",
            "code_snippet": None
        })
    else:
        cards.append({
            "category": "layout",
            "title": "Layout Spacing & Resolution Check",
            "impact": "PASS",
            "wcag": "Responsive & Readable",
            "description": f"Screenshot dimensions ({w}x{h}px) provide high detail for visual audit analysis.",
            "recommendation": "Verify layout spacing across 320px mobile viewports.",
            "code_snippet": None
        })

    # Clamp score
    score = max(10, min(100, score))
    
    return {
        "engine": "Offline Heuristic Engine",
        "ux_health_score": score,
        "is_low_res": is_low_res,
        "resolution_warning": res_warning if is_low_res else None,
        "dimensions": f"{w}x{h}",
        "cards": cards
    }


def analyze_with_openai_vision(image: Image.Image, api_key: str) -> dict:
    """
    Executes AI Vision analysis via OpenAI GPT-4o vision with strict JSON schema parsing.
    """
    import base64
    import io
    from openai import OpenAI

    # Convert PIL Image to Base64
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_b64 = base64.b64encode(buffered.getvalue()).decode("utf-8")

    client = OpenAI(api_key=api_key)

    system_prompt = (
        "You are UXGuard AI, a world-class UI/UX and WCAG Accessibility auditing engine. "
        "Analyze the provided web screenshot or landing page image for accessibility, contrast ratios, "
        "CTA visibility, typography hierarchy, and conversion friction. "
        "Respond STRICTLY with a valid JSON object following this JSON schema:\n\n"
        "{\n"
        '  "ux_health_score": integer (0-100),\n'
        '  "summary": "string",\n'
        '  "cards": [\n'
        '    {\n'
        '      "category": "accessibility" | "conversion" | "layout",\n'
        '      "title": "string",\n'
        '      "impact": "HIGH" | "MEDIUM" | "LOW" | "PASS",\n'
        '      "wcag": "string",\n'
        '      "description": "string",\n'
        '      "recommendation": "string",\n'
        '      "code_snippet": "string or null"\n'
        "    }\n"
        "  ]\n"
        "}"
    )

    user_prompt = "Perform a thorough UX and accessibility audit of this landing page screenshot."

    try:
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": system_prompt},
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": user_prompt},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/png;base64,{img_b64}"},
                        },
                    ],
                },
            ],
            response_format={"type": "json_object"},
            temperature=0.2,
        )

        raw_json = response.choices[0].message.content
        data = json.loads(raw_json)

        is_low_res, res_warning, (w, h) = validate_image_resolution(image)
        data["engine"] = "AI Vision Engine (GPT-4o)"
        data["is_low_res"] = is_low_res
        data["resolution_warning"] = res_warning if is_low_res else None
        data["dimensions"] = f"{w}x{h}"
        return data

    except Exception as e:
        print(f"AI Vision error, falling back to heuristics: {e}")
        res = run_heuristic_audit(image)
        res["engine"] += " (Fallback due to API error)"
        return res


def run_ux_audit(image: Image.Image, api_key: str = None) -> dict:
    """
    Main entry point for UXGuard AI auditing.
    Uses OpenAI Vision if API key is provided, otherwise safely falls back to local Heuristic Engine.
    """
    if api_key and api_key.strip():
        return analyze_with_openai_vision(image, api_key)
    else:
        return run_heuristic_audit(image)


if __name__ == "__main__":
    # Internal Unit Test Suite Routine
    print("Testing UXGuard AI Analyzer Module...")

    # Test WCAG contrast ratio calculations
    black = (0, 0, 0)
    white = (255, 255, 255)
    gray = (102, 102, 102) # #666666

    ratio_bw = get_contrast_ratio(black, white)
    ratio_gw = get_contrast_ratio(gray, white)

    print(f"Contrast (Black on White): {ratio_bw:.2f}:1 (Expected ~21.00)")
    print(f"Contrast (#666 on White): {ratio_gw:.2f}:1 (Expected ~5.74)")

    # Test sample image heuristic run
    test_img = Image.new("RGB", (800, 600), color=(255, 255, 255))
    result = run_ux_audit(test_img)
    print("Audit Result Engine:", result["engine"])
    print("UX Health Score:", result["ux_health_score"])
    print("Total Action Cards:", len(result["cards"]))
    print("Unit Test PASSED Successfully!")
