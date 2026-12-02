for (const collection of document.querySelectorAll('[data-collection]')) {
  const controls = collection.querySelector('.filters');
  const fields = Array.from(controls.querySelectorAll('select'));
  const search = controls.querySelector('input');
  const items = Array.from(collection.querySelectorAll('[data-item]'));
  const groups = collection.querySelectorAll('[data-group]');
  const result = controls.querySelector('output');
  function update() {
    const query = (search?.value || '').trim().toLowerCase();
    let count = 0;
    for (const item of items) {
      const matches = fields.every(field => !field.value ||
        item.dataset[field.dataset.field].split('|').includes(field.value));
      item.hidden = !(matches && item.textContent.toLowerCase().includes(query));
      if (!item.hidden) count++;
    }
    for (const group of groups) group.hidden = !group.querySelector('[data-item]:not([hidden])');
    result.textContent = count ? count + ' of ' + items.length + ' ' + collection.dataset.collection : 'No matches. Try clearing the filters.';
  }
  controls.hidden = false;
  controls.addEventListener('input', update);
  controls.querySelector('button').addEventListener('click', () => {
    for (const field of controls.querySelectorAll('input, select')) field.value = '';
    update();
  });
  update();
}

for (const link of document.querySelectorAll('a[href^="#project-"]')) {
  link.addEventListener('click', () => {
    const target = document.getElementById(link.hash.slice(1));
    target.closest('[data-collection]').querySelector('button').click();
    target.open = true;
  });
}
