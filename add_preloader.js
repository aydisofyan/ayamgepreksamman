const fs = require('fs');
const files = ['index.html', 'about.html', 'menu.html', 'promo.html', 'location.html'];

const preloaderHTML = `
    <!-- Preloader -->
    <div class="preloader" id="preloader">
        <div class="loader-brand">
            <div><span class="text-primary">SAMMAN</span>Geprek</div>
            <div class="loader-spinner"></div>
        </div>
    </div>
`;

files.forEach(f => {
    let content = fs.readFileSync(f, 'utf8');
    if (!content.includes('id="preloader"')) {
        content = content.replace('<body>', '<body>\n' + preloaderHTML);
        fs.writeFileSync(f, content);
    }
});
console.log('Preloader added to all pages');
