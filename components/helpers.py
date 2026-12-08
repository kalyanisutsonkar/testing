import base64
import json
import os
import re
import numpy as np
import streamlit as st

def get_base64_image(image_path):
    if not image_path:
        return None
    target_path = None
    if os.path.exists(image_path) and os.path.isfile(image_path):
        target_path = image_path
    else:
        for ext in [".png", ".jpg", ".jpeg", ".webp"]:
            cand = image_path + ext
            if os.path.exists(cand) and os.path.isfile(cand):
                target_path = cand
                break
    if target_path:
        try:
            with open(target_path, "rb") as f:
                raw_bytes = f.read()
                data = base64.b64encode(raw_bytes).decode()
                if raw_bytes.startswith(b'\x89PNG'):
                    mime = "image/png"
                elif raw_bytes.startswith(b'\xff\xd8'):
                    mime = "image/jpeg"
                elif raw_bytes.startswith(b'RIFF') and b'WEBP' in raw_bytes[:16]:
                    mime = "image/webp"
                else:
                    mime = "image/png" if target_path.lower().endswith(".png") else "image/jpeg"
                return f"data:{mime};base64,{data}"
        except Exception:
            return None
    return None

def render_html(html_str, unsafe_allow_javascript=False):
    clean_lines = [line.strip() for line in html_str.splitlines() if line.strip()]
    clean_html = "\n".join(clean_lines)
    if hasattr(st, "html"):
        if unsafe_allow_javascript:
            try:
                st.html(clean_html, unsafe_allow_javascript=True)
            except TypeError:
                # Keep compatibility with Streamlit versions whose st.html API
                # predates the explicit JavaScript option.
                st.html(clean_html)
        else:
            st.html(clean_html)
    else:
        st.markdown(clean_html, unsafe_allow_html=True)


def render_page_reveals(page_key, selectors):
    """Reveal page cards once on route changes, without replaying on widget reruns."""
    if not selectors:
        return
    render_html(f"""
    <style>
      @keyframes crispPageReveal {{ from {{ opacity:0; transform:translate3d(0,16px,0); }} to {{ opacity:1; transform:translate3d(0,0,0); }} }}
      .crisp-scroll-pending.is-visible {{ animation:crispPageReveal 600ms cubic-bezier(.22,1,.36,1) both !important; animation-delay:calc(var(--crisp-reveal-index, 0) * 90ms) !important; }}
      @media(prefers-reduced-motion:reduce) {{ .crisp-scroll-pending {{ opacity:1 !important; transform:none !important; animation:none !important; }} }}
    </style>
    <script>
      (() => {{
        if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
        const routeKey = {json.dumps(str(page_key))};
        let previousRoute = window.__crispMotionRoute;
        try {{ previousRoute = sessionStorage.getItem('crisp-motion-route') || previousRoute; }} catch (_) {{}}
        if (previousRoute === routeKey) return;
        window.__crispMotionRoute = routeKey;
        try {{ sessionStorage.setItem('crisp-motion-route', routeKey); }} catch (_) {{}}

        const selectors = {json.dumps(list(selectors))};
        const items = [];
        selectors.forEach((selector) => items.push(...document.querySelectorAll(selector)));
        if (!items.length) return;
        const observer = new IntersectionObserver((entries) => {{
          entries.forEach((entry) => {{
            if (!entry.isIntersecting) return;
            const item = entry.target;
            item.classList.add('is-visible');
            item.addEventListener('animationend', () => item.classList.remove('crisp-scroll-pending', 'is-visible'), {{once:true}});
            observer.unobserve(item);
          }});
        }}, {{threshold:0.08, rootMargin:'0px 0px -3% 0px'}});
        items.forEach((item, index) => {{
          item.style.setProperty('--crisp-reveal-index', Math.min(index, 5));
          item.classList.add('crisp-scroll-pending');
          observer.observe(item);
        }});
      }})();
    </script>
    """, unsafe_allow_javascript=True)

def format_plain_friendly(val):
    if val == 0:
        return "0.00"
    if val >= 0.001 and val < 10000:
        return f"{val:.4f}"
    exponent = int(np.floor(np.log10(abs(val))))
    coeff = val / (10**exponent)
    return f"{coeff:.2f} × 10^{exponent}"
