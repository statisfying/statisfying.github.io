// The header's Products and Menu panels are <details> elements, so they open and
// close without this script. It adds what people expect of a menu: a click
// elsewhere or Escape closes it, opening one closes the other, and following a
// link inside it (Our approach, Contact) does not leave it open over the page.
(() => {
  const menus = [...document.querySelectorAll('.site-header details')];

  function close(menu, returnFocus) {
    if (!menu.open) return;
    menu.open = false;
    if (returnFocus) menu.querySelector('summary').focus();
  }

  menus.forEach((menu) => {
    menu.addEventListener('toggle', () => {
      if (menu.open) menus.forEach((other) => other !== menu && close(other));
    });
    menu.addEventListener('click', (event) => {
      if (event.target.closest('a')) close(menu);
    });
  });

  document.addEventListener('click', (event) => {
    menus.forEach((menu) => { if (!menu.contains(event.target)) close(menu); });
  });

  document.addEventListener('keydown', (event) => {
    if (event.key !== 'Escape') return;
    menus.forEach((menu) => close(menu, menu.contains(document.activeElement)));
  });
})();
