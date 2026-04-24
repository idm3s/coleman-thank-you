// Toggle reveal cards open/closed when their trigger is clicked
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.reveal-card').forEach(card => {
    const trigger = card.querySelector('.reveal-trigger');
    if (!trigger) return;
    trigger.addEventListener('click', () => {
      const open = card.dataset.revealed === 'true';
      card.dataset.revealed = open ? 'false' : 'true';
      trigger.setAttribute('aria-expanded', String(!open));
    });
  });
});
