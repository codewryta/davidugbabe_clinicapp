// ClinicMaster — shared JS
const $=(s,c=document)=>c.querySelector(s); const $$=(s,c=document)=>[...c.querySelectorAll(s)];
// Mobile menu
document.addEventListener('DOMContentLoaded',()=>{
  const btn=$('#menuBtn'), menu=$('#mobileMenu');
  if(btn&&menu) btn.addEventListener('click',()=>menu.classList.toggle('hidden'));
  // Active nav
  const page=location.pathname.split('/').pop()||'index.html';
  $$('.nav-link').forEach(a=>{ if(a.getAttribute('href')===page) a.classList.add('active'); });
  // Year
  const y=$('#year'); if(y) y.textContent=new Date().getFullYear();
  // Doctors filter
  $$('[data-filter]').forEach(b=>b.addEventListener('click',()=>{
    $$('[data-filter]').forEach(x=>x.classList.remove('bg-cyan-700','text-white'));
    b.classList.add('bg-cyan-700','text-white');
    const f=b.dataset.filter;
    $$('[data-specialty]').forEach(card=>{ card.style.display=(f==='all'||card.dataset.specialty===f)?'':'none'; });
  }));
  // Specialties search
  const q=$('#specialtySearch');
  if(q) q.addEventListener('input',()=>{
    const v=q.value.toLowerCase();
    $$('[data-name]').forEach(c=>{ c.style.display=c.dataset.name.toLowerCase().includes(v)?'':'none'; });
  });
  // Appointment / contact forms — demo only, no backend
  $$('form[data-demo]').forEach(f=>f.addEventListener('submit',e=>{
    e.preventDefault();
    const msg=f.querySelector('[data-form-msg]')||$('#formMsg');
    if(msg){ msg.classList.remove('hidden'); msg.textContent='Thank you! Your request has been received. We will contact you shortly to confirm.'; }
    f.reset();
  }));
});
