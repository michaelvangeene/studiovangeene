(() => {
  const bank = document.getElementById('beeldenbank');
  if (!bank) return;
  const form = bank.querySelector('.bank-tools');
  const status = bank.querySelector('.bank-status');
  const empty = bank.querySelector('.bank-empty');
  const linkSection = bank.querySelector('.bank-links');
  const grids = [bank.querySelector('[data-bank-images]'), bank.querySelector('[data-bank-links]')];
  const normalize = value => value.toLocaleLowerCase('nl').normalize('NFD').replace(/\p{Diacritic}/gu, '');
  const entries = Array.from(bank.querySelectorAll('[data-bank-item]'), element => ({
    element, ...element.dataset, text: normalize(element.textContent)
  }));

  function filter() {
    const values = new FormData(form);
    const words = normalize(values.get('query') || '').trim().split(/\s+/).filter(Boolean);
    const period = String(values.get('period') || '').split('/').map(Number);
    const location = values.get('location');
    const type = values.get('type');
    const counts = { image: 0, link: 0 };
    const direction = values.get('sort') === 'desc' ? -1 : 1;
    const sorted = [...entries].sort((a, b) => direction * (a.start.localeCompare(b.start) || a.end.localeCompare(b.end) || a.element.id.localeCompare(b.element.id)));
    for (const entry of sorted) {
      // Include a dated range when it overlaps the chosen period, rather than inventing a year.
      const matches = (!period[0] || (Number(entry.start.slice(0, 4)) <= period[1] && Number(entry.end.slice(0, 4)) >= period[0])) &&
        (!location || entry.location === location) && (!type || entry.types.split(' ').includes(type)) &&
        words.every(word => entry.text.includes(word));
      entry.element.hidden = !matches;
      if (matches) counts[entry.mode]++;
      grids[entry.mode === 'image' ? 0 : 1].append(entry.element);
    }
    status.textContent = `${counts.image} ${counts.image === 1 ? 'beeld' : 'beelden'} · ${counts.link} ${counts.link === 1 ? 'bronverwijzing' : 'bronverwijzingen'}`;
    empty.hidden = counts.image + counts.link !== 0;
    linkSection.hidden = counts.link === 0;
    grids[0].hidden = counts.image === 0;
  }
  form.hidden = false;
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('input', filter);
  form.addEventListener('change', filter);
  form.addEventListener('reset', () => requestAnimationFrame(filter));
  filter();
})();
