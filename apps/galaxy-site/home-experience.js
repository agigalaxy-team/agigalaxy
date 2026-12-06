/* Explain the network illustration locally; navigation remains ordinary links. */
export function attachHomeExperience(root) {
  if (!root) return () => {};
  const {concepts} = JSON.parse(root.dataset.homeExample);
  function select(event) {
    const button = event.target.closest('[data-gh-concept]');
    if (!button || !root.contains(button)) return;
    const key = button.dataset.ghConcept;
    if (!Object.prototype.hasOwnProperty.call(concepts, key)) return;
    root.querySelectorAll('[data-gh-concept]').forEach(item => {
      item.setAttribute('aria-pressed', String(item === button));
    });
    root.querySelector('.gh-hero-network').dataset.ghConceptCurrent = key;
    root.querySelector('[data-gh-concept-copy]').textContent = concepts[key];
  }
  root.addEventListener('click', select);
  return () => root.removeEventListener('click', select);
}
