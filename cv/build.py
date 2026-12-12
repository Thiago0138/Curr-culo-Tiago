"""Gera o CV (PT e EN) em HTML e PDF.

Uso:  python3 cv/build.py
Saída: cv/CV_Tiago_Goncalves_PT.pdf e cv/CV_Tiago_Goncalves_EN.pdf
"""
import pathlib
import subprocess

HERE = pathlib.Path(__file__).resolve().parent

T = {
    "pt": {
        "lang": "pt",
        "title": "Marketing &amp; Social Media",
        "contact": "Contacto",
        "location": "Lisboa, Portugal",
        "skills": "Competências",
        "skills_list": ["Gestão de redes sociais", "Marketing de influência", "Meta Ads", "Criação de conteúdo",
                        "Email marketing", "Branding e posicionamento", "E-commerce", "Eventos"],
        "tools": "Ferramentas",
        "strengths": "Pontos fortes",
        "strengths_list": ["Criatividade e dinamismo", "Comunicação", "Resolução de problemas",
                           "Gestão de tempo", "Adaptabilidade", "Espírito de equipa"],
        "languages": "Idiomas",
        "pt": "Português", "pt_lvl": "Nativo",
        "en": "Inglês", "en_lvl": "Intermédio-avançado",
        "profile": "Perfil",
        "profile_text": "Marketeer com 5 anos de experiência e mestrado em Gestão de Marketing. Já trabalhei em saúde, "
                        "retalho, educação e seguros, e em todos fiz um pouco de tudo. Em 2025 criei a Khora, uma marca "
                        "portuguesa de streetwear ligada à música eletrónica, onde trato de tudo: da marca e dos "
                        "fornecedores às redes sociais, ao marketing de influência e às vendas.",
        "experience": "Experiência",
        "present": "Presente",
        "khora_role": "Co-fundador",
        "khora_when": "Jul 2025 - Presente",
        "khora_bullets": [
            "Criação da marca de raiz com a Sara Caldas: identidade, posicionamento e lugar no mercado, num nicho praticamente por explorar em Portugal.",
            "Fornecedores e produção, desenvolvimento das coleções e gestão da loja online.",
            "Redes sociais, conteúdo, marketing de influência e campanhas de Meta Ads.",
            "Construção de comunidade e vendas diretas em eventos.",
        ],
        "kpis": [("+1M", "visualizações desde maio"), ("+200", "vendas"), ("+5k €", "nos primeiros meses"), ("1.300", "seguidores ativos")],
        "jobs": [
            ("Belmonte Seguros e Benefícios", "Marketing e Operações", "Jan 2025 - Jul 2025",
             "Redes sociais, email marketing, eventos, website, campanhas e criação de conteúdo. Gestão da carteira de clientes, faturação e controlo de pagamentos."),
            ("ISCTE Executive Education", "Marketeer", "Mar 2024 - Dez 2024",
             "Redes sociais, email marketing, planeamento de eventos, gestão do website e preparação de campanhas."),
            ("Advanced Sterilization Products", "Assistente de Marketing", "Jan 2022 - Out 2023",
             "Revisão de conteúdos, campanhas, email marketing, redes sociais, análise da concorrência e organização de eventos."),
            ("Staples Portugal", "Estágio em Marketing", "Mar 2021 - Jun 2021",
             "Estratégias para a aplicação móvel, fidelização e análise da concorrência."),
        ],
        "education": "Formação",
        "edu": [
            ("Mestrado em Gestão de Marketing", "IPAM, Instituto Português de Administração de Marketing", "2021 - 2023"),
            ("Licenciatura em Gestão de Marketing", "IPAM, Instituto Português de Administração de Marketing", "2018 - 2021"),
            ("Certificação Google AdWords", "Google", "2020"),
            ("PDEAD, Agente de Seguros, Corretor ou Mediador de Resseguros", "Ramos Vida e Não Vida", ""),
        ],
    },
    "en": {
        "lang": "en",
        "title": "Marketing &amp; Social Media",
        "contact": "Contact",
        "location": "Lisbon, Portugal",
        "skills": "Skills",
        "skills_list": ["Social media management", "Influencer marketing", "Meta Ads", "Content creation",
                        "Email marketing", "Branding and positioning", "E-commerce", "Events"],
        "tools": "Tools",
        "strengths": "Strengths",
        "strengths_list": ["Creativity and drive", "Communication", "Problem solving",
                           "Time management", "Adaptability", "Team spirit"],
        "languages": "Languages",
        "pt": "Portuguese", "pt_lvl": "Native",
        "en": "English", "en_lvl": "Upper intermediate",
        "profile": "Profile",
        "profile_text": "Marketer with 5 years of experience and a master's in Marketing Management. I've worked in "
                        "healthcare, retail, education and insurance, doing a bit of everything in each role. In 2025 I "
                        "co-founded Khora, a Portuguese streetwear brand inspired by electronic music, where I handle it "
                        "all: from brand and suppliers to social media, influencer marketing and sales.",
        "experience": "Experience",
        "present": "Present",
        "khora_role": "Co-founder",
        "khora_when": "Jul 2025 - Present",
        "khora_bullets": [
            "Built the brand from scratch with Sara Caldas: identity, positioning and market fit, in a niche barely explored in Portugal.",
            "Suppliers and production, collection development and online store management.",
            "Social media, content, influencer marketing and Meta Ads campaigns.",
            "Community building and direct sales at events.",
        ],
        "kpis": [("+1M", "views since May"), ("+200", "sales"), ("+€5k", "in the first months"), ("1,300", "active followers")],
        "jobs": [
            ("Belmonte Seguros e Benefícios", "Marketing and Operations", "Jan 2025 - Jul 2025",
             "Social media, email marketing, events, website, campaigns and content creation. Client portfolio management, invoicing and payment control."),
            ("ISCTE Executive Education", "Marketer", "Mar 2024 - Dec 2024",
             "Social media, email marketing, event planning, website management and campaign preparation."),
            ("Advanced Sterilization Products", "Marketing Assistant", "Jan 2022 - Oct 2023",
             "Content review, campaigns, email marketing, social media, competitor analysis and event organisation."),
            ("Staples Portugal", "Marketing Intern", "Mar 2021 - Jun 2021",
             "Mobile app strategy, loyalty strategy and competitor analysis."),
        ],
        "education": "Education",
        "edu": [
            ("Master in Marketing Management", "IPAM, Portuguese Institute of Marketing Administration", "2021 - 2023"),
            ("Degree in Marketing Management", "IPAM, Portuguese Institute of Marketing Administration", "2018 - 2021"),
            ("Google AdWords Certificate", "Google", "2020"),
            ("PDEAD, Insurance Agent, Broker or Reinsurance Intermediary", "Life and Non-Life lines", ""),
        ],
    },
}

