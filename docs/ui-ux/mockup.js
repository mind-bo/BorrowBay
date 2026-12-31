/* Behaviour that the mockups need. The build writes its own script with the same rules
   (SCREENS.md, "Requirements for the build"). */
const composer = document.querySelector('.composer');
const input = composer.querySelector('textarea');

/* The focus stays above the sticky composer (WCAG 2.4.11). */
new ResizeObserver(() => {
  document.documentElement.style.setProperty('--composer-height', composer.offsetHeight + 'px');
}).observe(composer);

/* Growth of the input where field-sizing is absent. The CSS limits it to 8 lines. */
if (!CSS.supports('field-sizing', 'content')) {
  input.addEventListener('input', () => {
    input.style.height = 'auto';
    input.style.height = input.scrollHeight + 'px';
  });
}

/* Enter sends, Shift+Enter adds a line, no send during IME composition. */
input.addEventListener('keydown', (event) => {
  if (event.key !== 'Enter' || event.shiftKey || event.isComposing) return;
  event.preventDefault();
  composer.requestSubmit();
});
composer.addEventListener('submit', (event) => event.preventDefault()); // a mockup sends nothing

document.querySelector('.dialog')?.showModal();
