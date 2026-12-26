const $ = id => document.getElementById(id);
const widths = { "I dobët": "33%", "Mesatar": "66%", "I fortë": "100%" };
let password = "", latest = 0;

async function generate() {
  const mine = ++latest;
  const types = [...document.querySelectorAll("input[type=checkbox]:checked")].map(i => i.value);
  password = "";
  $("copy").disabled = true;
  try {
    const response = await fetch("/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ length: Number($("length").value), types })
    });
    const data = await response.json();
    if (mine !== latest) return;
    if (!response.ok) return fail(data.error);
    password = data.password;
    $("password").textContent = password;
    $("status").textContent = "Forca: " + data.strength;
    $("meter").dataset.level = data.strength;
    $("meter").style.width = widths[data.strength];
    $("copy").disabled = false;
  } catch {
    if (mine === latest) fail("Nuk u lidh me serverin. Provo përsëri.");
  }
}

function fail(message) {
  $("password").textContent = "…";
  $("meter").style.width = "0";
  $("status").textContent = message;
}

$("generate").onclick = generate;
$("copy").onclick = async () => {
  try {
    await navigator.clipboard.writeText(password);
    $("status").textContent = "U kopjua.";
  } catch {
    $("status").textContent = "Kopjimi dështoi. Zgjidhe tekstin dhe kopjoje vetë.";
  }
};
$("length").oninput = () => $("shown").textContent = $("length").value;
document.querySelectorAll("input").forEach(i => i.onchange = generate);
generate();
