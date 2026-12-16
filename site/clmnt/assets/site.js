'use strict';
fetch('build.json', {cache:'no-store'}).then(r => {if(!r.ok) throw Error();return r.json()}).then(b => {if(b.ok && b.version) document.getElementById('build-version').textContent = 'Web build: '+b.version+' · '+(b.identity||'FM-1');}).catch(()=>{});
