from urllib.parse import quote
import os

import streamlit as st
import streamlit.components.v1 as components

from components.helpers import get_base64_image
from components.auth_state import logout_user
from config import BASE_DIR, NAV_ITEMS

_nav_component = components.declare_component(
    "crisp_session_navbar",
    path=os.path.join(os.path.dirname(__file__), "nav_component"),
)

NAV_LOGO = get_base64_image(os.path.join(BASE_DIR, "Logo_nav_transparent.png"))
NAV_DARK_LOGO = get_base64_image(os.path.join(BASE_DIR, "dark_logo_transparent.png"))
HOME_ICON = get_base64_image(os.path.join(BASE_DIR, "house_symbol.png"))


def _match_nav(target):
    if not target or not isinstance(target, str):
        return None
    target_norm = " ".join(target.split()).lower().replace("and", "&")
    for item in NAV_ITEMS:
        if " ".join(item.split()).lower().replace("and", "&") == target_norm:
            return item
    if "module" in target_norm or "risk" in target_norm:
        return next((item for item in NAV_ITEMS if "module" in item.lower() or "risk" in item.lower()), None)
    return None


def _render_reference_navbar(selected_nav="CRISP Overview", dark_mode=False, module_launched=False):
    items = [
        ("CRISP Overview", "CRISP<br>Overview", "home", "top-1"),
        ("Intended Users & Applications", "Intended Users &amp;<br>Applications", "", "top-2"),
        ("Scientific Framework & Methodology", "Scientific Framework &amp;<br>Methodology", "", "top-3"),
        ("Scientific Interpretation & Limitations", "Scientific Interpretation &amp;<br>Limitations", "", "bottom-1"),
        ("An Evolving Initiative", "An Evolving<br>Initiative", "", "bottom-2"),
        ("Developers & Acknowledgements", "Developers &amp;<br>Acknowledgements", "", "bottom-3"),
    ]
    links = []
    for label, display, icon, position in items:
        active = not module_launched and _match_nav(label) == _match_nav(selected_nav)
        active_class = " active" if active else ""
        icon_html = (
            f'<span class="crisp-nav-home"><img src="{HOME_ICON}" alt="" /></span>'
            if icon == "home" and HOME_ICON
            else (f'<span class="crisp-nav-home">⌂</span>' if icon == "home" else "")
        )
        links.append(
            f'<a class="crisp-nav-pill crisp-nav-{position}{active_class}" href="?nav={quote(label, safe="")}" '
            f'aria-label="Open {label}" title="{label}">{icon_html}<span>{display}</span></a>'
        )
    links_html = "".join(links)
    module_active = " active" if selected_nav and ("module" in selected_nav.lower() or "risk" in selected_nav.lower()) else ""
    # Launch in this Streamlit tab and use the dedicated launch route. A nav
    # link can be opened as a separate browser tab, which creates a fresh
    # Streamlit session and shows the disclaimer again.
    modules_href = '?launch=1'
    brand_html = (
        f'<div class="crisp-nav-brand" aria-label="CRISP">'
        f'<img class="crisp-nav-logo crisp-nav-logo-light" src="{NAV_LOGO}" alt="CRISP — Contaminated Site Risk Intelligence and Site Prioritization Engine" />'
        f'<img class="crisp-nav-logo crisp-nav-logo-dark" src="{NAV_DARK_LOGO or NAV_LOGO}" alt="" aria-hidden="true" /></div>'
        if NAV_LOGO
        else '<div class="crisp-nav-brand crisp-nav-brand-fallback">CRISP</div>'
    )
    theme_title = "Switch to light mode" if dark_mode else "Switch to dark mode"
    theme_button = f'<button class="crisp-nav-theme" type="button" aria-pressed="{str(dark_mode).lower()}" aria-label="{theme_title}" title="{theme_title}"><span class="crisp-theme-icon crisp-theme-icon-light" aria-hidden="true">☾</span><span class="crisp-theme-icon crisp-theme-icon-dark" aria-hidden="true">☀</span></button>'
    theme_class = " dark-theme" if dark_mode else ""
    navbar_html = f"""
    <style>
      .crisp-reference-navbar {{
        display:grid; grid-template-columns:minmax(210px,24%) repeat(3,minmax(0,1fr));
        grid-template-rows:repeat(3,minmax(36px,1fr)); column-gap:.8%; row-gap:6px;
        position:relative; z-index:10001; align-items:center; width:100%; max-width:none; height:clamp(154px,9vw,174px);
        margin:0 auto; overflow:visible; box-sizing:border-box; padding:8px 1.4%;
        background:linear-gradient(180deg,#fbfdff 0%,#edf4fb 90%,#d7e7ef 100%);
        border:1px solid #e0e8ef; border-radius:0 0 12px 12px;
        box-shadow:0 3px 12px rgba(27,58,77,.08);
        animation:none;
      }}
      /* The Streamlit HTML element is its own stacking layer. Lift its host too,
         otherwise the next page section paints over the open account menu. */
      div[data-testid="stElementContainer"]:has(.crisp-reference-navbar),
      div[data-testid="stHtml"]:has(.crisp-reference-navbar) {{ position:relative !important; z-index:10000 !important; overflow:visible !important; }}
      @keyframes crisp-nav-enter {{ from {{ opacity:0; }} to {{ opacity:1; }} }}
      @keyframes crisp-nav-active {{ from {{ transform:scale(.96); }} to {{ transform:scale(1); }} }}
      .crisp-reference-navbar .crisp-nav-brand {{
        position:relative; grid-column:1; grid-row:1 / span 3; justify-self:center; align-self:center;
        display:block; width:min(96%,300px); height:clamp(82px,7vw,118px); overflow:visible; border-radius:0;
        background:transparent; box-shadow:none; color:#16416a;
      }}
      .crisp-reference-navbar .crisp-nav-brand img {{ position:absolute; inset:0; display:block; width:100%; max-width:100%; height:100%; object-fit:contain; object-position:center; clip-path:none; mix-blend-mode:normal; transition:opacity .3s ease,transform .25s ease; }}
      .crisp-reference-navbar .crisp-nav-logo-light {{ opacity:1; }}
      .crisp-reference-navbar .crisp-nav-logo-dark {{ opacity:0; }}
      .crisp-reference-navbar.dark-theme .crisp-nav-logo-light {{ opacity:0; }}
      .crisp-reference-navbar.dark-theme .crisp-nav-logo-dark {{ opacity:1; }}
      .crisp-reference-navbar .crisp-nav-brand:hover img {{ transform:scale(1.025); transform-origin:center; }}
      .crisp-reference-navbar .crisp-nav-brand-fallback {{ font-size:clamp(18px,1.5vw,26px); font-weight:850; color:#064a3b; }}
      .crisp-reference-navbar .crisp-nav-pill {{
        justify-self:center; display:flex; align-items:center; justify-content:center; gap:.35em;
        width:94%; height:88%; box-sizing:border-box; padding:0 .25em;
        border-radius:999px; background:linear-gradient(180deg,#fff 0%,#f4f8fc 100%);
        border:1px solid rgba(205,219,231,.45); box-shadow:0 3px 10px rgba(32,62,86,.10);
        color:#182334; text-decoration:none; text-align:center; font-weight:600;
        font-size:clamp(9px,.72vw,13px); line-height:1.08; white-space:normal;
        transition:transform .2s cubic-bezier(.22,1,.36,1);
      }}
      .crisp-reference-navbar .crisp-nav-top-1 {{ grid-column:2; grid-row:1; }}
      .crisp-reference-navbar .crisp-nav-top-2 {{ grid-column:3; grid-row:1; }}
      .crisp-reference-navbar .crisp-nav-top-3 {{ grid-column:4; grid-row:1; }}
      .crisp-reference-navbar .crisp-nav-bottom-1 {{ grid-column:2; grid-row:2; }}
      .crisp-reference-navbar .crisp-nav-bottom-2 {{ grid-column:3; grid-row:2; }}
      .crisp-reference-navbar .crisp-nav-bottom-3 {{ grid-column:4; grid-row:2; }}
      .crisp-reference-navbar .crisp-nav-pill:hover {{ transform:translateY(-2px); box-shadow:0 5px 12px rgba(32,62,86,.16); }}
      .crisp-reference-navbar .crisp-nav-pill.active {{
        background:linear-gradient(180deg,#078356 0%,#006347 100%); color:#fff;
        border-color:#0a7557; box-shadow:0 2px 7px rgba(1,82,57,.25);
      }}
      .crisp-reference-navbar .crisp-nav-home {{ display:inline-flex; align-items:center; justify-content:center; width:1.35em; height:1.35em; overflow:hidden; border-radius:50%; font-size:1.15em; line-height:1; flex:0 0 auto; }}
      .crisp-reference-navbar .crisp-nav-home img {{ display:block; width:100%; height:100%; object-fit:cover; border-radius:50%; }}
      .crisp-reference-navbar .crisp-nav-pill:active,.crisp-reference-navbar .crisp-nav-modules:active {{ transform:scale(.98); }}
      .crisp-reference-navbar .crisp-nav-modules {{
        grid-column:3; grid-row:3; justify-self:center; width:88%; height:78%; min-height:40px; border-radius:999px;
        display:flex; align-items:center; justify-content:center; gap:.5em; box-sizing:border-box; padding:.45em .8em;
        background:linear-gradient(135deg,#167B98 0%,#07556F 100%); border:1px solid #0B6680;
        box-shadow:0 4px 12px rgba(7,85,111,.25); color:#fff; text-decoration:none; text-align:center;
        font-weight:750; font-size:clamp(11px,.9vw,16px); line-height:1.1; transition:transform .2s cubic-bezier(.22,1,.36,1);
      }}
      .crisp-reference-navbar .crisp-nav-modules:hover {{ transform:translateY(-2px); box-shadow:0 6px 15px rgba(7,85,111,.34); }}
      .crisp-reference-navbar .crisp-nav-modules.active {{ outline:2px solid rgba(22,123,152,.24); outline-offset:2px; }}
      .crisp-reference-navbar .crisp-nav-theme {{
        grid-column:1; grid-row:3; justify-self:end; align-self:end; margin:0 5% 4% 0; width:32px; height:32px; position:relative;
        display:flex; align-items:center; justify-content:center; border-radius:50%; cursor:pointer;
        border:1px solid #cfddd8; background:#fff; color:#075b43; font-size:19px; line-height:1;
        box-shadow:0 2px 8px rgba(32,62,86,.12); transition:background .18s ease;
      }}
      .crisp-reference-navbar .crisp-nav-theme:hover {{ background:#eaf5f0; }}
      .crisp-reference-navbar .crisp-theme-icon {{ position:absolute; display:block; transition:opacity .3s ease,transform .3s ease; }}
      .crisp-reference-navbar .crisp-theme-icon-light {{ opacity:1; transform:rotate(0deg); }}
      .crisp-reference-navbar .crisp-theme-icon-dark {{ opacity:0; transform:rotate(-180deg); }}
      .crisp-reference-navbar.dark-theme {{ background:linear-gradient(180deg,#172521 0%,#1d302a 90%,#29443b 100%); border-color:#315148; }}
      .crisp-reference-navbar.dark-theme .crisp-nav-pill {{ background:linear-gradient(180deg,#263a34 0%,#1b2c27 100%); color:#e5efeb; border-color:#3c5a50; }}
      .crisp-reference-navbar.dark-theme .crisp-nav-pill.active {{ background:linear-gradient(180deg,#078356 0%,#006347 100%); color:#fff; }}
      .crisp-reference-navbar.dark-theme .crisp-nav-modules {{ background:linear-gradient(135deg,#167B98 0%,#07556F 100%); color:#fff; }}
      .crisp-reference-navbar.dark-theme .crisp-nav-theme {{ background:#263a34; color:#f6d77a; border-color:#537368; }}
      .crisp-reference-navbar.dark-theme .crisp-theme-icon-light {{ opacity:0; transform:rotate(180deg); }}
      .crisp-reference-navbar.dark-theme .crisp-theme-icon-dark {{ opacity:1; transform:rotate(0deg); }}
      @media(max-width:760px) {{
        .crisp-reference-navbar {{ grid-template-columns:20% repeat(3,minmax(0,1fr)); grid-template-rows:repeat(3,minmax(38px,auto)); height:auto; min-height:132px; gap:4px; padding:6px; }}
        .crisp-reference-navbar .crisp-nav-brand {{ grid-column:1; grid-row:1 / span 2; width:96%; height:100%; overflow:visible; border-radius:0; }}
        .crisp-reference-navbar .crisp-nav-brand img {{ inset:0; width:100%; height:100%; object-fit:contain; object-position:center; clip-path:none; }}
        .crisp-reference-navbar .crisp-nav-pill {{ width:98%; height:90%; font-size:clamp(8px,2vw,11px); }}
        .crisp-reference-navbar .crisp-nav-top-1 {{ grid-column:2; grid-row:1; }} .crisp-reference-navbar .crisp-nav-top-2 {{ grid-column:3; grid-row:1; }} .crisp-reference-navbar .crisp-nav-top-3 {{ grid-column:4; grid-row:1; }}
        .crisp-reference-navbar .crisp-nav-bottom-1 {{ grid-column:2; grid-row:2; }} .crisp-reference-navbar .crisp-nav-bottom-2 {{ grid-column:3; grid-row:2; }} .crisp-reference-navbar .crisp-nav-bottom-3 {{ grid-column:4; grid-row:2; }}
        .crisp-reference-navbar .crisp-nav-modules {{ grid-column:2 / span 3; grid-row:3; width:98%; height:90%; min-height:0; font-size:clamp(10px,2.2vw,13px); }}
        .crisp-reference-navbar .crisp-nav-theme {{ grid-column:1; grid-row:3; justify-self:center; align-self:center; margin:0; width:32px; height:32px; }}
      }}
      @media(prefers-reduced-motion:reduce) {{
        .crisp-reference-navbar,.crisp-reference-navbar .crisp-nav-pill,.crisp-reference-navbar .crisp-nav-modules,.crisp-reference-navbar .crisp-nav-brand img,.crisp-reference-navbar .crisp-theme-icon {{ animation:none !important; transition:none !important; transform:none !important; }}
      }}
    </style>
    <nav class="crisp-reference-navbar{theme_class}" aria-label="CRISP navigation">
      {brand_html}
      {links_html}
      <a class="crisp-nav-modules crisp-nav-launch{module_active}" href="{modules_href}" aria-label="Launch CRISP Software" title="Launch CRISP Software"><span aria-hidden="true">⚗</span><span>Launch CRISP Modules</span></a>
      {theme_button}
    </nav>
    """
    generation = st.session_state.get("nav_component_generation", 0)
    return _nav_component(
        html=navbar_html,
        key=f"crisp_session_navbar_{generation}",
        default=None,
    )


