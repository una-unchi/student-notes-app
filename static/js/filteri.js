document.addEventListener("DOMContentLoaded", function () {
  var od = document.querySelector('[name="datum_od"]');
  var doEl = document.querySelector('[name="datum_do"]');
  if (!od || !doEl) return;
  function uskladi() { doEl.min = od.value || ""; }
  od.addEventListener("change", uskladi);
  uskladi();
});
