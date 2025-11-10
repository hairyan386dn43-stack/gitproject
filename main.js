async function clickAddButtonNTimes(n, delay = 50) {
  const addButton = document.querySelector('span.text-success.cursor-pointer.font-size-1.font-size-xl-1');

  if (!addButton) {
    console.warn('Add button not found.');
    return;
  }

  for (let i = 0; i < n; i++) {
    addButton.click();
    await new Promise(resolve => setTimeout(resolve, delay));
  }
}

async function addTagsToInputGroup(container, placeholderText, tagValues, delay = 50) {
  const input = Array.from(container.querySelectorAll('.tag-new'))
    .find(el => el.placeholder === placeholderText);

  if (!input) {
    console.warn(`No input found with placeholder "${placeholderText}" in one of the rows.`);
    return;
  }

  for (let i = 0; i < tagValues.length; i++) {
    input.focus();
    input.value = tagValues[i];
    input.dispatchEvent(new Event('input', { bubbles: true }));

    await new Promise(resolve => setTimeout(resolve, delay));

    input.dispatchEvent(new KeyboardEvent('keydown', {
      bubbles: true,
      cancelable: true,
      key: 'Enter',
      code: 'Enter',
      keyCode: 13,
      which: 13
    }));

    await new Promise(resolve => setTimeout(resolve, delay));
  }
}


async function fillAllRows(dataList) {
  const rows = document.querySelectorAll('.rule-item');

  for (let i = 0; i < dataList.length; i++) {
    const row = rows[i];
    const entry = dataList[i];

    if (!row || !entry) continue;

    await addTagsToInputGroup(row, 'Khóa chính', entry.main);
    await addTagsToInputGroup(row, 'Khóa phụ', entry.plus);
    await addTagsToInputGroup(row, 'Khóa loại trừ', entry.minus);
  }
}

(async () => {
  await clickAddButtonNTimes(dataList.length - 1);
  console.log('All buttons clicked!');
// Start the process
fillAllRows(dataList);
})();