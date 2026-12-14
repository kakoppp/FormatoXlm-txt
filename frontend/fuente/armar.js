// Arma ../index.html juntando plantilla.html + libs.js (JSZip y unrar) + unrar.wasm en base64.
const fs = require('fs'), path = require('path');
const d = __dirname;
let html = fs.readFileSync(path.join(d, 'plantilla.html'), 'utf8');
const libs = fs.readFileSync(path.join(d, 'libs.js'), 'utf8').replace(/<\/script/gi, '<\\/script');
const wasm = fs.readFileSync(path.join(d, 'unrar.wasm')).toString('base64');
html = html.replace('/*LIBS*/', () => libs).replace('/*WASM*/', () => wasm);
fs.writeFileSync(path.join(d, '..', 'index.html'), html);
console.log('frontend/index.html', (html.length / 1024).toFixed(0) + ' KB');
