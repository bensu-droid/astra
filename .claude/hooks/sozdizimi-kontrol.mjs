// index.html içindeki <script> bloklarının JavaScript sözdizimini kontrol eder.
// Hook olarak: Claude Code düzenlenen dosyanın bilgisini stdin'den JSON olarak verir.
// Elle kullanım: node .claude/hooks/sozdizimi-kontrol.mjs index.html
// Hata varsa çıkış kodu 2 olur ve mesaj Claude'a gösterilir.
import { readFileSync } from "node:fs";
import { basename } from "node:path";
import vm from "node:vm";

function hedefDosya() {
  if (process.argv[2]) return process.argv[2];
  let girdi = "";
  try { girdi = readFileSync(0, "utf8"); } catch { return null; }
  try { return JSON.parse(girdi)?.tool_input?.file_path ?? null; } catch { return null; }
}

const dosya = hedefDosya();
if (!dosya || basename(dosya) !== "index.html") process.exit(0);

const html = readFileSync(dosya, "utf8");
const blok = /<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)<\/script>/gi;
const hatalar = [];
let m, sira = 0;
while ((m = blok.exec(html))) {
  sira++;
  const satir = html.slice(0, m.index).split("\n").length;
  try {
    new vm.Script(m[1], { filename: `index.html (script ${sira}, satır ${satir}'den başlar)` });
  } catch (e) {
    const yer = (e.stack || "").split("\n")[0];
    hatalar.push(`Script ${sira} (index.html satır ${satir}'den başlıyor): ${e.message}\n  ${yer}`);
  }
}

if (hatalar.length) {
  console.error("index.html içinde JavaScript sözdizimi hatası var; uygulama açılmayabilir. Düzelt:\n" + hatalar.join("\n"));
  process.exit(2);
}
process.exit(0);
