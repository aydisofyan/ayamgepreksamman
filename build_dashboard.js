const fs = require('fs');

const f = 'index.html';
let content = fs.readFileSync(f, 'utf8');

const dashboardHTML = `
    <!-- Value Proposition / About Snippet -->
    <section class="values" id="about-snippet" style="background: var(--bg-white); padding: 80px 0;">
        <div class="container">
            <div class="section-title" data-aos="fade-up">
                <h2>Tentang Ayam Geprek Samman</h2>
                <p style="max-width: 700px; margin: 0 auto 30px;">Pelopor ayam geprek pilihan utama di Madura. Berdiri dengan semangat menyajikan makanan lezat, berkualitas, dan ramah di kantong.</p>
                <a href="about.html" class="btn btn-outline">Baca Selengkapnya</a>
            </div>
            <div class="values-grid">
                <div class="value-card" data-aos="fade-up" data-aos-delay="100">
                    <div class="icon-box">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>
                    </div>
                    <h3>100% Halal</h3>
                    <p>Semua bahan baku tersertifikasi halal, terjamin aman dan berkah.</p>
                </div>
                <div class="value-card" data-aos="fade-up" data-aos-delay="200">
                    <div class="icon-box">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"></path></svg>
                    </div>
                    <h3>Harga Merakyat</h3>
                    <p>Porsi melimpah dengan harga pas di kantong pelajar & mahasiswa.</p>
                </div>
                <div class="value-card" data-aos="fade-up" data-aos-delay="300">
                    <div class="icon-box">
                        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><path d="M8 14s1.5 2 4 2 4-2 4-2"></path><line x1="9" y1="9" x2="9.01" y2="9"></line><line x1="15" y1="9" x2="15.01" y2="9"></line></svg>
                    </div>
                    <h3>#BeneranDigeprek</h3>
                    <p>Ayam digeprek sungguhan hingga bumbu meresap sempurna.</p>
                </div>
            </div>
        </div>
    </section>

    <!-- Menu Snippet (Menu-Official styled) -->
    <section class="menu-official" id="menu-snippet" style="background: var(--bg-light); padding: 80px 0;">
        <div class="container">
            <div class="menu-header" data-aos="fade-up" style="margin-bottom: 40px;">
                <div class="menu-title-wrapper">
                    <h2>Menu Terfavorit</h2>
                    <p class="menu-subtitle">Pilihan menu paling best-seller dari pelanggan setia kami</p>
                </div>
            </div>
            <div class="menu-items-grid" data-aos="fade-up">
                <div class="menu-item-card">
                    <div class="card-img"><img src="assets/combo_geprek_tanggung.jpg" alt="Geprek Paha Bawah" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Geprek Paha Bawah</h3>
                        <p>Paket Air Cleo + Es Teh</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 13.000</div>
                    </div>
                </div>
                <div class="menu-item-card">
                    <div class="card-img"><img src="assets/combo_dcelup_kecil.jpg" alt="Dcelup Sayap" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Dcelup Sayap</h3>
                        <p>Paket Air Cleo</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 12.000</div>
                    </div>
                </div>
                <div class="menu-item-card">
                    <div class="card-img"><img src="assets/combo_crispy_tanggung.jpg" alt="Crispy Dada/Paha Atas" loading="lazy"></div>
                    <div class="card-content">
                        <h3>Crispy Dada/Paha Atas</h3>
                        <p>Paket Air Cleo</p>
                        <div class="price-tag"><span class="bullet">■</span> Rp 14.000</div>
                    </div>
                </div>
            </div>
            <div style="text-align: center; margin-top: 40px;" data-aos="fade-up">
                <a href="menu.html" class="btn btn-primary btn-large">Lihat Semua Menu</a>
            </div>
        </div>
    </section>

    <!-- Promo Snippet -->
    <section class="promo" id="promo-snippet" style="padding: 80px 20px;">
        <div class="promo-container" data-aos="fade-up">
            <div class="promo-content">
                <span class="promo-badge">Promo Spesial</span>
                <h2>Jumat Berkah Makan Puas!</h2>
                <p>Dapatkan diskon 20% untuk semua menu paket setiap hari Jumat dengan menunjukkan kartu pelajar/mahasiswa.</p>
                <a href="promo.html" class="btn btn-large" style="background: white; color: var(--primary-dark); border-radius: var(--radius-full); font-weight: 800; box-shadow: var(--shadow-sm);">Klaim Promo Sekarang</a>
            </div>
        </div>
    </section>

    <!-- Location Snippet -->
    <section class="location-page" id="location-snippet" style="background: var(--bg-white); padding: 80px 0;">
        <div class="container">
            <div class="section-title" data-aos="fade-up" style="margin-bottom: 40px;">
                <h2>Kunjungi Cabang Kami</h2>
                <p>Tersebar di beberapa titik strategis di Madura</p>
            </div>
            <div class="location-grid" style="margin-bottom: 40px;">
                <div class="loc-card" data-aos="fade-up">
                    <div class="loc-card-header">
                        <h3>Bangkalan 1 (Pusat)</h3>
                        <span class="loc-badge status-open">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Jl. Halim Perdana Kusuma No. 25</p>
                    </div>
                </div>
                <div class="loc-card" data-aos="fade-up" data-aos-delay="100">
                    <div class="loc-card-header">
                        <h3>Bangkalan 2 (Kamal)</h3>
                        <span class="loc-badge status-open">Buka</span>
                    </div>
                    <div class="loc-card-body">
                        <p class="address">📍 Jl. Raya Telang No. 89, Kamal</p>
                    </div>
                </div>
            </div>
            <div style="text-align: center;" data-aos="fade-up">
                <a href="location.html" class="btn btn-outline btn-large">Lihat Detail Semua Lokasi</a>
            </div>
        </div>
    </section>

    <!-- Testimonials -->`;

// Insert right before <!-- Testimonials -->
content = content.replace('<!-- Testimonials -->', dashboardHTML);
fs.writeFileSync(f, content);
console.log('Dashboard content added to index.html');
