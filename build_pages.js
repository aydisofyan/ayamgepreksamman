const fs = require('fs');
const content = fs.readFileSync('index.html', 'utf8');

const navRegex = /<nav class="nav-links">([\s\S]*?)<\/nav>/;
const footerNavRegex = /<div class="footer-links">\s*<h4>Navigasi<\/h4>([\s\S]*?)<\/div>/;

const newNav = `<nav class="nav-links">
                <a href="index.html">Beranda</a>
                <a href="about.html">Tentang Kami</a>
                <a href="menu.html">Menu</a>
                <a href="promo.html">Promo</a>
                <a href="location.html">Lokasi</a>
            </nav>`;

const newFooterNav = `<div class="footer-links">
                    <h4>Navigasi</h4>
                    <a href="index.html">Beranda</a>
                    <a href="about.html">Tentang Kami</a>
                    <a href="menu.html">Menu</a>
                    <a href="promo.html">Promo</a>
                    <a href="location.html">Lokasi</a>
                </div>`;

let updatedContent = content.replace(navRegex, newNav);
updatedContent = updatedContent.replace(footerNavRegex, newFooterNav);

// Make the logo point to index.html
updatedContent = updatedContent.replace(/<a href="#" class="logo">/g, '<a href="index.html" class="logo">');

// Define regex to extract sections
const heroRegex = /(<!-- Hero Section -->[\s\S]*?)(?=<!-- Value Proposition -->)/;
const aboutRegex = /(<!-- Value Proposition -->[\s\S]*?)(?=<!-- Menu Section \(Hara Official Style\) -->)/;
const menuRegex = /(<!-- Menu Section \(Hara Official Style\) -->[\s\S]*?)(?=<!-- Promo Banner -->)/;
const promoRegex = /(<!-- Promo Banner -->[\s\S]*?)(?=<!-- Testimonials -->)/;
const testiRegex = /(<!-- Testimonials -->[\s\S]*?)(?=<!-- Location & CTA -->)/;
const locationRegex = /(<!-- Location & CTA -->[\s\S]*?)(?=<!-- Footer -->)/;

const header = updatedContent.substring(0, updatedContent.indexOf('<!-- Hero Section -->'));
const footer = updatedContent.substring(updatedContent.indexOf('<!-- Footer -->'));

const extract = (regex) => {
    const match = updatedContent.match(regex);
    return match ? match[1] : '';
};

const hero = extract(heroRegex);
const about = extract(aboutRegex);
const menu = extract(menuRegex);
const promo = extract(promoRegex);
const testi = extract(testiRegex);
const loc = extract(locationRegex);

const simpleAbout = about.replace('<h2>Mengapa Memilih Kami?</h2>', '<h2 style="margin-bottom:15px;">Tentang Ayam Geprek Samman</h2><p style="text-align:center; max-width:700px; margin: 0 auto 50px; color:#666; font-size:1.1rem; line-height:1.6;">Ayam Geprek Samman adalah pelopor ayam geprek pilihan utama di Madura. Berdiri dengan semangat menyajikan makanan lezat, berkualitas, dan ramah di kantong pelajar maupun pekerja. Kami selalu menggunakan bahan baku segar, tersertifikasi 100% Halal, dan digeprek dengan racikan sambal khas rahasia kami yang pedasnya bikin nagih!</p><h2>Mengapa Memilih Kami?</h2>');

// Generate Pages
fs.writeFileSync('index.html', header + hero + testi + footer);
fs.writeFileSync('about.html', header.replace('<title>Ayam Geprek Samman - Ayam Geprek Nomor 1 di Madura</title>', '<title>Tentang Kami - Ayam Geprek Samman</title>') + simpleAbout + footer);
fs.writeFileSync('menu.html', header.replace('<title>Ayam Geprek Samman - Ayam Geprek Nomor 1 di Madura</title>', '<title>Menu - Ayam Geprek Samman</title>') + menu + footer);
fs.writeFileSync('promo.html', header.replace('<title>Ayam Geprek Samman - Ayam Geprek Nomor 1 di Madura</title>', '<title>Promo - Ayam Geprek Samman</title>') + promo + footer);
fs.writeFileSync('location.html', header.replace('<title>Ayam Geprek Samman - Ayam Geprek Nomor 1 di Madura</title>', '<title>Lokasi - Ayam Geprek Samman</title>') + loc + footer);

console.log('Pages generated successfully!');
