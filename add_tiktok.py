import glob

files = glob.glob("*.html")

target = """                <div class="footer-contact">
                    <h4>Kontak</h4>
                    <p>Instagram: @ayamgepreksamman_</p>"""

replacement = """                <div class="footer-contact">
                    <h4>Kontak</h4>
                    <p>Instagram: @ayamgepreksamman_</p>
                    <p>TikTok: @ayamgepreksamman</p>"""

for file in files:
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if target in content:
        new_content = content.replace(target, replacement)
        with open(file, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated {file}")
    else:
        print(f"Target not found in {file} (might have different formatting)")
