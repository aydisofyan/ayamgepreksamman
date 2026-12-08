import re

def process(match):
    category = match.group(1) # crispy, geprek, dcelup
    text_block = match.group(0)
    
    # Check if this item card contains "(Kecil)" or "(Tanggung)"
    if "(Kecil)" in text_block:
        new_block = text_block.replace(f"combo_{category}.jpg", f"combo_{category}_kecil.jpg")
    elif "(Tanggung)" in text_block:
        new_block = text_block.replace(f"combo_{category}.jpg", f"combo_{category}_tanggung.jpg")
    else:
        new_block = text_block # fallback
        
    return new_block

with open("menu.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace in menu.html
pattern = r'<div class="menu-item-card" data-category="(crispy|geprek|dcelup)">.*?</div>\s*</div>'
new_content = re.sub(pattern, process, content, flags=re.DOTALL)

with open("menu.html", "w", encoding="utf-8") as f:
    f.write(new_content)

print("menu.html updated successfully!")
