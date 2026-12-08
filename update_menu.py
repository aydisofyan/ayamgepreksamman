import re

with open("menu.html", "r", encoding="utf-8") as f:
    content = f.read()

new_grid_html = """            <div class="menu-items-grid" data-aos="fade-up">
                
                <!-- ================= CRISPY ================= -->
                <div class="menu-section-title" data-category="crispy" style="grid-column: 1 / -1; text-align: left; margin-top: 1rem; border-bottom: 2px solid var(--primary-color); padding-bottom: 10px;">
                    <h2 style="color: var(--primary-color); font-size: 2rem; margin: 0;">SAMMAN CRISPY</h2>
                </div>
                
                <div class="menu-sub-title" data-category="crispy" style="grid-column: 1 / -1; text-align: left; margin-top: 0.5rem;">
                    <h3 style="color: #d32f2f; font-size: 1.5rem; margin: 0;">Paket Air Kecil</h3>
                </div>
                
                <div class="menu-item-card" data-category="crispy">
                    <div class="card-img"><img src="assets/combo_crispy.jpg" alt="Crispy Sayap" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Crispy Sayap</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 10.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="crispy">
                    <div class="card-img"><img src="assets/combo_crispy.jpg" alt="Crispy Paha Bawah" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Crispy Paha Bawah</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 12.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="crispy">
                    <div class="card-img"><img src="assets/combo_crispy.jpg" alt="Crispy Dada/Paha Atas" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Crispy Dada/Paha Atas</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 14.000</div>
                    </div>
                </div>
                
                <div class="menu-sub-title" data-category="crispy" style="grid-column: 1 / -1; text-align: left; margin-top: 1rem;">
                    <h3 style="color: #fbc02d; font-size: 1.5rem; margin: 0;">Paket Air Tanggung</h3>
                </div>
                
                <div class="menu-item-card" data-category="crispy">
                    <div class="card-img"><img src="assets/combo_crispy.jpg" alt="Crispy Sayap" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Crispy Sayap</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 12.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="crispy">
                    <div class="card-img"><img src="assets/combo_crispy.jpg" alt="Crispy Paha Bawah" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Crispy Paha Bawah</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 14.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="crispy">
                    <div class="card-img"><img src="assets/combo_crispy.jpg" alt="Crispy Dada/Paha Atas" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Crispy Dada/Paha Atas</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 16.000</div>
                    </div>
                </div>

                <!-- ================= GEPREK ================= -->
                <div class="menu-section-title" data-category="geprek" style="grid-column: 1 / -1; text-align: left; margin-top: 2rem; border-bottom: 2px solid var(--primary-color); padding-bottom: 10px;">
                    <h2 style="color: var(--primary-color); font-size: 2rem; margin: 0;">SAMMAN GEPREK</h2>
                </div>
                
                <div class="menu-sub-title" data-category="geprek" style="grid-column: 1 / -1; text-align: left; margin-top: 0.5rem;">
                    <h3 style="color: #d32f2f; font-size: 1.5rem; margin: 0;">Paket Air Kecil</h3>
                </div>
                
                <div class="menu-item-card" data-category="geprek">
                    <div class="card-img"><img src="assets/combo_geprek.jpg" alt="Geprek Sayap" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Geprek Sayap</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 11.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="geprek">
                    <div class="card-img"><img src="assets/combo_geprek.jpg" alt="Geprek Paha Bawah" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Geprek Paha Bawah</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 14.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="geprek">
                    <div class="card-img"><img src="assets/combo_geprek.jpg" alt="Geprek Dada/Paha Atas" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Geprek Dada/Paha Atas</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 16.000</div>
                    </div>
                </div>
                
                <div class="menu-sub-title" data-category="geprek" style="grid-column: 1 / -1; text-align: left; margin-top: 1rem;">
                    <h3 style="color: #fbc02d; font-size: 1.5rem; margin: 0;">Paket Air Tanggung</h3>
                </div>
                
                <div class="menu-item-card" data-category="geprek">
                    <div class="card-img"><img src="assets/combo_geprek.jpg" alt="Geprek Sayap" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Geprek Sayap</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 14.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="geprek">
                    <div class="card-img"><img src="assets/combo_geprek.jpg" alt="Geprek Paha Bawah" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Geprek Paha Bawah</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 15.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="geprek">
                    <div class="card-img"><img src="assets/combo_geprek.jpg" alt="Geprek Dada/Paha Atas" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Geprek Dada/Paha Atas</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 18.000</div>
                    </div>
                </div>

                <!-- ================= DCELUP ================= -->
                <div class="menu-section-title" data-category="dcelup" style="grid-column: 1 / -1; text-align: left; margin-top: 2rem; border-bottom: 2px solid var(--primary-color); padding-bottom: 10px;">
                    <h2 style="color: var(--primary-color); font-size: 2rem; margin: 0;">SAMMAN DCELUP</h2>
                </div>
                
                <div class="menu-sub-title" data-category="dcelup" style="grid-column: 1 / -1; text-align: left; margin-top: 0.5rem;">
                    <h3 style="color: #d32f2f; font-size: 1.5rem; margin: 0;">Paket Air Kecil</h3>
                </div>
                
                <div class="menu-item-card" data-category="dcelup">
                    <div class="card-img"><img src="assets/combo_dcelup.jpg" alt="Dcelup Sayap" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dcelup Sayap</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 16.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="dcelup">
                    <div class="card-img"><img src="assets/combo_dcelup.jpg" alt="Dcelup Paha Bawah" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dcelup Paha Bawah</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 17.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="dcelup">
                    <div class="card-img"><img src="assets/combo_dcelup.jpg" alt="Dcelup Dada/Paha Atas" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dcelup Dada/Paha Atas</h3>
                        <p>Paket Air Cleo (Kecil)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 19.000</div>
                    </div>
                </div>
                
                <div class="menu-sub-title" data-category="dcelup" style="grid-column: 1 / -1; text-align: left; margin-top: 1rem;">
                    <h3 style="color: #fbc02d; font-size: 1.5rem; margin: 0;">Paket Air Tanggung</h3>
                </div>
                
                <div class="menu-item-card" data-category="dcelup">
                    <div class="card-img"><img src="assets/combo_dcelup.jpg" alt="Dcelup Sayap" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dcelup Sayap</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 20.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="dcelup">
                    <div class="card-img"><img src="assets/combo_dcelup.jpg" alt="Dcelup Paha Bawah" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dcelup Paha Bawah</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 21.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="dcelup">
                    <div class="card-img"><img src="assets/combo_dcelup.jpg" alt="Dcelup Dada/Paha Atas" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dcelup Dada/Paha Atas</h3>
                        <p>Paket Air Cleo (Tanggung)</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 23.000</div>
                    </div>
                </div>

                <!-- ================= SATUAN ================= -->
                <div class="menu-section-title" data-category="satuan" style="grid-column: 1 / -1; text-align: left; margin-top: 2rem; border-bottom: 2px solid var(--primary-color); padding-bottom: 10px;">
                    <h2 style="color: var(--primary-color); font-size: 2rem; margin: 0;">SATUAN</h2>
                </div>
                
                <div class="menu-item-card" data-category="satuan">
                    <div class="card-img"><img src="assets/menu1.png" alt="Sayap + Saos" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Sayap + Saos</h3>
                        <p>Satuan</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 9.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="satuan">
                    <div class="card-img"><img src="assets/menu2.png" alt="Sayap + Sambal" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Sayap + Sambal</h3>
                        <p>Satuan</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 10.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="satuan">
                    <div class="card-img"><img src="assets/menu1.png" alt="Paha Bawah + Saos" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Paha Bawah + Saos</h3>
                        <p>Satuan</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 10.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="satuan">
                    <div class="card-img"><img src="assets/menu2.png" alt="Paha Bawah + Sambal" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Paha Bawah + Sambal</h3>
                        <p>Satuan</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 12.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="satuan">
                    <div class="card-img"><img src="assets/menu1.png" alt="Dada/Paha Atas + Saos" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dada/Paha Atas + Saos</h3>
                        <p>Satuan</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 13.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="satuan">
                    <div class="card-img"><img src="assets/menu2.png" alt="Dada/Paha Atas + Sambal" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dada/Paha Atas + Sambal</h3>
                        <p>Satuan</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 14.000</div>
                    </div>
                </div>

                <!-- ================= ADD-ON ================= -->
                <div class="menu-section-title" data-category="addon" style="grid-column: 1 / -1; text-align: left; margin-top: 2rem; border-bottom: 2px solid var(--primary-color); padding-bottom: 10px;">
                    <h2 style="color: var(--primary-color); font-size: 2rem; margin: 0;">ADD-ON</h2>
                </div>
                
                <div class="menu-item-card" data-category="addon">
                    <div class="card-img"><img src="assets/cleo.jpg" alt="Air Cleo Tanggung" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Air Cleo (Tanggung)</h3>
                        <p>Add-on</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 4.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="addon">
                    <div class="card-img"><img src="assets/sambal.jpg" alt="Tambahan Sambal" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Tambahan Sambal</h3>
                        <p>Add-on</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 4.000</div>
                    </div>
                </div>
                <div class="menu-item-card" data-category="addon">
                    <div class="card-img"><img src="assets/nasi.jpg" alt="Nasi Putih" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Nasi Putih</h3>
                        <p>Add-on</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 4.000</div>
                    </div>
                </div>

            </div>"""

start_str = '<div class="menu-items-grid" data-aos="fade-up">'
end_str = '        </div>\n    </section>'

start_idx = content.find(start_str)
end_idx = content.find(end_str, start_idx)

if start_idx != -1 and end_idx != -1:
    new_content = content[:start_idx] + new_grid_html + "\n" + content[end_idx:]
    with open("menu.html", "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Successfully updated menu.html!")
else:
    print("Could not find the target block to replace.")