TOOLS = ["Meta Ads", "Canva", "CapCut", "WordPress", "Mailchimp", "HubSpot", "Salesforce", "Showpad", "Excel", "PowerPoint"]

CSS = """
@page { size: A4; margin: 0; }
:root { --ink:#14120f; --cream:#f4efe6; --surface:#ebe4d7; --muted:#6b645a; --line:rgba(20,18,15,.14);
        --accent:#b5532c; --blue:#2f6bff; --on-dark:#e9e2d4; --on-dark-muted:#a39b8d; }
* { box-sizing:border-box; margin:0; padding:0; }
html, body { width:210mm; height:297mm; }
body { font-family:"Inter",sans-serif; font-size:8.1pt; line-height:1.4; color:var(--ink); background:var(--cream);
       -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.page { display:grid; grid-template-columns:62mm 1fr; grid-template-rows:297mm; height:297mm; overflow:hidden; }
ul { list-style:none; }
.serif { font-family:"Fraunces",serif; }

aside { background:var(--ink); color:var(--on-dark); padding:11mm 8mm 9mm 9mm; display:flex; flex-direction:column; gap:5.2mm; overflow:hidden; }
.photo { width:38mm; height:46mm; border-radius:19mm 19mm 3mm 3mm; overflow:hidden; }
.photo img { width:100%; height:100%; object-fit:cover; object-position:center 30%; }
aside h3 { font-size:7pt; letter-spacing:.16em; text-transform:uppercase; color:#e08a62; font-weight:600; margin-bottom:2mm; }
aside li { color:var(--on-dark); font-size:7.8pt; }
.contact li { display:flex; flex-direction:column; margin-bottom:1.2mm; }
.contact small { font-size:6.6pt; letter-spacing:.08em; text-transform:uppercase; color:var(--on-dark-muted); }
.contact a { color:var(--on-dark); text-decoration:none; }
.dots li { padding:.7mm 0; border-bottom:1px solid rgba(233,226,212,.12); }
.chips { display:flex; flex-wrap:wrap; gap:1.2mm; }
.chips li { font-size:7pt; border:1px solid rgba(233,226,212,.25); border-radius:99px; padding:.6mm 2.4mm; }
.lang li { display:flex; justify-content:space-between; align-items:center; padding:.6mm 0; }
.lang span { color:var(--on-dark-muted); font-size:7.6pt; }

main { padding:12mm 12mm 8mm 10mm; overflow:hidden; display:flex; flex-direction:column; }
.name { font-family:"Fraunces",serif; font-weight:500; font-size:30pt; line-height:.95; letter-spacing:-.02em; }
.name em { font-style:italic; font-weight:300; color:var(--accent); }
.role { margin-top:2.4mm; font-size:8pt; letter-spacing:.18em; text-transform:uppercase; color:var(--accent); font-weight:600; }
section { margin-top:5mm; }
h2 { font-family:"Fraunces",serif; font-weight:500; font-size:13pt; letter-spacing:-.01em; padding-bottom:1.2mm;
     border-bottom:1px solid var(--line); margin-bottom:2.4mm; display:flex; align-items:baseline; gap:2.4mm; }
h2 i { font-size:8.5pt; color:var(--accent); }
.profile p { color:#3d3832; font-size:8.3pt; }

.khora { background:var(--ink); color:var(--on-dark); border-radius:3mm; padding:3.6mm 4.6mm; margin-bottom:2.4mm; position:relative; overflow:hidden; }
.khora::after { content:""; position:absolute; right:-18mm; top:-22mm; width:60mm; height:60mm; border-radius:50%;
                background:radial-gradient(circle, rgba(47,107,255,.35), transparent 65%); }
.job-head { display:flex; justify-content:space-between; align-items:baseline; gap:4mm; }
.job-head h4 { font-family:"Fraunces",serif; font-weight:500; font-size:10.4pt; }
.when { font-size:7.4pt; color:var(--muted); white-space:nowrap; font-variant-numeric:tabular-nums; }
.khora .when { color:var(--on-dark-muted); }
.pos { font-size:7.8pt; font-weight:600; color:var(--accent); margin:.2mm 0 .9mm; }
.khora .pos { color:#7fa2ff; }
.khora ul { position:relative; z-index:1; }
.khora li { padding-left:3.4mm; position:relative; color:#cfc8bb; margin-bottom:.5mm; }
.khora li::before { content:"→"; position:absolute; left:0; color:#7fa2ff; font-size:7pt; top:.2mm; }
.kpis { display:grid; grid-template-columns:repeat(4,1fr); margin-top:2.2mm; border-top:1px solid rgba(233,226,212,.16); position:relative; z-index:1; }
.kpis div { padding-top:1.8mm; }
.kpis div + div { padding-left:3mm; border-left:1px solid rgba(233,226,212,.16); }
.kpis strong { display:block; font-family:"Fraunces",serif; font-weight:500; font-size:14pt; line-height:1; color:#fff; }
.kpis span { font-size:6.8pt; color:var(--on-dark-muted); }

.job { padding:1.7mm 0; border-bottom:1px solid var(--line); }
.job:last-child { border-bottom:0; }
.job p:last-child { color:#4a443d; }

.edu li { display:grid; grid-template-columns:1fr auto; gap:0 4mm; padding:1.1mm 0; border-bottom:1px solid var(--line); }
.edu li:last-child { border-bottom:0; }
.edu strong { font-weight:600; font-size:8.6pt; }
.edu small { grid-column:1; color:var(--muted); font-size:7.6pt; }
.edu .when { grid-row:1; grid-column:2; }
"""


