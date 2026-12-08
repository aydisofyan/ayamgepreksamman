const fs = require('fs');

const files = ['index.html', 'about.html', 'menu.html', 'promo.html', 'location.html'];

files.forEach(f => {
    let content = fs.readFileSync(f, 'utf8');
    
    // Replace navbar logo
    content = content.replace(/<img src="assets\/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-navbar">/g, 
        '<div class="logo-red-wrapper"><img src="assets/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-navbar"></div>');
        
    // Replace loader logo (needs margin-bottom to center above spinner)
    content = content.replace(/<img src="assets\/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-loader">/g, 
        '<div class="logo-red-wrapper" style="margin-bottom: 20px;"><img src="assets/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-loader"></div>');

    fs.writeFileSync(f, content);
});
console.log('Logos wrapped in red wrapper successfully.');
