"""Responsive CRISP Overview page."""

import os

import streamlit as st
from components.helpers import get_base64_image, render_html


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def image_data(filename):
    return get_base64_image(os.path.join(BASE_DIR, filename))


def render():
    dark_mode = bool(st.session_state.get("dark_mode", False))
    hero_image = image_data("bg_crisp_overview.png")
    footer_image = image_data("bg-imge.png")
    crisp_mark = image_data("crisp_mark_transparent.png")
    exposure_image = image_data("Crisp_overview_backup.png")

    features = [
        ("logo-1dark.png" if dark_mode else "logo-1.png", "User-friendly<br>GUI", "Easy to use interface<br>for all users"),
        ("Risk Estimation dark.png" if dark_mode else "Risk Estimation.png", "Risk Estimation", "Quantify potential<br>health risks"),
        ("Site Prioritization dark.png" if dark_mode else "Site Prioritization.png", "Site Prioritization", "Rank sites for<br>focused action"),
        ("pdfdark.png" if dark_mode else "pdf.png", "PDF Report Export", "Generate detailed<br>reports"),
    ]
    feature_html = "".join(
        '<article class="crisp-feature crisp-reveal">'
        + (f'<img src="{image_data(filename)}" alt="{title} icon" />' if filename and image_data(filename) else "")
        + f'<strong>{title}</strong><span>{description}</span></article>'
        for filename, title, description in features
    )
    hero_style = (
        f"background-image:url('{hero_image}');"
        if hero_image
        else "background:linear-gradient(110deg,#d8f0df,#d6edf6);"
    )
    footer_style = f"background-image:url('{footer_image}');" if footer_image else ""
    mark_html = f'<img class="crisp-mark" src="{crisp_mark}" alt="CRISP" />' if crisp_mark else ""
    exposure_html = (
        f'<img src="{exposure_image}" alt="Exposure pathways through air, soil and water to people" />'
        if exposure_image
        else ""
    )

    render_html(f"""
    <style>
      .crisp-v2 {{ width:100%; box-sizing:border-box; padding:0 1.1% 1.3%; color:#133c35; font-family:Inter,'Segoe UI',Arial,sans-serif; {footer_style} background-repeat:no-repeat; background-position:center bottom; background-size:100% auto; }}
      .crisp-v2 * {{ box-sizing:border-box; }}
      .crisp-v2-hero {{ height:clamp(150px,10.8vw,184px); width:calc(100% + 2.2%); margin-left:-1.1%; position:relative; overflow:hidden; display:flex; align-items:center; isolation:isolate; }}
      .crisp-v2-hero-bg {{ position:absolute; inset:0; z-index:-1; {hero_style} background-size:100% 100%;top:-20px ; background-position:center center; }}
      .crisp-v2-hero-network {{ position:absolute; inset:0; z-index:0; pointer-events:none; opacity:.06; transform:translate3d(var(--pointer-x,0),var(--pointer-y,0),0); background-image:radial-gradient(circle at 18% 28%,#075b43 0 2px,transparent 2.5px),radial-gradient(circle at 33% 62%,#075b43 0 2px,transparent 2.5px),radial-gradient(circle at 62% 24%,#075b43 0 2px,transparent 2.5px),radial-gradient(circle at 82% 68%,#075b43 0 2px,transparent 2.5px),linear-gradient(28deg,transparent 31.9%,#075b43 32%,transparent 32.15%),linear-gradient(-20deg,transparent 55.9%,#075b43 56%,transparent 56.15%); background-size:100% 100%; will-change:transform; }}
      .crisp-v2-waves {{ position:absolute; z-index:0; inset:auto 0 0; height:28%; overflow:hidden; pointer-events:none; }}
      .crisp-v2-wave {{ position:absolute; left:-25%; bottom:-35%; width:150%; height:170%; transform-origin:center; will-change:transform; }}
      .crisp-v2-wave svg {{ display:block; width:100%; height:100%; }}
      .crisp-v2-wave-back {{ opacity:.16; animation:crispWaveDrift 16s ease-in-out infinite alternate; }}
      .crisp-v2-wave-front {{ opacity:.2; animation:crispWaveDrift 14s ease-in-out -4s infinite alternate-reverse; }}
      .crisp-v2-brand {{ position:relative; top:-1.2vw; display:flex; align-items:center; margin-left:9.5%; padding-bottom:14px; }}
      .crisp-mark {{ width:clamp(74px,6.4vw,116px); height:clamp(80px,7vw,126px); object-fit:contain; margin-right:2vw; mix-blend-mode:multiply; }}
      .crisp-wordmark {{ color:#043d32; font-size:clamp(64px,6.2vw,106px); font-weight:850; letter-spacing:-.065em; line-height:.95; margin-right:2vw; white-space:nowrap; }}
      .crisp-brand-copy {{ border-left:2px solid #0a4d3d; padding-left:1.2vw; }}
      .crisp-brand-copy h1 {{ color:#073f35 !important; font-size:clamp(18px,1.62vw,29px) !important; font-weight:800 !important; line-height:1.12 !important; margin:0 0 .4vw !important; }}
      .crisp-brand-copy p {{ display:inline-block; color:#17462e !important; background:#bce79f; border-radius:20px; padding:.34vw .9vw; margin:0 !important; font-size:clamp(9px,.72vw,13px) !important; font-weight:700 !important; white-space:nowrap; }}
      .crisp-tagline {{ position:absolute; z-index:1; left:38%; bottom:5%; margin:0; color:#1e463f; font-size:clamp(14px,.92vw,18px); letter-spacing:.04em; white-space:nowrap; }}
      .crisp-features-row {{ display:grid; grid-template-columns:65.1% 23.2%; justify-content:space-between; align-items:start; gap:0; margin-top:1.2vw; position:relative; z-index:1; top:-1.2vw; }}
      .crisp-section-title {{ margin:0 0 .65vw; color:#163d38; font-weight:800; font-size:clamp(15px,1.1vw,20px); line-height:1.2; border-left:3px solid #16845b; padding-left:.8vw; }}
      .crisp-features {{ display:grid; grid-template-columns:repeat(5,minmax(0,1fr)); gap:.65vw; }}
      .crisp-feature {{ min-height:9.1vw; padding:.85vw .45vw; border:1px solid #dceae2; border-radius:16px; background:linear-gradient(145deg,#f6fbf8,#dff1e7); text-align:center; box-shadow:0 2px 8px #174a3914; }}
      .crisp-feature svg,.crisp-feature img {{ width:2.8vw; height:2.8vw; min-width:28px; min-height:28px; max-width:48px; max-height:48px; display:block; object-fit:contain; margin:0 auto .35vw; }}
      .crisp-feature img {{ mix-blend-mode:multiply; }}
      .crisp-feature svg {{ color:#08744d; stroke:currentColor; fill:none; stroke-width:2.2; stroke-linecap:round; stroke-linejoin:round; }}
      .crisp-feature strong {{ display:block; font-size:clamp(10px,.77vw,14px); color:#123d33; margin-bottom:.35vw; line-height:1.12; }}
      .crisp-feature span {{ display:block; color:#334b44; font-size:clamp(9px,.68vw,12px); line-height:1.22; }}
      .crisp-card {{ background:rgba(255,255,255,.96); border:1px solid #d9e8e4; border-radius:18px; box-shadow:0 3px 12px rgba(10,70,51,.11); overflow:hidden; }}
      .crisp-objective {{ min-height:11vw; padding:1.1vw 1.2vw; background:linear-gradient(140deg,#e9f7e5,#d4efd0); }}
      .crisp-features-row > .crisp-objective {{ margin-top:2vw; }}
      .crisp-objective h3 {{ margin:0 0 .6vw !important; color:#173d3d !important; font-size:clamp(15px,1vw,19px) !important; font-weight:800 !important; }}
      .crisp-objective p {{ font-size:clamp(10px,.78vw,14px) !important; line-height:1.25 !important; margin:0 0 .65vw !important; color:#263e35 !important; text-align:justify !important; text-justify:inter-word; }}
      .crisp-link {{ display:inline-flex; align-items:center; color:#fff; border:1px solid #08704c; border-radius:999px; padding:.38vw 1.15vw; font-size:clamp(10px,.76vw,14px); font-weight:700; text-decoration:none; background:#08704c; }}
      .crisp-main {{ display:grid; grid-template-columns:minmax(0,1.58fr) minmax(0,1fr); gap:1.25%; align-items:start; margin-top:0; position:relative; z-index:1; }}
      .crisp-overview {{ min-height:24.4vw; padding:1.25vw 1.5vw .8vw; }}
      .crisp-overview h2 {{ color:#173d3d !important; font-size:clamp(16px,1.25vw,23px) !important; line-height:1.25 !important; margin:0 0 .7vw !important; font-weight:800 !important; text-align:center !important; }}
      .crisp-overview h2:before {{ content:'●'; color:#08704c; margin-right:.65vw; font-size:1.12em; }}
      .crisp-overview p {{ color:#263635 !important; font-size:12px !important; line-height:1.2 !important; text-align:justify !important; text-justify:inter-word; margin:0 0 .62vw !important; }}
      .crisp-outline-link {{ display:inline-flex; color:#075b43; border:1px solid #08704c; border-radius:999px; padding:.38vw 1.15vw; font-size:clamp(10px,.76vw,14px); font-weight:700; text-decoration:none; background:#fff; }}
      .crisp-more summary {{ cursor:pointer; list-style:none; order:2; align-self:flex-start; margin-top:.7vw; }}
      .crisp-more {{ display:flex; flex-direction:column; }}
      .crisp-more .crisp-overview-more {{ order:1; }}
      .crisp-more summary::-webkit-details-marker {{ display:none; }}
      .crisp-more .crisp-less-label {{ display:none; }}
      .crisp-more[open] .crisp-less-label {{ display:inline; }}
      .crisp-more[open] .crisp-more-label {{ display:none; }}
      .crisp-overview-more {{ margin-top:.7vw; padding-top:.2vw; animation:crispFadeUp .35s ease both; }}
      .crisp-overview-more p {{ margin:.55vw 0 !important; }}
      .crisp-exposure {{ min-height:23.2vw; margin-top:0; padding:.6vw .85vw .5vw; display:flex; flex-direction:column; align-items:stretch; }}
      .crisp-exposure h3 {{ background:linear-gradient(90deg,#07543f,#137653); color:#fff; border-radius:999px; text-align:center; padding:.7vw .8vw; margin:0 0 .35vw; font-size:clamp(10px,.9vw,16px); font-weight:800; line-height:1.15; }}
      .crisp-diagram {{ position:relative; flex:1; min-height:0; height:clamp(220px,18.1vw,360px); overflow:visible; display:flex; justify-content:center; align-items:center; }}
      .crisp-diagram img {{ display:block; width:100%; max-width:34vw; height:100%; object-fit:contain; margin:0 auto; }}
      .crisp-source,.crisp-route {{ position:absolute; z-index:2; left:50%; transform:translateX(-50%); display:flex; align-items:center; justify-content:center; text-align:center; border-radius:999px; font-size:clamp(9px,.72vw,13px); font-weight:700; line-height:1.08; box-shadow:0 3px 9px rgba(16,46,36,.2); }}
      .crisp-source {{ top:2%; width:30%; min-height:clamp(30px,2.2vw,42px); padding:.38vw .5vw; color:#173b3b; background:linear-gradient(180deg,#f0f1f1,#d5d9d8); border:1px solid rgba(255,255,255,.75); }}
      .crisp-route {{ top:61%; width:32%; min-height:clamp(26px,1.8vw,36px); padding:.34vw .5vw; color:#194c3a; background:linear-gradient(180deg,#e1f6d9,#bde7ad); border:1px solid #a8d99b; }}
      @keyframes crispHeroRise {{ from {{ opacity:0; transform:translate3d(0,16px,0); }} to {{ opacity:1; transform:translate3d(0,0,0); }} }}
      @keyframes crispWaveDrift {{ from {{ transform:translate3d(-1.5%,0,0); }} to {{ transform:translate3d(1.5%,0,0); }} }}
      @keyframes crispFeatureReveal {{ from {{ opacity:0; transform:translate3d(0,16px,0); }} to {{ opacity:1; transform:translate3d(0,0,0); }} }}
      .crisp-v2-brand {{ animation:crispHeroRise 600ms cubic-bezier(.22,1,.36,1) both; }}
      .crisp-mark {{ animation:crispHeroRise 600ms cubic-bezier(.22,1,.36,1) both; }}
      .crisp-wordmark {{ animation:crispHeroRise 600ms 120ms cubic-bezier(.22,1,.36,1) both; }}
      .crisp-brand-copy h1 {{ animation:crispHeroRise 600ms 240ms cubic-bezier(.22,1,.36,1) both; }}
      .crisp-brand-copy p {{ animation:crispHeroRise 600ms 360ms cubic-bezier(.22,1,.36,1) both; }}
      .crisp-tagline {{ animation:crispHeroRise 600ms 480ms cubic-bezier(.22,1,.36,1) both; }}
      .crisp-main > .crisp-card {{ transition:transform .28s cubic-bezier(.22,1,.36,1), box-shadow .28s ease, border-color .28s ease; }}
      .crisp-main > .crisp-card:hover {{ transform:translateY(-7px) scale(1.012); border-color:#acd4bc; box-shadow:0 12px 26px rgba(10,70,51,.2); }}
      .crisp-source {{ transform:translateX(-50%); }}
      .crisp-route {{ transform:translateX(-50%); }}
      .crisp-feature {{ transition:transform .22s ease, box-shadow .22s ease, border-color .22s ease; }}
      .crisp-v2.motion-ready .crisp-reveal {{ opacity:0; transform:translate3d(0,16px,0); }}
      .crisp-v2.motion-ready .crisp-reveal.is-visible {{ animation:crispFeatureReveal 600ms cubic-bezier(.22,1,.36,1) both; animation-delay:calc(var(--reveal-index, 0) * 100ms); }}
      .crisp-v2.motion-ready .crisp-reveal.is-revealed {{ opacity:1; transform:none; }}
      .crisp-feature:hover {{ transform:translateY(-5px); border-color:#acd4bc; box-shadow:0 10px 22px rgba(10,70,51,.13); }}
      .crisp-feature img,.crisp-feature svg {{ transition:transform .25s ease; }}
      .crisp-feature:hover img,.crisp-feature:hover svg {{ transform:scale(1.08); }}
      .crisp-link,.crisp-outline-link {{ transition:transform .18s ease, box-shadow .18s ease, background-color .18s ease; }}
      .crisp-link:hover,.crisp-outline-link:hover {{ transform:translateY(-2px); box-shadow:0 5px 12px rgba(10,70,51,.16); }}
      @media (prefers-reduced-motion: reduce) {{
        .crisp-v2 *, .crisp-v2 *::before, .crisp-v2 *::after {{ animation:none !important; transition:none !important; }}
        .crisp-v2.motion-ready .crisp-feature {{ opacity:1 !important; transform:none !important; }}
      }}
      @media(max-width:760px) {{
        .crisp-v2-hero {{ height:130px; }} .crisp-v2-brand {{ margin-left:4%; }} .crisp-mark {{ width:54px; height:65px; margin-right:5px; }} .crisp-wordmark {{ font-size:42px; margin-right:8px; }} .crisp-brand-copy {{ padding-left:8px; }} .crisp-brand-copy h1 {{ font-size:12px !important; }} .crisp-brand-copy p {{ font-size:7px !important; white-space:normal; }} .crisp-tagline {{ left:30%; font-size:10px; }}
        .crisp-main,.crisp-features-row {{ grid-template-columns:1fr; gap:10px; }} .crisp-overview,.crisp-exposure {{ min-height:250px; margin-top:0; padding:14px; }} .crisp-overview p {{ font-size:12px !important; }} .crisp-diagram {{ height:210px; }} .crisp-diagram img {{ max-width:100%; }} .crisp-features {{ grid-template-columns:repeat(2,minmax(0,1fr)); }} .crisp-feature {{ min-height:100px; padding:12px; }} .crisp-feature img,.crisp-feature svg {{ width:34px; height:34px; }} .crisp-objective {{ min-height:120px; margin-top:0 !important; padding:14px; }}
      }}
    </style>
    <main class="crisp-v2">
      <section class="crisp-v2-hero"><div class="crisp-v2-hero-bg" aria-hidden="true"></div><div class="crisp-v2-hero-network" aria-hidden="true"></div><div class="crisp-v2-waves" aria-hidden="true"><div class="crisp-v2-wave crisp-v2-wave-back"><svg viewBox="0 0 1600 180" preserveAspectRatio="none"><path d="M0 80 C220 15 410 155 650 90 S1060 25 1280 92 1500 135 1600 65 V180 H0Z" fill="#0b7654"/></svg></div><div class="crisp-v2-wave crisp-v2-wave-front"><svg viewBox="0 0 1600 180" preserveAspectRatio="none"><path d="M0 105 C220 165 420 20 640 90 S1040 150 1260 78 1500 45 1600 105 V180 H0Z" fill="#64b96d"/></svg></div></div><div class="crisp-v2-brand">{mark_html}<div class="crisp-wordmark">CRISP</div><div class="crisp-brand-copy"><h1>Contaminated Site<br>Risk Intelligence and Site Prioritization</h1><p>A Source – Pathway – Receptor based Risk Assessment Tool</p></div></div><p class="crisp-tagline">Assess&nbsp; • &nbsp;Prioritize&nbsp; • &nbsp;Mitigate</p></section>
      <section class="crisp-main">
        <article class="crisp-card crisp-overview crisp-reveal"><h2>CRISP Overview</h2>
          <p>Contamination of environmental matrices (soil, groundwater, surface water and air) caused due to industrial activities, unscientific waste management and disposal, chemical spills and historical poor land-use practices represents a significant environmental concern. Contaminated sites may contain a range of potentially hazardous substances that can pose risks to human health depending on their concentrations, exposure pathways and receptor characteristics.</p>
          <p>In India, the management of contaminated sites has gained increasing regulatory significance following the notification of the <b>Environment Protection (Management of Contaminated Sites) Rules, 2025</b> by the Ministry of Environment, Forest and Climate Change <b>(MoEFCC)</b>. The national inventory reported by the Government of India comprises <b>196 identified sites</b> across 18 States/Union Territory Administrations, including 103 contaminated sites and 93 probable contaminated sites.</p>
          <p><b>However, the existing inventory may not fully represent the actual extent and spatial distribution of environmental contamination across the country. Several contamination hotspots associated with historical industrial activities, legacy hazardous waste disposal, abandoned industrial premises, improper effluent management, chemical spills and other anthropogenic activities may remain unidentified, uninvestigated or undocumented.</b> Furthermore, contamination may occur as isolated hotspots or spatially heterogeneous contaminant plumes across soil, groundwater and surface water environments, making their identification and risk characterisation challenging. This underscores the need for scientifically robust approaches to evaluate contaminant-specific exposure risks, characterise potential human health impacts and establish a rational, risk-based hierarchy for prioritising contaminated sites for further investigation and remediation.</p>
          <details class="crisp-more">
            <summary class="crisp-outline-link"><span class="crisp-more-label">Learn More&nbsp; →</span><span class="crisp-less-label">Show Less&nbsp; ↑</span></summary>
            <div class="crisp-overview-more">
              <p>Assessment and management of contaminated sites require a systematic understanding of contaminant distribution, potential human exposure and associated health risks. Human health risk assessment provides a scientific basis for evaluating the potential adverse health effects arising from exposure to environmental contaminants. Parameters such as <b>Hazard Quotient (HQ)</b>, <b>Hazard Index (HI)</b> and <b>Carcinogenic Risk (CR)</b> are commonly employed to characterise non-carcinogenic and carcinogenic health risks.</p>
              <p>In situations involving multiple contaminated sites, the assessment of individual sites alone may not be sufficient to establish an appropriate order of intervention. A systematic approach is required to compare site-specific risk profiles and identify sites that warrant greater attention for remediation.</p>
              <p><b>CRISP (Contaminated Site Risk Intelligence and Site Prioritization) Engine</b> has been conceptualised as an integrated scientific decision-support tool to address these requirements through quantitative human health risk assessment and risk-based prioritisation of contaminated sites.</p>
            </div>
          </details>
        </article>
        <article class="crisp-card crisp-exposure crisp-reveal"><h3>⚗ &nbsp; ASSESSMENT OF HUMAN EXPOSURE TO<br>ENVIRONMENTAL CHEMICALS</h3><div class="crisp-diagram">{exposure_html}<span class="crisp-source">Chemical<br>Source</span><span class="crisp-route">Route of exposure</span></div></article>
      </section>
      <section class="crisp-features-row" id="crisp-features"><div><h2 class="crisp-section-title">Key Features</h2><div class="crisp-features">{feature_html}</div></div>
        <article class="crisp-card crisp-objective crisp-reveal"><h3>◎ &nbsp; Our Objective</h3><p>To provide a scientific, easy-to-use platform for screening and prioritizing risks at contaminated sites, supporting evidence-based remediation decisions.</p><a class="crisp-link" href="?nav=An%20Evolving%20Initiative&amp;launch=1">Explore Platform&nbsp; →</a></article>
      </section>
      
    </main>
    <script>
      (() => {{
        const page = document.querySelector('.crisp-v2');
        if (!page || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
        page.classList.add('motion-ready');
        const revealGroups = [
          [...page.querySelectorAll('.crisp-main > .crisp-reveal')],
          [...page.querySelectorAll('.crisp-features .crisp-reveal')],
          [...page.querySelectorAll('.crisp-objective.crisp-reveal')]
        ];
        const revealItems = revealGroups.flat();
        revealGroups.forEach((group) => group.forEach((item,index) => item.style.setProperty('--reveal-index', index)));
        if ('IntersectionObserver' in window) {{
          const observer = new IntersectionObserver((entries) => {{
            entries.forEach((entry) => {{
              if (!entry.isIntersecting) return;
              entry.target.classList.add('is-visible');
              entry.target.addEventListener('animationend', () => {{
                entry.target.classList.remove('is-visible');
                entry.target.classList.add('is-revealed');
              }}, {{ once:true }});
              observer.unobserve(entry.target);
            }});
          }}, {{ threshold:0.16, rootMargin:'0px 0px -4% 0px' }});
          revealItems.forEach((item) => observer.observe(item));
        }} else {{
          revealItems.forEach((item) => item.classList.add('is-revealed'));
        }}
        const network = page.querySelector('.crisp-v2-hero-network');
        const hero = page.querySelector('.crisp-v2-hero');
        let frame = 0;
        hero?.addEventListener('pointermove', (event) => {{
          if (frame) return;
          frame = requestAnimationFrame(() => {{
            const bounds = hero.getBoundingClientRect();
            const x = ((event.clientX - bounds.left) / bounds.width - .5) * 8;
            const y = ((event.clientY - bounds.top) / bounds.height - .5) * 6;
            network?.style.setProperty('--pointer-x', `${{x.toFixed(1)}}px`);
            network?.style.setProperty('--pointer-y', `${{y.toFixed(1)}}px`);
            frame = 0;
          }});
        }}, {{ passive:true }});
        hero?.addEventListener('pointerleave', () => {{
          network?.style.setProperty('--pointer-x','0px');
          network?.style.setProperty('--pointer-y','0px');
        }}, {{ passive:true }});
      }})();
    </script>
    """, unsafe_allow_javascript=True)
