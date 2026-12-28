const openButton = document.querySelector('.fab');
const overlay = document.querySelector('.overlay');
const closeButton = document.querySelector('.close');
function closeModal() { overlay.hidden = true; openButton.focus(); }
openButton.addEventListener('click', () => { overlay.hidden = false; closeButton.focus(); });
closeButton.addEventListener('click', closeModal);
overlay.addEventListener('click', event => { if (event.target === overlay) closeModal(); });
document.addEventListener('keydown', event => { if (event.key === 'Escape' && !overlay.hidden) closeModal(); });
