const fs = require('fs');

const files = ['index.html', 'about.html', 'menu.html', 'promo.html', 'location.html'];

files.forEach(f => {
    let content = fs.readFileSync(f, 'utf8');
    
    // 1. Replace preloader logo
    content = content.replace(/<div>\s*<span class="text-primary">SAMMAN<\/span>Geprek\s*<\/div>/g, 
        '<img src="assets/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-loader">');

    // 2. Replace navbar logo
    // Navbar is inside <header> or <div class="nav-container">
    // The exact HTML is <a href="index.html" class="logo"> \n <span class="text-primary">SAMMAN</span>Geprek \n </a>
    content = content.replace(/<a href="index.html" class="logo">\s*<span class="text-primary">SAMMAN<\/span>Geprek\s*<\/a>/g, 
        '<a href="index.html" class="logo">\n                <img src="assets/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-navbar">\n            </a>');

    // Wait, the footer also has <a href="index.html" class="logo">
    // So the above replaced BOTH navbar and footer with logo-img-navbar.
    // Now let's fix the footer one, which is inside <div class="footer-brand">
    content = content.replace(/<div class="footer-brand">\s*<a href="index.html" class="logo">\s*<img src="assets\/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-navbar">\s*<\/a>/g, 
        '<div class="footer-brand">\n                    <a href="index.html" class="logo">\n                        <img src="assets/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-footer">\n                    </a>');

    fs.writeFileSync(f, content);
});
console.log('All logos updated successfully.');
