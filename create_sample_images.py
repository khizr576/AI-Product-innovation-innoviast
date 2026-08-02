import os
from PIL import Image, ImageDraw, ImageFont

def create_samples():
    sample_dir = os.path.join(os.getcwd(), "sample_images")
    os.makedirs(sample_dir, exist_ok=True)
    
    # 1. Low Contrast Landing Page (800x600)
    img1 = Image.new("RGB", (800, 600), color=(255, 255, 255))
    draw1 = ImageDraw.Draw(img1)
    # Header bar
    draw1.rectangle([0, 0, 800, 60], fill=(245, 245, 245))
    draw1.text((30, 20), "SaaS Product Title", fill=(180, 180, 180)) # Poor contrast text #B4B4B4 on white
    # Hero text
    draw1.text((100, 150), "Build Faster with AI Tools", fill=(170, 170, 170)) # Poor contrast
    draw1.text((100, 200), "Subheading with very light gray text (#AAAAAA) on white background", fill=(170, 170, 170))
    # Faint button
    draw1.rectangle([100, 260, 280, 310], fill=(220, 220, 220), outline=(200, 200, 200))
    draw1.text((130, 275), "Get Started", fill=(180, 180, 180))
    img1.save(os.path.join(sample_dir, "low_contrast_landing.png"))

    # 2. Invisible CTA SaaS Landing (800x600)
    img2 = Image.new("RGB", (800, 600), color=(15, 23, 42)) # Dark navy
    draw2 = ImageDraw.Draw(img2)
    draw2.text((50, 40), "Acme Analytics", fill=(255, 255, 255))
    draw2.text((50, 140), "Turn Your Data Into Insights", fill=(240, 240, 240))
    draw2.text((50, 190), "Understand your metrics with simple real-time dashboards.", fill=(140, 150, 170))
    # Invisible gray button on dark background
    draw2.rectangle([50, 250, 220, 300], fill=(30, 40, 55), outline=(50, 60, 80))
    draw2.text((80, 265), "Start Free Trial", fill=(100, 110, 130)) # Very faint grey text inside button
    img2.save(os.path.join(sample_dir, "invisible_cta_saas.png"))

    # 3. WCAG Compliant Dashboard (800x600)
    img3 = Image.new("RGB", (800, 600), color=(248, 250, 252))
    draw3 = ImageDraw.Draw(img3)
    # Header bar
    draw3.rectangle([0, 0, 800, 70], fill=(15, 23, 42))
    draw3.text((40, 25), "⚡ UXGuard Dashboard", fill=(255, 255, 255))
    # Hero Title
    draw3.text((40, 120), "Accessible UI System", fill=(15, 23, 42)) # High contrast black on white (#0F172A)
    draw3.text((40, 160), "All UI components follow WCAG AA guidelines with 4.5:1+ contrast.", fill=(51, 65, 85))
    # Electric Blue CTA Button
    draw3.rectangle([40, 220, 240, 270], fill=(37, 99, 235)) # #2563EB High visibility electric blue
    draw3.text((80, 238), "Audit My UI Now", fill=(255, 255, 255))
    img3.save(os.path.join(sample_dir, "wcag_compliant_dashboard.png"))

    # 4. Low Resolution Sample (350x200) - to test low-res fallback warning
    img4 = Image.new("RGB", (350, 200), color=(240, 240, 240))
    draw4 = ImageDraw.Draw(img4)
    draw4.text((20, 20), "Small Thumbnail Image", fill=(100, 100, 100))
    draw4.text((20, 60), "Width < 600px", fill=(150, 150, 150))
    img4.save(os.path.join(sample_dir, "low_res_sample.png"))

    print("Sample images created successfully in sample_images/")

if __name__ == "__main__":
    create_samples()
