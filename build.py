"""cv.yaml -> site/ (EN + TR HTML). PDF'ler workflow'da Chrome ile bu sayfalardan uretilir."""
import pathlib
import shutil

import yaml

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "site"
cfg = yaml.safe_load((ROOT / "cv.yaml").read_text(encoding="utf-8"))
P = cfg["person"]

CSS = """
:root{--bg:#f6f7f9;--card:#fff;--ink:#1c2430;--muted:#5d6877;--accent:#0b6e8a;--line:#e3e7ec;--display:"Geist Pixel",Georgia,serif;--mono:"DM Mono",ui-monospace,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace}
*{box-sizing:border-box}
body{margin:0;font-family:var(--mono);font-size:15px;background:var(--bg);color:var(--ink);line-height:1.7}
.wrap{max-width:860px;margin:0 auto;padding:40px 20px 64px}
header{margin-bottom:28px}
.hero{display:flex;gap:24px;align-items:center}
.hero img{width:140px;height:181px;object-fit:cover;border-radius:14px;border:1px solid var(--line);box-shadow:0 2px 10px rgba(0,0,0,.08)}
h1{margin:0;font-family:var(--display);font-weight:400;font-size:39.3px;line-height:1.15;letter-spacing:0}
.role{color:var(--accent);font-size:15px;font-weight:500;margin:.2rem 0 .6rem}
.meta{color:var(--muted);font-size:15px}
.actions{margin-top:18px;display:flex;gap:10px;flex-wrap:wrap}
.btn{display:inline-block;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:500;font-size:11.8px}
.btn.primary{background:var(--accent);color:#fff}
.btn.ghost{border:1px solid var(--line);color:var(--ink);background:var(--card)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:26px 0}
.stat{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px;text-align:center}
.stat b{display:block;font-family:var(--display);font-weight:400;font-size:24.3px;color:var(--accent)}
.stat span{font-size:11.8px;letter-spacing:.06em;color:var(--muted)}
section{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:22px 24px;margin-bottom:16px}
.profile-notes{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,1fr);gap:12px}
.profile-notes section p{margin:0}
@media(max-width:560px){.profile-notes{grid-template-columns:1fr;gap:0}}
h2{margin:0 0 12px;font-weight:500;font-size:11.8px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.job{margin-bottom:20px}.job:last-child{margin-bottom:0}
.job h3{margin:0;font-size:19.1px;font-weight:500}
.job .sub{color:var(--muted);font-size:15px;margin-bottom:6px}
ul{margin:.4rem 0 0;padding-left:1.2rem}li{margin-bottom:.3rem}
footer{color:var(--muted);font-size:11.8px;text-align:center;margin-top:28px}
.print-only{display:none}
@media(max-width:560px){.hero{flex-direction:column;align-items:flex-start}}
.jh{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap}
.per{font-family:var(--mono);font-size:11.8px;color:#5b6b7a;white-space:nowrap;text-align:right}
@media print{
 .jh{flex-wrap:nowrap}
 section p,.job li{text-align:justify;text-justify:inter-word;hyphens:auto;-webkit-hyphens:auto}
 .profile-notes section p{text-align:left}
 .job li{margin-bottom:2px}
  @page{size:A4;margin:12mm}
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  body{background:#fff;font-size:8.5pt;line-height:1.5}
   .role,.meta,.job .sub{font-size:8.5pt} .job h3{font-size:10.8pt} .per,h2,.stat span{font-size:6.7pt}
  .wrap{max-width:none;padding:0}
  header{margin-bottom:10px}
  h1{font-size:22.25pt}
  .hero img{width:100px;height:129px;box-shadow:none}
  .actions,footer{display:none}
  .print-only{display:block}
  .stats{margin:12px 0}
  .stat{padding:8px}.stat b{font-size:13.75pt}
  section{padding:8px 14px;margin-bottom:7px;break-inside:avoid}
  section h2{margin-bottom:6px}
  section p{margin:0}
  .profile-notes{grid-template-columns:minmax(0,3fr) minmax(0,1fr);gap:8px;break-inside:avoid}
  .job{margin-bottom:9px;break-inside:avoid}
}
"""


