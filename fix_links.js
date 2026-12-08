const fs = require('fs');
['about.html', 'menu.html', 'promo.html', 'location.html'].forEach(f => {
    let content = fs.readFileSync(f, 'utf8');
    content = content.replace(/href="#pesan"/g, 'href="location.html"');
    fs.writeFileSync(f, content);
});
console.log('Fixed nav cta links');
