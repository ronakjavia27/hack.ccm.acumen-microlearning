function toggleAll(open){document.querySelectorAll('details.fc').forEach(d=>d.open=open);}
function shuffleCards(){const g=document.getElementById('fcgrid');const items=[...g.children];for(let i=items.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[items[i],items[j]]=[items[j],items[i]];}items.forEach(el=>{el.open=false;g.appendChild(el);});}
