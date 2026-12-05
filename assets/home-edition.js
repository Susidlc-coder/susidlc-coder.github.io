const edition=document.querySelector('#updates');
if ('IntersectionObserver' in window) {
 const observer=new IntersectionObserver(entries=>{if(entries[0].isIntersecting){edition.classList.add('shine');observer.disconnect()}}, {threshold:0.15});
 observer.observe(edition);
}
