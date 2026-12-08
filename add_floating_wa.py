import glob
import os

# 1. Update style.css
css_code = """
/* =========================================
   FLOATING WHATSAPP
   ========================================= */
.floating-wa {
    position: fixed;
    bottom: 30px;
    right: 30px;
    background-color: #25d366;
    color: white;
    width: 60px;
    height: 60px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 10px 25px rgba(37, 211, 102, 0.4);
    z-index: 999;
    transition: var(--transition);
}

.floating-wa:hover {
    transform: translateY(-5px) scale(1.05);
    box-shadow: 0 15px 35px rgba(37, 211, 102, 0.6);
    background-color: #20bd5a;
    color: white;
}

.floating-wa svg {
    width: 35px;
    height: 35px;
}
"""

with open("style.css", "a", encoding="utf-8") as f:
    f.write(css_code)
print("Updated style.css")

# 2. Update all HTML files
html_code = """
    <!-- Floating WhatsApp -->
    <a href="https://wa.me/6287712083603" target="_blank" class="floating-wa" aria-label="Chat WhatsApp">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path>
        </svg>
    </a>

    <!-- AOS Script -->"""

files = glob.glob("*.html")
for file in files:
    with open(file, "r", encoding="utf-8") as f:
        content = f.read()
    
    if '<!-- AOS Script -->' in content and 'class="floating-wa"' not in content:
        content = content.replace('<!-- AOS Script -->', html_code)
        with open(file, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated {file}")
    else:
        print(f"Skipped {file} (already added or target not found)")
