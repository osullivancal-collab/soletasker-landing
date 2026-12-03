/* Shared desktop/mobile header behaviour and homepage fragment navigation. */
(function(){
  'use strict';
  const nav=document.querySelector('nav'), menu=document.getElementById('mobMenu');
  const burger=nav&&nav.querySelector('.burger');
  if(!nav||!menu||!burger)return;
  const groups=Array.from(document.querySelectorAll('nav .nav-trades,#mobMenu .mob-trades'));
  function closeGroups(except){groups.forEach(group=>{if(group!==except)group.open=false;});}
  function setMobile(open){menu.classList.toggle('open',open);burger.setAttribute('aria-expanded',String(open));if(!open)closeGroups();}
  document.addEventListener('click',function(e){
    if(burger.contains(e.target)){setMobile(!menu.classList.contains('open'));return;}
    const summary=e.target.closest('summary');
    const group=summary&&summary.parentElement;
    if(group&&groups.includes(group)){closeGroups(group);return;}
    const link=e.target.closest('a');
    if(link&&(nav.contains(link)||menu.contains(link))){setMobile(false);return;}
    if(!nav.contains(e.target)&&!menu.contains(e.target))setMobile(false);
  });
  document.addEventListener('keydown',function(e){
    if(e.key!=='Escape')return;
    const openGroup=groups.find(group=>group.open);
    const wasMobile=menu.classList.contains('open');
    closeGroups();
    if(wasMobile){setMobile(false);burger.focus();}
    else if(openGroup)openGroup.querySelector('summary').focus();
  },true);
  const desktop=window.matchMedia('(min-width:1051px)');
  desktop.addEventListener('change',()=>setMobile(false));
  window.addEventListener('pageshow',()=>setMobile(false));
  if(!document.getElementById('workflow')||!document.getElementById('faq-page'))return;
  const ids=new Set(['workflow','intake','faq-page','blog-preview']);
  let frame=0;
  function section(hash){const id=hash.slice(1);return ids.has(id)?document.getElementById(id):null;}
  function reveal(target){if(target&&target.id==='faq-page')target.style.display='block';}
  function scrollToHash(){
    const target=section(location.hash);if(!target)return;
    reveal(target);cancelAnimationFrame(frame);
    frame=requestAnimationFrame(()=>{if(section(location.hash)===target)target.scrollIntoView({behavior:'instant',block:'start'});});
  }
  // Native fragment clicks create history entries. Reveal hidden FAQ before the default action.
  document.addEventListener('click',function(e){
    const a=e.target.closest('a[href]');if(!a||e.defaultPrevented||e.button!==0||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
    const url=new URL(a.href,location.href);
    if(url.origin!==location.origin||url.pathname!==location.pathname||url.search!==location.search)return;
    const target=section(url.hash);if(!target)return;
    reveal(target);
    if(url.hash===location.hash){e.preventDefault();scrollToHash();}
  },true);
  window.addEventListener('hashchange',scrollToHash);
  window.addEventListener('popstate',scrollToHash);
  window.addEventListener('pageshow',scrollToHash);
  scrollToHash();
})();