def render_navbar():
    query_params = getattr(st, "query_params", {})
    query_nav = query_params.get("nav")
    query_account = query_params.get("account")
    launch_requested = query_params.get("launch") == "1"
    matched_query_nav = _match_nav(query_nav)
    if matched_query_nav:
        st.session_state.current_nav = matched_query_nav
        st.session_state.top_nav_radio = matched_query_nav
        st.session_state.account_view = None
        if matched_query_nav == "An Evolving Initiative" and not launch_requested:
            st.session_state.software_launched = False

    if launch_requested:
        st.session_state.account_view = None
        st.session_state.software_launched = True
        st.session_state.active_crisp_module = "Module 1"
        st.session_state.current_nav = "An Evolving Initiative"
        st.session_state.top_nav_radio = "An Evolving Initiative"

    if query_account == "logout":
        st.session_state.account_view = "logout"
    elif query_account:
        # Keep profile, settings, help, and administration screens dormant for now.
        st.session_state.account_view = None
    elif st.session_state.get("account_view") not in (None, "logout"):
        st.session_state.account_view = None

    if query_nav and "nav" in query_params:
        del query_params["nav"]
    if launch_requested and "launch" in query_params:
        del query_params["launch"]
    if query_account and "account" in query_params:
        del query_params["account"]

    generation = st.session_state.get("nav_component_generation", 0)
    component_key = f"crisp_session_navbar_{generation}"

    def apply_nav_event(event):
        if not isinstance(event, dict):
            return False
        event_type = event.get("type")
        event_value = event.get("value")
        event_id = event.get("eventId") or f"{event_type}:{event_value}"
        if event_id == st.session_state.get("last_nav_event_id"):
            return False
        st.session_state.last_nav_event_id = event_id
        if event_type == "nav":
            selected_event_nav = _match_nav(event_value)
            if selected_event_nav:
                st.session_state.current_nav = selected_event_nav
                st.session_state.top_nav_radio = selected_event_nav
                st.session_state.account_view = None
                if selected_event_nav == "An Evolving Initiative":
                    # Entering the Initiative tab should show its landing content.
                    # Module launch links use the separate "launch" event/query.
                    st.session_state.software_launched = False
        elif event_type == "launch":
            st.session_state.account_view = None
            st.session_state.software_launched = True
            st.session_state.active_crisp_module = "Module 1"
            st.session_state.current_nav = "An Evolving Initiative"
            st.session_state.top_nav_radio = "An Evolving Initiative"
        elif event_type == "account" and event_value == "logout":
            logout_user()
            return True
        elif event_type == "theme":
            st.session_state.dark_mode = bool(event_value)
            return True
        return False

    # Streamlit stores custom-component values under their widget key before
    # rerunning this script. Apply navigation first so the navbar and page are
    # rendered for the destination in the same run.
    pre_render_event = st.session_state.get(component_key)
    if apply_nav_event(pre_render_event) and isinstance(pre_render_event, dict) and pre_render_event.get("type") in {"theme", "account"}:
        st.rerun()

    selected_nav = _match_nav(st.session_state.get("top_nav_radio"))
    if not selected_nav:
        selected_nav = _match_nav(st.session_state.get("current_nav")) or NAV_ITEMS[0]

    dark_mode = bool(st.session_state.get("dark_mode", False))
    nav_event = _render_reference_navbar(
        selected_nav,
        dark_mode=dark_mode,
        module_launched=st.session_state.get("software_launched", False),
    )
    if isinstance(nav_event, dict):
        event_type = nav_event.get("type")
        if event_type in {"theme", "account"} or apply_nav_event(nav_event):
            # These actions need a fresh render (theme CSS, or the login screen).
            # The stable component key prevents the navbar iframe from remounting.
            st.rerun()

    selected_nav = _match_nav(st.session_state.get("top_nav_radio"))
    if not selected_nav:
        selected_nav = _match_nav(st.session_state.get("current_nav")) or NAV_ITEMS[0]
    st.session_state.current_nav = selected_nav
    return selected_nav
