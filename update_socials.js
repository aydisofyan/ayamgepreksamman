const fs = require('fs');

const files = ['index.html', 'about.html', 'menu.html', 'promo.html', 'location.html'];

files.forEach(f => {
    let content = fs.readFileSync(f, 'utf8');
    
    // Replace Instagram Link
    content = content.replace(/<a href="#" aria-label="Instagram">/g, 
        '<a href="https://www.instagram.com/ayamgepreksamman_?stkn=MWdlN2FtMHNxdGxhag==" target="_blank" aria-label="Instagram">');

    // Replace TikTok Link
    content = content.replace(/<a href="#" aria-label="TikTok">/g, 
        '<a href="https://www.tiktok.com/@ayamgepreksamman?_r=1&_t=ZS-9AFeH2Nximg" target="_blank" aria-label="TikTok">');
        
    // Replace WhatsApp Link (using the number from location.html)
    content = content.replace(/<a href="#" aria-label="WhatsApp">/g, 
        '<a href="https://wa.me/6287712083603" target="_blank" aria-label="WhatsApp">');

    fs.writeFileSync(f, content);
});
console.log('Social media links updated successfully.');
