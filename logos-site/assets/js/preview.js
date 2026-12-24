document.addEventListener('submit', function(e) {
  e.preventDefault();
  let f=e.target;
  if (f.querySelector('[aria-invalid=true]')) return;
  let message=f.querySelector('.form-status');
  if (message) {
    message.textContent='Preview only. Nothing was submitted.';
    message.className='form-status';
    message.setAttribute('data-show','true');
  }
  let b=f.querySelector('[type=submit]');
  if (b) { b.classList.remove('is-loading'); b.removeAttribute('aria-disabled'); b.disabled=false; b.removeAttribute('aria-busy'); b.replaceChildren(...reviewLabels.get(b)); }
});
const reviewLabels = new WeakMap();
for (const b of document.querySelectorAll('form [type=submit]')) {
  reviewLabels.set(b, Array.from(b.childNodes));
}
