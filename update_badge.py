with open("location.html", "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace('<span class="badge">Buka</span>', '<span class="badge status-open">Buka</span>')

with open("location.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Updated location.html")
