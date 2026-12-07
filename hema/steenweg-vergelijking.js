document.querySelectorAll('[data-steenweg-comparison]').forEach(comparison => {
  const range = comparison.querySelector('input[type="range"]');
  const stage = comparison.querySelector('.steenweg-stage');
  const update = () => {
    comparison.style.setProperty('--split', `${range.value}%`);
    range.setAttribute('aria-valuetext', `${range.value} procent oud links, ${100 - range.value} procent nieuw rechts`);
  };
  update();
  comparison.classList.add('is-interactive');
  range.disabled = false;
  range.addEventListener('input', update);

  // Pointer capture keeps dragging reliable outside the image; vertical swipes scroll.
  let pointer;
  const move = event => {
    const bounds = stage.getBoundingClientRect();
    range.value = Math.round(Math.max(0, Math.min(100, (event.clientX - bounds.left) / bounds.width * 100)));
    update();
  };
  stage.addEventListener('pointerdown', event => {
    if (!event.isPrimary || event.button !== 0) return;
    pointer = event.pointerId;
    stage.setPointerCapture(pointer);
    range.focus({ preventScroll: true });
    move(event);
  });
  stage.addEventListener('pointermove', event => {
    if (event.pointerId === pointer) move(event);
  });
  const finish = () => { pointer = undefined; };
  stage.addEventListener('pointerup', finish);
  stage.addEventListener('pointercancel', finish);
  stage.addEventListener('lostpointercapture', finish);
});
