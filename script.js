(() => {
  const EN = {
    "nav.about": "About",
    "nav.experience": "Experience",
    "nav.services": "Services",
    "hero.cta2": "See services",
    "kr.1": "views since launch in May",
    "kr.2": "in revenue in the first months",
    "kr.3t": "Sold out",
    "kr.3": "stock sold out on launches",
    "kr.4": "active followers with real engagement",
    "kc.1t": "The starting point",
    "kc.1": "In Portugal, there were almost no clothing brands made for people who live electronic music. There was basically one. I saw an open space and built Khora from scratch. Today we compete directly with the niche's reference brand.",
    "kc.2t": "What I built",
    "kc.2": "Everything from day one: identity, positioning and the brand's place in the market. Then, a community that trusts the brand and identifies with it.",
    "kc.3t": "How we sell",
    "kc.3": "Community first. I talk every day with the people who follow us, sell in person at parties and run Meta Ads campaigns. Today people come up to us because they already know us from social media.",
    "sv.title": "Services",
    "sv.intro": "I help small brands, especially in fashion, lifestyle and <span class=\"nowrap\">e-commerce</span>, grow their presence and sell more. I do for other brands what I did for Khora.",
    "sv.1type": "One-off project",
    "sv.1t": "Brand audit",
    "sv.1": "A complete review of your brand, with a clear plan of what to change and where to start.",
    "sv.1a": "Social media and content review",
    "sv.1b": "Positioning and competitors",
    "sv.1c": "Website or online store review",
    "sv.1d": "Prioritised action plan",
    "sv.2type": "Monthly retainer",
    "sv.2t": "Social media management",
    "sv.2": "I run your brand's social media end to end, so you build a community that buys.",
    "sv.2a": "Strategy and content calendar",
    "sv.2b": "Content creation and publishing",
    "sv.2c": "Community management and engagement",
    "sv.2d": "Meta Ads campaigns",
    "sv.2e": "Monthly results report",
    "sv.cta": "Request a proposal",
    "nav.contact": "Contact",
    "hero.eyebrow": "Marketing & Operations · Lisbon",
    "hero.lede": "Marketer with 5 years of experience and a master's in Marketing Management. I have my own brand: Khora, a Portuguese streetwear brand inspired by electronic music.",
    "hero.cta1": "Get in touch",
    "hero.status": "Available for freelance",
    "stats.years": "years in marketing",
    "stats.master": "Marketing Management, IPAM",
    "stats.companies": "companies, 3 industries",
    "stats.brand": "brand co-founded",
    "about.title": "About",
    "about.p1": "I got into marketing because I like to communicate, and I stayed because no two days are ever the same.",
    "about.p2": "I've worked in healthcare, retail, education and insurance, and in every role I did a bit of everything. Social media, influencer marketing, email marketing, events, websites, campaigns, content creation. That variety taught me to adapt quickly and get hands-on with whatever is needed.",
    "s.1": "Dynamism & creativity",
    "s.2": "Time management",
    "s.3": "Communication",
    "s.4": "Problem solving",
    "s.5": "Adaptability",
    "s.6": "Team spirit",
    "khora.kicker": "Latest project",
    "khora.role": "Co-founder · Since July 2025",
    "khora.tag": "A Portuguese streetwear brand inspired by electronic music.",
    "khora.p1": "I co-founded Khora together with Sara Caldas, to build the largest community around electronic music and dance: a space with no judgment, where anyone, regardless of appearance, origin or identity, can express themselves through music, movement and aesthetics.",
    "khora.p2": "In a market where electronic music culture is still under-explored in Portugal, Khora emerges as an inclusive alternative: functional, premium and versatile pieces, built to withstand the intensity of an event with the quality to be worn every day.",
    "khora.quote": "“More than clothing, we create belonging.”",
    "khora.doTitle": "From zero to finished product, I do it all",
    "khora.d1t": "Suppliers & production",
    "khora.d1": "Sourcing and negotiating with suppliers, quality control and production follow-up.",
    "khora.d2t": "Brand & product",
    "khora.d2": "Positioning, identity and collection development, from After Hours to Echoes.",
    "khora.d3t": "Marketing & community",
    "khora.d3": "Social media, content, photo shoots, influencer marketing, event presence and partnerships across the electronic music scene.",
    "khora.d4t": "E-commerce & operations",
    "khora.d4": "Online store, launches, orders, stock and the day-to-day running of the business.",
    "khora.site": "Visit the store ↗",
    "exp.title": "Experience",
    "exp.0.when": "Jul 2025 - Present",
    "exp.0.role": "Co-founder",
    "exp.0.desc": "Built the brand from scratch with Sara Caldas. Suppliers and production, product development, social media, influencer marketing, events and the online store.",
    "exp.1.when": "Jan 2025 - Jul 2025",
    "exp.1.role": "Marketing and Operations",
    "exp.1.desc": "Social media management, email marketing, event planning, website management, campaign preparation and content creation. On operations: client portfolio management, invoicing and payment control.",
    "exp.2.when": "Mar 2024 - Dec 2024",
    "exp.2.desc": "Social media management, email marketing, event planning, website management and campaign preparation.",
    "exp.3.when": "Jan 2022 - Oct 2023",
    "exp.3.role": "Marketing Assistant",
    "exp.3.desc": "Content review, campaign preparation, email marketing, organic campaign and social media management, competitive analysis and event organisation.",
    "exp.4.when": "Mar 2021 - Jun 2021",
    "exp.4.role": "Marketing Internship",
    "exp.4.desc": "Strategies for the mobile app, loyalty strategies and competitor analysis.",
    "edu.title": "Education",
    "edu.1": "Master in Marketing Management",
    "edu.2": "Degree in Marketing Management",
    "edu.3": "Google AdWords Certificate",
    "edu.4": "Insurance Agent, Broker or Reinsurance Intermediary",
    "edu.4b": "Non-Life and Life lines",
    "skills.title": "Tools",
    "skills.g1": "Marketing, Ads & CRM",
    "skills.g2": "Content & Web",
    "skills.g3": "Productivity",
    "skills.g4": "Insurance",
    "skills.g5": "Languages",
    "skills.portals": "Insurer portals",
    "lang.pt": "Portuguese (native)",
    "lang.en": "English",
    "contact.eyebrow": "Contact",
    "contact.title": "Let's build<br /><em>something together.</em>",
    "contact.loc": "Lisbon, Portugal",
    "foot.top": "Back to top ↑",
  };

  // Snapshot the Portuguese text already in the HTML so we can switch back.
  const PT = {};
  document.querySelectorAll("[data-i18n]").forEach((el) => { PT[el.dataset.i18n] = el.textContent; });
  document.querySelectorAll("[data-i18n-html]").forEach((el) => { PT[el.dataset.i18nHtml] = el.innerHTML; });

  const btn = document.getElementById("lang");
  const apply = (lang) => {
    const dict = lang === "en" ? EN : PT;
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const v = dict[el.dataset.i18n];
      if (v) el.textContent = v;
    });
    document.querySelectorAll("[data-i18n-html]").forEach((el) => {
      const v = dict[el.dataset.i18nHtml];
      if (v) el.innerHTML = v;
    });
    document.documentElement.lang = lang;
    btn.textContent = lang === "en" ? "PT" : "EN";
    try { localStorage.setItem("lang", lang); } catch (_) {}
  };

  let current = "pt";
  try { current = localStorage.getItem("lang") || current; } catch (_) {}
  if (current === "en") apply("en");
  btn.addEventListener("click", () => {
    current = current === "en" ? "pt" : "en";
    apply(current);
  });

  // Sticky nav border
  const nav = document.querySelector(".nav");
  const onScroll = () => nav.classList.toggle("scrolled", window.scrollY > 8);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // Reveal on scroll
  const els = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    els.forEach((el) => io.observe(el));
  } else {
    els.forEach((el) => el.classList.add("in"));
  }

  document.getElementById("year").textContent = new Date().getFullYear();
})();