def render(t):
    jobs = "".join(
        f'<div class="job"><div class="job-head"><h4>{c}</h4><span class="when">{w}</span></div>'
        f'<p class="pos">{r}</p><p>{d}</p></div>' for c, r, w, d in t["jobs"])
    edu = "".join(f'<li><strong>{a}</strong><span class="when">{w}</span><small>{b}</small></li>' for a, b, w in t["edu"])
    kpis = "".join(f"<div><strong>{n}</strong><span>{l}</span></div>" for n, l in t["kpis"])
    bullets = "".join(f"<li>{b}</li>" for b in t["khora_bullets"])
    return f"""<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><title>CV Tiago Gonçalves</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..600&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body><div class="page">
<aside>
  <div class="photo"><img src="../assets/tiago.jpg" alt=""></div>
  <div class="contact"><h3>{t['contact']}</h3><ul>
    <li><small>Email</small><a href="mailto:tiagomgoncalves2021@gmail.com">tiagomgoncalves2021@gmail.com</a></li>
    <li><small>Tel.</small><a href="tel:+351925446214">+351 925 446 214</a></li>
    <li><small>LinkedIn</small><a href="https://www.linkedin.com/in/tiago-gon%C3%A7alves2024">in/tiago-gonçalves2024</a></li>
    <li><small>{'Local' if t['lang']=='pt' else 'Location'}</small>{t['location']}</li>
  </ul></div>
  <div><h3>{t['skills']}</h3><ul class="dots">{''.join(f'<li>{s}</li>' for s in t['skills_list'])}</ul></div>
  <div><h3>{t['tools']}</h3><ul class="chips">{''.join(f'<li>{s}</li>' for s in TOOLS)}</ul></div>
  <div><h3>{t['strengths']}</h3><ul class="chips">{''.join(f'<li>{s}</li>' for s in t['strengths_list'])}</ul></div>
  <div><h3>{t['languages']}</h3><ul class="lang">
    <li>{t['pt']} <span>{t['pt_lvl']}</span></li><li>{t['en']} <span>{t['en_lvl']}</span></li></ul></div>
</aside>
<main>
  <h1 class="name">Tiago<br><em>Gonçalves</em></h1>
  <p class="role">{t['title']}</p>
  <section class="profile"><h2><i>01</i>{t['profile']}</h2><p>{t['profile_text']}</p></section>
  <section><h2><i>02</i>{t['experience']}</h2>
    <div class="khora">
      <div class="job-head"><h4>Khora Clothing</h4><span class="when">{t['khora_when']}</span></div>
      <p class="pos">{t['khora_role']}</p>
      <ul>{bullets}</ul>
      <div class="kpis">{kpis}</div>
    </div>
    {jobs}
  </section>
  <section><h2><i>03</i>{t['education']}</h2><ul class="edu">{edu}</ul></section>
</main>
</div></body></html>"""


JS = """
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + src, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const overflow = await p.evaluate(() => ['main','aside'].map(s => { const m = document.querySelector(s); return s + ':' + (m.scrollHeight - m.clientHeight); }).join(' '));
  await p.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  console.log(out, 'overflow(px)=', overflow);
  await b.close();
})();
"""

if __name__ == "__main__":
    js = HERE / ".render.js"
    js.write_text(JS)
    try:
        for code, t in T.items():
            html = HERE / f"cv-{code}.html"
            html.write_text(render(t), encoding="utf-8")
            subprocess.run(["node", str(js), str(html), str(HERE / f"CV_Tiago_Goncalves_{code.upper()}.pdf")], check=True)
    finally:
        js.unlink(missing_ok=True)
