import re

with open("location.html", "r", encoding="utf-8") as f:
    content = f.read()

# Define the HTML for all 7 locations
new_grid = """            <div class="location-grid" data-aos="fade-up" data-aos-delay="100">
                <!-- Pamekasan 1 -->
                <div class="loc-card">
                    <div class="loc-card-header">
                        <h3>Graha Pamekasan</h3>
                        <span class="badge">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Kawasan Graha, Pamekasan, Madura</p>
                        <p class="hours">🕒 09:00 - 21:00 WIB</p>
                    </div>
                    <div class="loc-card-footer" style="display:flex; flex-wrap:wrap; gap:5px;">
                        <a href="https://maps.google.com/?q=Ayam+Geprek+Samman+Kawasan+Graha+Pamekasan" target="_blank" class="btn btn-outline btn-sm">Google Maps</a>
                        <a href="https://linktr.ee/out/v1/71120015-6de9-4bd2-a169-7d8858343940/225380092/371527376/7521798547?utm_medium=social&utm_content=link_in_bio&utm_source=ig&fbclid=PAZXh0bgNhZW0CMTEAcGRvZgJzcnRjBmFwcF9pZA85MzY2MTk3NDMzOTI0NTkAAacdptgHqJkKtuicqv87QjEzdCbgVOyE8CibsUGQio_MbRGAJM1748G5Ka2XZQ_aem_Mv195hWTkcTmo9unCxlgSA" target="_blank" class="btn btn-sm" style="background:#00b14f;color:#fff;border:none;">GrabFood</a>
                        <a href="https://linktr.ee/out/v1/71120015-6de9-4bd2-a169-7d8858343940/225380092/371527376/7521799292?utm_medium=social&utm_content=link_in_bio&utm_source=ig&fbclid=PAZXh0bgNhZW0CMTEAcGRvZgJzcnRjBmFwcF9pZA85MzY2MTk3NDMzOTI0NTkAAacdptgHqJkKtuicqv87QjEzdCbgVOyE8CibsUGQio_MbRGAJM1748G5Ka2XZQ_aem_Mv195hWTkcTmo9unCxlgSA" target="_blank" class="btn btn-sm" style="background:#ee4d2d;color:#fff;border:none;">ShopeeFood</a>
                    </div>
                </div>
                
                <!-- Pamekasan 2 -->
                <div class="loc-card">
                    <div class="loc-card-header">
                        <h3>Jingga Pamekasan</h3>
                        <span class="badge">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Jl. Jingga, Pamekasan, Madura</p>
                        <p class="hours">🕒 09:00 - 21:00 WIB</p>
                    </div>
                    <div class="loc-card-footer" style="display:flex; flex-wrap:wrap; gap:5px;">
                        <a href="https://maps.google.com/?q=Ayam+Geprek+Samman+Jl+Jingga+Pamekasan" target="_blank" class="btn btn-outline btn-sm">Google Maps</a>
                        <a href="https://linktr.ee/out/v1/71120015-6de9-4bd2-a169-7d8858343940/225380092/371527376/7521783515?utm_medium=social&utm_content=link_in_bio&utm_source=ig&fbclid=PAZXh0bgNhZW0CMTEAcGRvZgJzcnRjBmFwcF9pZA85MzY2MTk3NDMzOTI0NTkAAacdptgHqJkKtuicqv87QjEzdCbgVOyE8CibsUGQio_MbRGAJM1748G5Ka2XZQ_aem_Mv195hWTkcTmo9unCxlgSA" target="_blank" class="btn btn-sm" style="background:#00b14f;color:#fff;border:none;">GrabFood</a>
                        <a href="https://linktr.ee/out/v1/71120015-6de9-4bd2-a169-7d8858343940/225380092/371527376/7521783582?utm_medium=social&utm_content=link_in_bio&utm_source=ig&fbclid=PAZXh0bgNhZW0CMTEAcGRvZgJzcnRjBmFwcF9pZA85MzY2MTk3NDMzOTI0NTkAAacdptgHqJkKtuicqv87QjEzdCbgVOyE8CibsUGQio_MbRGAJM1748G5Ka2XZQ_aem_Mv195hWTkcTmo9unCxlgSA" target="_blank" class="btn btn-sm" style="background:#ee4d2d;color:#fff;border:none;">ShopeeFood</a>
                    </div>
                </div>

                <!-- Pamekasan 3 -->
                <div class="loc-card">
                    <div class="loc-card-header">
                        <h3>Kangenan & Murtajih</h3>
                        <span class="badge">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Pamekasan, Madura</p>
                        <p class="hours">🕒 09:00 - 21:00 WIB</p>
                    </div>
                    <div class="loc-card-footer" style="display:flex; flex-wrap:wrap; gap:5px;">
                        <a href="https://maps.google.com/?q=Ayam+Geprek+Samman+Kangenan+Murtajih" target="_blank" class="btn btn-outline btn-sm">Google Maps</a>
                        <a href="#" class="btn btn-sm" style="background:#e81224;color:#fff;border:none;">GoFood</a>
                        <a href="#" class="btn btn-sm" style="background:#ee4d2d;color:#fff;border:none;">ShopeeFood</a>
                    </div>
                </div>

                <!-- Sampang -->
                <div class="loc-card">
                    <div class="loc-card-header">
                        <h3>Cabang Sampang</h3>
                        <span class="badge">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Sampang, Madura</p>
                        <p class="hours">🕒 09:00 - 21:00 WIB</p>
                    </div>
                    <div class="loc-card-footer" style="display:flex; flex-wrap:wrap; gap:5px;">
                        <a href="https://maps.google.com/?q=Ayam+Geprek+Samman+Sampang" target="_blank" class="btn btn-outline btn-sm">Google Maps</a>
                        <a href="#" class="btn btn-sm" style="background:#e81224;color:#fff;border:none;">GoFood</a>
                        <a href="#" class="btn btn-sm" style="background:#ee4d2d;color:#fff;border:none;">ShopeeFood</a>
                    </div>
                </div>

                <!-- Sumenep -->
                <div class="loc-card">
                    <div class="loc-card-header">
                        <h3>Cabang Sumenep</h3>
                        <span class="badge">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Sumenep, Madura</p>
                        <p class="hours">🕒 09:00 - 21:00 WIB</p>
                    </div>
                    <div class="loc-card-footer" style="display:flex; flex-wrap:wrap; gap:5px;">
                        <a href="https://maps.google.com/?q=Ayam+Geprek+Samman+Sumenep" target="_blank" class="btn btn-outline btn-sm">Google Maps</a>
                        <a href="#" class="btn btn-sm" style="background:#e81224;color:#fff;border:none;">GoFood</a>
                        <a href="#" class="btn btn-sm" style="background:#ee4d2d;color:#fff;border:none;">ShopeeFood</a>
                    </div>
                </div>

                <!-- Trunojoyo -->
                <div class="loc-card">
                    <div class="loc-card-header">
                        <h3>Cabang Trunojoyo</h3>
                        <span class="badge">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Bangkalan, Madura</p>
                        <p class="hours">🕒 09:00 - 21:00 WIB</p>
                    </div>
                    <div class="loc-card-footer" style="display:flex; flex-wrap:wrap; gap:5px;">
                        <a href="https://maps.google.com/?q=Ayam+Geprek+Samman+Trunojoyo+Bangkalan" target="_blank" class="btn btn-outline btn-sm">Google Maps</a>
                        <a href="#" class="btn btn-sm" style="background:#e81224;color:#fff;border:none;">GoFood</a>
                        <a href="#" class="btn btn-sm" style="background:#ee4d2d;color:#fff;border:none;">ShopeeFood</a>
                    </div>
                </div>
                
                <!-- Blega -->
                <div class="loc-card">
                    <div class="loc-card-header">
                        <h3>Cabang Blega</h3>
                        <span class="badge">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Blega, Bangkalan, Madura</p>
                        <p class="hours">🕒 09:00 - 21:00 WIB</p>
                    </div>
                    <div class="loc-card-footer" style="display:flex; flex-wrap:wrap; gap:5px;">
                        <a href="https://maps.google.com/?q=Ayam+Geprek+Samman+Blega+Bangkalan" target="_blank" class="btn btn-outline btn-sm">Google Maps</a>
                        <a href="https://linktr.ee/out/v1/71120015-6de9-4bd2-a169-7d8858343940/225380092/371527376/7521800109?utm_medium=social&utm_content=link_in_bio&utm_source=ig&fbclid=PAZXh0bgNhZW0CMTEAcGRvZgJzcnRjBmFwcF9pZA85MzY2MTk3NDMzOTI0NTkAAacdptgHqJkKtuicqv87QjEzdCbgVOyE8CibsUGQio_MbRGAJM1748G5Ka2XZQ_aem_Mv195hWTkcTmo9unCxlgSA" target="_blank" class="btn btn-sm" style="background:#e81224;color:#fff;border:none;">GoFood</a>
                        <a href="#" class="btn btn-sm" style="background:#ee4d2d;color:#fff;border:none;">ShopeeFood</a>
                    </div>
                </div>
            </div>"""

pattern = r'<div class="location-grid" data-aos="fade-up" data-aos-delay="100">.*?</div>\s*<div style="text-align: center; margin-top: 40px;" data-aos="fade-up">'
new_content = re.sub(pattern, new_grid + '\n            <div style="text-align: center; margin-top: 40px;" data-aos="fade-up">', content, flags=re.DOTALL)

with open("location.html", "w", encoding="utf-8") as f:
    f.write(new_content)
    
print("Updated location.html with 7 locations")
