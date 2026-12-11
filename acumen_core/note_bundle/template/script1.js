(function(){var d=document.documentElement,b=document.querySelector('.hc-theme-toggle');
function set(t){d.setAttribute('data-theme',t);if(b)b.textContent=t==='dark'?'Light':'Dark'}
try{if(window.parent!==window)d.setAttribute('data-embedded','')}catch(e){d.setAttribute('data-embedded','')}
if(!d.getAttribute('data-theme'))set(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');else if(b)b.textContent=d.getAttribute('data-theme')==='dark'?'Light':'Dark';
if(b)b.addEventListener('click',function(){set(d.getAttribute('data-theme')==='dark'?'light':'dark')});
addEventListener('message',function(e){var t=e.data&&e.data.hcTheme;if(t==='dark'||t==='light')set(t)})})();
