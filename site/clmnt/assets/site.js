'use strict';
fetch('build.json', {cache:'no-store'}).then(r => {if(!r.ok) throw Error();return r.json()}).then(b => {if(b.ok && b.version) document.getElementById('build-version').textContent = 'Web build: '+b.version+' · '+(b.identity||'FM-1');}).catch(()=>{});

// CLMNT MEDIA START
// Only one sound study or trailer should play at a time.
const clmntMedia = Array.from(document.querySelectorAll('#listen audio, #listen video'));
clmntMedia.forEach(player => player.addEventListener('play', () => {
  clmntMedia.forEach(other => { if (other !== player) other.pause(); });
}));
const ytButton = document.querySelector('#listen .youtube-load');
if (ytButton) {
  const video = document.querySelector('#listen video');
  const container = document.querySelector('#listen .trailer-video');
  let frame = null;
  function restoreLocal() {
    if (frame) { frame.remove(); frame = null; }
    video.hidden = false;
    ytButton.textContent = 'Play YouTube version';
  }
  ytButton.addEventListener('click', () => {
    if (frame) { restoreLocal(); return; }
    clmntMedia.forEach(p => p.pause());
    video.hidden = true;
    frame = document.createElement('iframe');
    frame.title = 'CLMNT official trailer on YouTube';
    frame.src = 'https://www.youtube-nocookie.com/embed/' + ytButton.dataset.video;
    frame.allow = 'encrypted-media; picture-in-picture; fullscreen';
    frame.allowFullscreen = true;
    frame.referrerPolicy = 'strict-origin-when-cross-origin';
    container.appendChild(frame);
    ytButton.textContent = 'Return to local video';
  });
  clmntMedia.forEach(p => p.addEventListener('play', () => { if (frame) restoreLocal(); }));
}
// CLMNT MEDIA END
