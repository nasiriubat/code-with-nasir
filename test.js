// Runs the real update() from index.html on many bills and checks that the shares add up to the total.
const fs = require('fs');
const html = fs.readFileSync('index.html', 'utf8');
const code = html.match(/function update\(\) \{[\s\S]*?\n    \}/)[0];
const el = { bill: {}, tip: {}, people: {}, each: {}, note: {} };
const update = new Function('$', code + '; return update;')(id => el[id]);

let checked = 0, wrong = 0;
for (let cents = 1; cents <= 20000; cents += 7)
  for (const tip of [0, 5, 10, 12.5, 15])
    for (let people = 1; people <= 12; people++) {
      el.bill.value = String(cents / 100); el.tip.value = String(tip); el.people.value = String(people);
      el.note.textContent = '';
      update();
      const each = Math.round(Number(el.each.textContent.slice(1)) * 100);
      const extra = Number((el.note.textContent.match(/(\d+) of/) || [0, 0])[1]);
      const total = Math.round(cents * (100 + tip) / 100);
      checked++;
      if (each * people + extra !== total) wrong++;
    }
console.log(`checked ${checked} bills`);
console.log(`wrong: ${wrong}`);