FONT_CSS = (ROOT / "assets" / "fonts" / "fonts.css").read_text(encoding="utf-8")


def render(lang):
    t = cfg[lang]
    is_en = lang == "en"
    up = "" if is_en else "../"
    page_url = "https://zzbarbaros-png.github.io/" if is_en else "https://zzbarbaros-png.github.io/tr/"
    pdf = "Barbaros_Gokmen_CV.pdf" if is_en else "../Barbaros_Gokmen_CV_TR.pdf"
    other = "tr/" if is_en else "../"
    stats = "".join(
        f'<div class="stat"><b>{s["value"]}</b><span>{s["label"]}</span></div>' for s in t["stats"]
    )
    jobs = "".join(
        f'<div class="job"><div class="jh"><h3>{j["title"]}</h3><span class="per">{j["period"]}</span></div><div class="sub">{j["org"]}</div>'
        f'<ul>{"".join(f"<li>{b}</li>" for b in j["bullets"])}</ul></div>'
        for j in t["jobs"]
    )
    edu = "".join(
        f'<div class="job"><h3>{e["title"]}</h3><div class="sub">{e["sub"]}</div></div>' for e in t["education"]
    )
    return f"""<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["page_title"]}</title>
<meta name="description" content="{t["description"]}">
<link rel="canonical" href="{page_url}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{t["page_title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:url" content="{page_url}">
<meta property="og:image" content="https://zzbarbaros-png.github.io/photo.jpg">
<meta name="twitter:card" content="summary">
<style>{FONT_CSS.replace("__UP__", up)}{CSS}</style>
</head>
<body>
<div class="wrap">
<header class="hero">
<img src="{up}photo.jpg" alt="{P["name"]}" width="140" height="181">
<div>
<h1>{P["name"]}</h1>
<div class="role">{t["role"]}</div>
<div class="meta">{t["location"]} &middot; <a href="mailto:{P["email"]}">{P["email"]}</a></div>
<div class="meta print-only">{P["phone"]} &middot; {P["linkedin"]}</div>
<div class="actions">
<a class="btn primary" href="{pdf}" download>{t["pdf_label"]}</a>
<a class="btn ghost" href="https://wa.me/{P["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a>
<a class="btn ghost" id="mail" href="mailto:{P["email"]}">{t["mail_label"]}</a>
<a class="btn ghost" href="{P["linkedin"]}" target="_blank" rel="noopener">LinkedIn</a>
<a class="btn ghost" href="{other}">{t["other_lang_label"]}</a>
</div>
</div>
</header>
<div class="stats">{stats}</div>
<section><h2>{t["summary_title"]}</h2><p>{t["summary"]}</p></section>
<div class="profile-notes">
<section><h2>{t["open_to_title"]}</h2><p>{t["open_to"]}</p></section>
<section><h2>{t["languages_title"]}</h2><p>{t["languages"]}</p></section>
</div>
<section><h2>{t["experience_title"]}</h2>{jobs}</section>
<section><h2>{t["education_title"]}</h2>{edu}</section>
<footer>&copy; {P["name"]}</footer>
</div>
<script>document.getElementById('mail').addEventListener('click',function(){{try{{navigator.clipboard.writeText('{P["email"]}');this.textContent='{t["copied_label"]}'}}catch(e){{}}}});</script>
</body>
</html>
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "tr").mkdir(parents=True)
    (OUT / "index.html").write_text(render("en"), encoding="utf-8")
    (OUT / "tr" / "index.html").write_text(render("tr"), encoding="utf-8")
    shutil.copy(ROOT / "assets" / "photo.jpg", OUT / "photo.jpg")
    shutil.copytree(ROOT / "assets" / "fonts", OUT / "fonts", ignore=shutil.ignore_patterns("fonts.css"))
    print("site/ hazir:", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*") if p.is_file()))


if __name__ == "__main__":
    main()
