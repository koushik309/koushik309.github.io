(() => {
  const root = document.documentElement;
  document.querySelector("#print-profile")?.addEventListener("click",()=>window.print());
  const theme = document.querySelector('[data-theme-toggle]');
  function apply(value) { root.dataset.theme = value; if(theme){theme.textContent=value==='dark'?'☀':'☾';theme.setAttribute('aria-pressed',String(value==='light'));} }
  let saved; try { saved=localStorage.getItem('portfolio-theme'); } catch(_){}
  apply(saved==='light'||saved==='dark'?saved:'dark');
  theme?.addEventListener('click',()=>{const value=root.dataset.theme==='dark'?'light':'dark';apply(value);try{localStorage.setItem('portfolio-theme',value)}catch(_){}});
  const filters=[...document.querySelectorAll('[data-filter]')], cards=[...document.querySelectorAll('#engineering-projects [data-project]')];
  const count=document.querySelector('[data-count]');
  function filter(value){let n=0;cards.forEach(c=>{const visible=value==='all'||c.dataset.category===value||c.dataset.status===value;c.hidden=!visible;if(visible)n++});filters.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter===value)));if(count)count.textContent=n+' / '+cards.length;}
  filters.forEach(b=>b.addEventListener('click',()=>filter(b.dataset.filter)));if(filters.length)filter('all');
  const skillSearch=document.querySelector('#skill-search'), skillCards=[...document.querySelectorAll('[data-skill-card]')], skillFilters=[...document.querySelectorAll('[data-skill-filter]')], skillCount=document.querySelector('[data-skill-count]');
  let activeSkillFilter='all';
  function updateSkills(){const tokens=(skillSearch?.value||'').toLowerCase().trim().split(/\s+/).filter(Boolean);let visible=0;skillCards.forEach(card=>{const context=card.dataset.skillContext;const match=(activeSkillFilter==='all'||context===activeSkillFilter||context==='mixed')&&tokens.every(token=>card.textContent.toLowerCase().includes(token));card.hidden=!match;if(match)visible++});skillFilters.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.skillFilter===activeSkillFilter)));if(skillCount)skillCount.textContent=visible+' / '+skillCards.length;}
  skillSearch?.addEventListener('input',updateSkills);
  skillFilters.forEach(b=>b.addEventListener('click',()=>{activeSkillFilter=b.dataset.skillFilter;updateSkills()}));
  if(skillCards.length)updateSkills();
})();
