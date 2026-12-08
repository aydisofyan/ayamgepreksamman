const fs = require('fs');

const files = ['index.html', 'about.html', 'menu.html', 'promo.html', 'location.html'];

files.forEach(f => {
    let content = fs.readFileSync(f, 'utf8');
    
    // Remove navbar wrapper
    content = content.replace(/<div class="logo-red-wrapper"><img src="assets\/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-navbar"><\/div>/g, 
        '<img src="assets/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-navbar">');
        
    // Remove loader wrapper
    content = content.replace(/<div class="logo-red-wrapper" style="margin-bottom: 20px;"><img src="assets\/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-loader"><\/div>/g, 
        '<img src="assets/logo.png" alt="SAMMAN Geprek Logo" class="logo-img-loader" style="margin-bottom: 20px;">');

    fs.writeFileSync(f, content);
});
console.log('Removed logo wrappers successfully.');
