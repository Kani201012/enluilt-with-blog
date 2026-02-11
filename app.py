import streamlit as st
import zipfile
import io
import json
import datetime
import re

# --- 1. APP CONFIGURATION ---
st.set_page_config(
    page_title="Titan v31.0 | Blog Engine Edition", 
    layout="wide", 
    page_icon="⚡",
    initial_sidebar_state="expanded"
)

# --- 2. ADVANCED UI SYSTEM ---
st.markdown("""
    <style>
    /* UI Reset & Variables */
    :root { --primary: #0f172a; --accent: #ef4444; }
    .stApp { background-color: #f8fafc; color: #1e293b; font-family: 'Inter', sans-serif; }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] { background-color: #ffffff; border-right: 1px solid #e2e8f0; }
    [data-testid="stSidebar"] h1 { 
        background: linear-gradient(90deg, #0f172a, #ef4444);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 900 !important;
        font-size: 1.8rem !important;
    }
    
    /* Modern Inputs */
    .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] {
        background-color: #ffffff !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px !important;
        color: #0f172a !important;
        transition: all 0.2s ease;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #3b82f6 !important;
        box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.1) !important;
    }
    
    /* Action Buttons */
    .stButton>button {
        width: 100%; border-radius: 8px; height: 3.5rem;
        background: linear-gradient(135deg, #0f172a 0%, #334155 100%);
        color: white; font-weight: 800; border: none;
        box-shadow: 0 4px 15px rgba(15, 23, 42, 0.3);
        text-transform: uppercase; letter-spacing: 1px;
        transition: transform 0.2s;
    }
    .stButton>button:hover { transform: translateY(-2px); }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SIDEBAR: THE CONTROL CENTER ---
with st.sidebar:
    st.title("Titan Architect")
    st.caption("v31.0 | Blog Engine Added")
    st.divider()
    
    # 3.1 VISUAL DNA
    with st.expander("🎨 Visual DNA", expanded=True):
        theme_mode = st.selectbox("Base Theme", [
            "Clean Corporate (Light)", 
            "Midnight SaaS (Dark)", 
            "Glassmorphism (Blur)",
            "Cyberpunk Neon",
            "Luxury Gold",
            "Forest Eco",
            "Ocean Breeze",
            "Stark Minimalist"
        ])
        c1, c2 = st.columns(2)
        p_color = c1.color_picker("Primary Brand", "#0F172A") 
        s_color = c2.color_picker("Action (CTA)", "#EF4444") 
        
        st.markdown("**Typography**")
        h_font = st.selectbox("Headings", ["Montserrat", "Space Grotesk", "Playfair Display", "Oswald", "Clash Display"])
        b_font = st.selectbox("Body Text", ["Inter", "Open Sans", "Roboto", "Satoshi", "Lora"])
        
        st.markdown("**UI Physics**")
        border_rad = st.select_slider("Corner Roundness", ["0px", "4px", "12px", "24px", "40px"], value="12px")
        anim_type = st.selectbox("Animation Style", ["Fade Up", "Zoom In", "Slide Right", "None"])

    # 3.2 MODULE MANAGER
    with st.expander("🧩 Section Manager", expanded=False):
        st.caption("Toggle sections to include:")
        show_hero = st.checkbox("Hero Carousel", value=True)
        show_stats = st.checkbox("Trust Stats/Logos", value=True)
        show_features = st.checkbox("Feature Grid", value=True)
        show_pricing = st.checkbox("Pricing Table", value=True)
        show_inventory = st.checkbox("Portfolio/Inventory", value=True)
        show_blog = st.checkbox("Blog / News Engine", value=True)  # NEW
        show_gallery = st.checkbox("About Section", value=True)
        show_testimonials = st.checkbox("Testimonials", value=True)
        show_faq = st.checkbox("F.A.Q.", value=True)
        show_cta = st.checkbox("Final Call to Action", value=True)

    # 3.3 TECHNICAL
    with st.expander("⚙️ SEO & Analytics", expanded=False):
        st.markdown("**Targeting**")
        seo_area = st.text_input("Service Area", "Global / Online")
        seo_kw = st.text_area("SEO Keywords", "web design, no monthly fees, one time payment website")
        
        st.markdown("**Verification**")
        gsc_tag = st.text_input("Google Verification ID")
        ga_tag = st.text_input("Google Analytics ID")
        og_image = st.text_input("Social Share Image URL")

# --- 4. MAIN WORKSPACE ---
st.title("🏗️ StopWebRent Site Builder")

tabs = st.tabs(["1. Identity", "2. Content Blocks", "3. Pricing", "4. Inventory", "5. Blog Engine", "6. Legal & Footer"])

with tabs[0]:
    c1, c2 = st.columns(2)
    with c1:
        biz_name = st.text_input("Business Name", "StopWebRent.com")
        biz_tagline = st.text_input("Tagline", "Stop Renting. Start Owning.")
        biz_phone = st.text_input("Phone", "966572562151")
        biz_email = st.text_input("Email (For Forms)", "hello@kaydiemscriptlab.com")
    with c2:
        prod_url = st.text_input("Website URL", "https://www.stopwebrent.com")
        biz_addr = st.text_area("Address", "Kaydiem Script Lab\nKanishka’s House, Garia Station Rd\nKolkata, West Bengal 700084, India", height=100)
        map_iframe = st.text_area("Google Map Embed Code", placeholder='<iframe src="..."></iframe>', height=100)
        seo_d = st.text_area("Meta Description", "Stop paying monthly fees for Wix or Shopify. The Titan Engine builds ultra-fast (0.1s) websites.", height=100)
        logo_url = st.text_input("Logo URL (PNG/SVG)")
        
    st.subheader("Social Links")
    sc1, sc2, sc3 = st.columns(3)
    fb_link = sc1.text_input("Facebook URL")
    ig_link = sc2.text_input("Instagram URL")
    x_link = sc3.text_input("X (Twitter) URL")
    sc4, sc5, sc6 = st.columns(3)
    li_link = sc4.text_input("LinkedIn URL")
    yt_link = sc5.text_input("YouTube URL")
    wa_num = sc6.text_input("WhatsApp Number (No +)", "966572562151")

with tabs[1]:
    st.subheader("Hero Carousel")
    hero_h = st.text_input("Hero Headline", "Stop Paying Rent for Your Website.")
    hero_sub = st.text_input("Hero Subtext", "The Titan Engine is the world’s first 0.1s website architecture that runs on $0 monthly fees.")
    
    hc1, hc2, hc3 = st.columns(3)
    hero_img_1 = hc1.text_input("Slide 1 Image", "https://images.unsplash.com/photo-1460925895917-afdab827c52f?q=80&w=1600")
    hero_img_2 = hc2.text_input("Slide 2 Image", "https://images.unsplash.com/photo-1551288049-bebda4e38f71?q=80&w=1600")
    hero_img_3 = hc3.text_input("Slide 3 Image", "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?q=80&w=1600")
    
    st.subheader("Trust Stats Data")
    col_s1, col_s2, col_s3 = st.columns(3)
    stat_1 = col_s1.text_input("Stat 1", "0.1s")
    label_1 = col_s1.text_input("Label 1", "Load Speed")
    stat_2 = col_s2.text_input("Stat 2", "$0")
    label_2 = col_s2.text_input("Label 2", "Monthly Fees")
    stat_3 = col_s3.text_input("Stat 3", "100%")
    label_3 = col_s3.text_input("Label 3", "Ownership")

    st.subheader("The 4 Pillars (Feature Grid)")
    f_title = st.text_input("Features Title", "The Titan Value Pillars")
    feat_data = st.text_area("Features List", 
                             "bolt | The Performance Pillar | **0.1s High-Velocity Loading**. While traditional sites take 3–5s, Titan loads instantly.\nwallet | The Economic Pillar | **$0 Monthly Fees**. We eliminated hosting subscriptions. You pay once and own the raw source code forever.\ntable | The Functional Pillar | **Google Sheets CMS**. Update prices and photos directly from a simple spreadsheet.\nshield | The Authority Pillar | **Unhackable Security**. Zero-DB Architecture means no entry point for hackers.",
                             height=150)
    
    st.subheader("About Content")
    about_h = st.text_input("About Title", "Control Your Empire from a Spreadsheet")
    about_img = st.text_input("About Side Image", "https://images.unsplash.com/photo-1543286386-713df548e9cc?q=80&w=1600")
    c_a1, c_a2 = st.columns(2)
    about_short = c_a1.text_area("Home Page Summary", "No WordPress dashboard. No plugins to update. Just open your private Google Sheet.", height=200)
    about_long = c_a2.text_area("Full About Page Content", "The Titan Philosophy: Ownership. At StopWebRent.com, we believe you should own your digital home, not rent it.", height=200)

with tabs[2]:
    st.subheader("💰 Pricing Comparison")
    col_p1, col_p2, col_p3 = st.columns(3)
    titan_price = col_p1.text_input("Titan Setup Price", "$199")
    titan_mo = col_p1.text_input("Titan Monthly", "$0")
    wix_name = col_p2.text_input("Competitor Name", "Wix (Core Plan)")
    wix_mo = col_p2.text_input("Competitor Monthly", "$29/mo")
    save_val = col_p3.text_input("5-Year Savings Calculation", "$1,466")

with tabs[3]:
    st.subheader("Portfolio & Templates")
    sheet_url = st.text_input("Inventory CSV Link", placeholder="https://docs.google.com/spreadsheets/d/e/.../pub?output=csv")
    custom_feat = st.text_input("Default Product Image", "https://images.unsplash.com/photo-1460925895917-afdab827c52f?q=80&w=800")
    st.caption("Required Columns: Name, Price, Description, ImageURL")

# --- NEW TAB: BLOG ENGINE ---
with tabs[4]:
    st.subheader("📰 Titan Blog Engine")
    st.info("Connect a Google Sheet to power your blog. Zero database required.")
    
    blog_sheet_url = st.text_input("Blog CSV Link", placeholder="https://docs.google.com/spreadsheets/d/e/.../pub?output=csv", help="Publish your sheet as CSV")
    
    st.markdown("""
    **Required CSV Columns:**
    1. `Slug` (e.g., my-first-post)
    2. `Title` (e.g., Why we are the best)
    3. `Date` (e.g., Oct 20, 2026)
    4. `Category` (e.g., Tech)
    5. `Summary` (Short intro for the grid)
    6. `ImageURL` (Main featured image)
    7. `Content` (Full text. Supports **Bold** and * Bullets)
    """)
    
    blog_hero_title = st.text_input("Blog Page Title", "Latest Insights")
    blog_hero_sub = st.text_input("Blog Page Subtext", "Thoughts on technology, business, and freedom.")

with tabs[5]:
    st.subheader("Trust & Legal")
    testi_data = st.text_area("Testimonials", "Rajesh Gupta | I was paying Wix $35/month. Titan stopped the bleeding.\nSarah Jenkins | Updating my menu is so easy now.", height=100)
    faq_data = st.text_area("FAQ Data", "Do I really pay $0? ? Yes. We use Static Site Architecture.\nIs it secure? ? It is safer than WordPress.", height=100)
    l1, l2 = st.columns(2)
    priv_txt = l1.text_area("Privacy Policy", "We collect minimum data.", height=200)
    term_txt = l2.text_area("Terms of Service", "You own the code.", height=200)

# --- 5. COMPILER ENGINE ---

def format_text(text):
    """Python-side Text Formatter"""
    if not text: return ""
    processed_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    lines = processed_text.split('\n')
    html_out = ""
    in_list = False
    for line in lines:
        clean_line = line.strip()
        if not clean_line: continue
        if clean_line.startswith("* "):
            if not in_list:
                html_out += '<ul style="margin-bottom:1rem; padding-left:1.5rem;">'
                in_list = True
            content = clean_line[2:] 
            html_out += f'<li style="margin-bottom:0.5rem; opacity:0.9; color:inherit;">{content}</li>'
        elif clean_line.startswith("<strong>") and clean_line.endswith("</strong>"):
            if in_list: 
                html_out += "</ul>"
                in_list = False
            header_text = clean_line.replace("<strong>", "").replace("</strong>", "")
            html_out += f"<h3 style='margin-top:1.5rem; margin-bottom:0.5rem; color:var(--p); font-size:1.25rem;'>{header_text}</h3>"
        else:
            if in_list: 
                html_out += "</ul>"
                in_list = False
            html_out += f"<p style='margin-bottom:1rem; opacity:0.9; color:inherit;'>{clean_line}</p>"
    if in_list: html_out += "</ul>"
    return html_out

def gen_schema():
    schema = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": biz_name,
        "image": logo_url or hero_img_1,
        "telephone": biz_phone,
        "email": biz_email,
        "areaServed": seo_area,
        "url": prod_url
    }
    return f'<script type="application/ld+json">{json.dumps(schema)}</script>'

def get_theme_css():
    # ... (Keeping existing CSS logic, abbreviating for brevity as it's same as before) ...
    # Base Defaults
    bg_color = "#ffffff"
    text_color = "#0f172a"
    card_bg = "#ffffff"
    glass_nav = "rgba(255, 255, 255, 0.95)"
    
    if "Midnight" in theme_mode:
        bg_color, text_color, card_bg, glass_nav = "#0f172a", "#f8fafc", "#1e293b", "rgba(15, 23, 42, 0.9)"
    elif "Cyberpunk" in theme_mode:
        bg_color, text_color, card_bg, glass_nav = "#050505", "#00ff9d", "#111", "rgba(0,0,0,0.8)"
    elif "Luxury" in theme_mode:
        bg_color, text_color, card_bg, glass_nav = "#1c1c1c", "#D4AF37", "#2a2a2a", "rgba(28,28,28,0.95)"
    elif "Forest" in theme_mode:
        bg_color, text_color, card_bg, glass_nav = "#f1f8e9", "#1b5e20", "#ffffff", "rgba(241,248,233,0.9)"
    elif "Ocean" in theme_mode:
        bg_color, text_color, card_bg, glass_nav = "#e0f7fa", "#006064", "#ffffff", "rgba(224,247,250,0.9)"
    elif "Stark" in theme_mode:
        bg_color, text_color, card_bg, glass_nav = "#ffffff", "#000000", "#ffffff", "rgba(255,255,255,1)"

    anim_css = ""
    if anim_type == "Fade Up":
        anim_css = ".reveal { opacity: 0; transform: translateY(30px); transition: all 0.8s ease-out; } .reveal.active { opacity: 1; transform: translateY(0); }"
    elif anim_type == "Zoom In":
        anim_css = ".reveal { opacity: 0; transform: scale(0.95); transition: all 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275); } .reveal.active { opacity: 1; transform: scale(1); }"
    
    hero_css = """
    .hero { position: relative; min-height: 90vh; overflow: hidden; display: flex; align-items: center; justify-content: center; text-align: center; color: white; padding-top: 80px; background-color: var(--p); }
    .carousel-slide { position: absolute; top: 0; left: 0; width: 100%; height: 100%; background-size: cover; background-position: center; opacity: 0; transition: opacity 1.5s ease-in-out; z-index: 0; }
    .carousel-slide.active { opacity: 1; }
    .hero-overlay { background: rgba(0,0,0,0.5); position: absolute; top: 0; left: 0; width: 100%; height: 100%; z-index: 1; }
    .hero-content { z-index: 2; position: relative; animation: slideUp 1s ease-out; }
    @keyframes slideUp { from { opacity:0; transform: translateY(30px); } to { opacity:1; transform: translateY(0); } }
    """

    return f"""
    :root {{
        --p: {p_color}; --s: {s_color}; --bg: {bg_color}; --txt: {text_color}; --card: {card_bg};
        --radius: {border_rad}; --nav: {glass_nav};
        --h-font: '{h_font}', sans-serif; --b-font: '{b_font}', sans-serif;
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{ background-color: var(--bg); color: var(--txt); font-family: var(--b-font); margin: 0; line-height: 1.6; overflow-x: hidden; }}
    
    p, h1, h2, h3, h4, h5, h6, span, li, div {{ color: inherit; }}
    .legal-text {{ color: var(--txt) !important; }}
    
    h1, h2, h3, h4 {{ font-family: var(--h-font); color: var(--p); line-height: 1.1; margin-bottom: 1rem; }}
    strong {{ color: var(--p); font-weight: 800; }}
    
    input, textarea, select {{ width: 100%; padding: 0.8rem; margin-bottom: 1rem; border: 1px solid #ccc; border-radius: 6px; font-family: inherit; }}
    label {{ color: var(--txt); font-weight: bold; margin-bottom: 0.5rem; display: block; }}

    .container {{ max-width: 1280px; margin: 0 auto; padding: 0 20px; }}
    .btn {{ display: inline-block; padding: 1rem 2.5rem; border-radius: var(--radius); font-weight: 700; text-decoration: none; transition: 0.3s; text-transform: uppercase; letter-spacing: 0.5px; cursor: pointer; border: none; text-align: center; }}
    .btn-primary {{ background: var(--p); color: white !important; }}
    .btn-accent {{ background: var(--s); color: white !important; box-shadow: 0 10px 25px -5px var(--s); }}
    .btn:hover {{ transform: translateY(-3px); filter: brightness(1.15); }}
    
    /* Nav */
    nav {{ position: fixed; top: 0; width: 100%; z-index: 1000; background: var(--nav); backdrop-filter: blur(12px); border-bottom: 1px solid rgba(100,100,100,0.1); padding: 1rem 0; }}
    .nav-flex {{ display: flex; justify-content: space-between; align-items: center; }}
    .nav-links {{ display: flex; align-items: center; }}
    .nav-links a {{ margin-left: 2rem; text-decoration: none; font-weight: 600; color: var(--txt); font-size: 0.9rem; opacity: 0.8; transition:0.2s; }}
    .nav-links a:hover {{ opacity: 1; color: var(--s); }}
    .mobile-menu {{ display: none; font-size: 1.5rem; cursor: pointer; }}
    
    {hero_css}
    .hero h1 {{ color: white; font-size: clamp(2.5rem, 8vw, 5rem); margin-bottom: 1.5rem; }}
    .hero p {{ color: rgba(255,255,255,0.9); font-size: clamp(1.1rem, 2vw, 1.5rem); max-width: 700px; margin: 0 auto 2.5rem auto; }}
    
    section {{ padding: 5rem 0; }}
    .section-head {{ text-align: center; margin-bottom: 4rem; }}
    .section-head h2 {{ font-size: 2.5rem; }}
    
    .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 2rem; }}
    .about-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 4rem; align-items: center; }}
    .contact-grid {{ display: grid; grid-template-columns: 1fr 2fr; gap: 3rem; }}
    
    .card {{ background: var(--card); padding: 2rem; border-radius: var(--radius); border: 1px solid rgba(100,100,100,0.1); transition: 0.3s; height: 100%; display: flex; flex-direction: column; }}
    .card:hover {{ transform: translateY(-5px); box-shadow: 0 20px 40px -10px rgba(0,0,0,0.1); border-color: var(--s); }}
    .prod-img {{ width: 100%; height: 250px; object-fit: cover; border-radius: calc(var(--radius) - 4px); margin-bottom: 1.5rem; background: #f1f5f9; }}
    
    .pricing-table {{ width: 100%; border-collapse: collapse; min-width: 600px; }}
    .pricing-table th {{ background: var(--p); color: white; padding: 1.5rem; text-align: left; }}
    .pricing-table td {{ padding: 1.5rem; border-bottom: 1px solid rgba(100,100,100,0.1); }}

    details {{ background: var(--card); border: 1px solid rgba(100,100,100,0.1); border-radius: 8px; margin-bottom: 1rem; padding: 1rem; cursor: pointer; }}
    
    footer {{ background: var(--p); color: white; padding: 4rem 0; margin-top: auto; }}
    .footer-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 3rem; }}
    .footer a {{ color: rgba(255,255,255,0.8); text-decoration: none; display: block; margin-bottom: 0.5rem; }}
    .social-icon {{ width: 24px; height: 24px; fill: rgba(255,255,255,0.7); }}

    /* BLOG STYLES */
    .blog-badge { background: var(--s); color: white; padding: 0.3rem 0.8rem; border-radius: 50px; font-size: 0.75rem; text-transform: uppercase; font-weight: bold; width: fit-content; margin-bottom: 1rem; }
    .article-content ul { padding-left: 1.5rem; margin-bottom: 1.5rem; }
    .article-content li { margin-bottom: 0.5rem; }
    .article-content p { margin-bottom: 1.5rem; font-size: 1.1rem; opacity: 0.9; }

    {anim_css}
    
    @media (max-width: 768px) {{
        .nav-links {{ 
            position: fixed; top: 70px; left: -100%; width: 100%; height: calc(100vh - 70px); 
            background: var(--bg); flex-direction: column; padding: 2rem; transition: 0.3s; 
            align-items: flex-start; justify-content: flex-start; border-top: 1px solid rgba(0,0,0,0.1);
        }}
        .nav-links.active {{ left: 0; }}
        .nav-links a {{ margin-left: 0; margin-bottom: 1.5rem; font-size: 1.1rem; }}
        .mobile-menu {{ display: block; }}
        .hero {{ min-height: 70vh; }}
        .about-grid, .contact-grid {{ grid-template-columns: 1fr; gap: 2rem; }}
        .pricing-wrapper {{ overflow-x: auto; }}
    }}
    """

def gen_nav():
    logo_display = f'<img src="{logo_url}" height="40" alt="{biz_name} Logo">' if logo_url else f'<span style="font-weight:900; font-size:1.5rem; color:var(--p)">{biz_name}</span>'
    blog_link = '<a href="blog.html" onclick="document.querySelector(\'.nav-links\').classList.remove(\'active\')">Blog</a>' if show_blog else ''
    
    return f"""
    <nav><div class="container nav-flex">
        <a href="index.html" style="text-decoration:none">{logo_display}</a>
        <div class="mobile-menu" onclick="document.querySelector('.nav-links').classList.toggle('active')">☰</div>
        <div class="nav-links">
            <a href="index.html" onclick="document.querySelector('.nav-links').classList.remove('active')">Home</a>
            {'<a href="index.html#features" onclick="document.querySelector(\'.nav-links\').classList.remove(\'active\')">Features</a>' if show_features else ''}
            {'<a href="index.html#inventory" onclick="document.querySelector(\'.nav-links\').classList.remove(\'active\')">Portfolio</a>' if show_inventory else ''}
            {blog_link}
            <a href="about.html" onclick="document.querySelector('.nav-links').classList.remove('active')">About</a>
            <a href="contact.html" onclick="document.querySelector('.nav-links').classList.remove('active')">Contact</a>
            <a href="tel:{biz_phone}" class="btn-accent" style="padding:0.6rem 1.5rem; margin-left:1.5rem; margin-bottom:0; border-radius:50px; color:white !important;">Call Now</a>
        </div>
    </div></nav>
    """

def gen_hero():
    return f"""
    <section class="hero">
        <div class="hero-overlay"></div>
        <div class="carousel-slide active" style="background-image: url('{hero_img_1}')"></div>
        <div class="carousel-slide" style="background-image: url('{hero_img_2}')"></div>
        <div class="carousel-slide" style="background-image: url('{hero_img_3}')"></div>
        <div class="container hero-content">
            <h1>{hero_h}</h1>
            <p>{hero_sub}</p>
            <div style="display:flex; gap:1rem; justify-content:center; flex-wrap:wrap;">
                <a href="#inventory" class="btn btn-accent">Explore Now</a>
                <a href="contact.html" class="btn" style="background:rgba(255,255,255,0.2); backdrop-filter:blur(10px); color:white;">Contact Us</a>
            </div>
        </div>
    </section>
    <script>
        let slides = document.querySelectorAll('.carousel-slide');
        let currentSlide = 0;
        setInterval(() => {{
            slides[currentSlide].classList.remove('active');
            currentSlide = (currentSlide + 1) % slides.length;
            slides[currentSlide].classList.add('active');
        }}, 4000);
    </script>
    """

# Simple icon helper (same as before, abbreviated for brevity)
def get_simple_icon(name):
    name = name.lower()
    if "bolt" in name: return '<svg viewBox="0 0 24 24" width="32" height="32" fill="currentColor"><path d="M11 21h-1l1-7H7.5c-.58 0-.57-.32-.38-.66.19-.34.05-.08.07-.12C8.48 10.94 10.42 7.54 13 3h1l-1 7h3.5c.49 0 .56.33.47.51l-.07.15C12.96 17.55 11 21 11 21z"/></svg>'
    if "wallet" in name: return '<svg viewBox="0 0 24 24" width="32" height="32" fill="currentColor"><path d="M21 18v1c0 1.1-.9 2-2 2H5c-1.11 0-2-.9-2-2V5c0-1.1.89-2 2-2h14c1.1 0 2 .9 2 2v1h-9c-1.11 0-2 .9-2 2v8c0 1.1.89 2 2 2h9zm-9-2h10V8H12v8zm4-2.5c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5z"/></svg>'
    if "table" in name: return '<svg viewBox="0 0 24 24" width="32" height="32" fill="currentColor"><path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zM5 19V5h14v14H5zm2-2h10v-2H7v2zm0-4h10v-2H7v2zm0-4h10V7H7v2z"/></svg>'
    if "shield" in name: return '<svg viewBox="0 0 24 24" width="32" height="32" fill="currentColor"><path d="M12 1L3 5v6c0 5.55 3.84 10.74 9 12 5.16-1.26 9-6.45 9-12V5l-9-4zm0 10.99h7c-.53 4.12-3.28 7.79-7 8.94V12H5V6.3l7-3.11v8.8z"/></svg>'
    return '<svg viewBox="0 0 24 24" width="32" height="32" fill="currentColor"><circle cx="12" cy="12" r="10"/></svg>'

def gen_features():
    cards = ""
    for line in [x for x in feat_data.split('\n') if x.strip()]:
        parts = line.split('|')
        if len(parts) >= 3:
            cards += f"""<div class="card reveal"><div style="color:var(--s); margin-bottom:1rem;">{get_simple_icon(parts[0])}</div><h3 style="color:var(--p); font-size:1.2rem; text-transform:uppercase;">{parts[1].strip()}</h3><div style="opacity:0.9; color:var(--txt); font-size:0.95rem;">{format_text(parts[2].strip())}</div></div>"""
    return f"""<section id="features"><div class="container"><div class="section-head reveal"><h2>{f_title}</h2></div><div class="grid-3">{cards}</div></div></section>"""

def gen_stats():
    return f"""<div style="background:var(--p); color:white; padding:3rem 0; text-align:center;"><div class="container grid-3"><div class="reveal"><h3>{stat_1}</h3><p>{label_1}</p></div><div class="reveal"><h3>{stat_2}</h3><p>{label_2}</p></div><div class="reveal"><h3>{stat_3}</h3><p>{label_3}</p></div></div></div>"""

def gen_pricing_table():
    if not show_pricing: return ""
    return f"""<section id="pricing"><div class="container"><div class="section-head reveal"><h2>Pricing</h2></div><div class="pricing-wrapper reveal"><table class="pricing-table"><thead><tr><th style="width:40%">Category</th><th style="background:var(--s);">Titan Engine (Us)</th><th>{wix_name}</th></tr></thead><tbody><tr><td>Setup</td><td><strong>{titan_price}</strong></td><td>$0</td></tr><tr><td>Monthly</td><td><strong>{titan_mo}</strong></td><td>{wix_mo}</td></tr><tr><td><strong>5-Year Savings</strong></td><td style="color:var(--s); font-size:1.3rem;">{save_val}</td><td>$0</td></tr></tbody></table></div></div></section>"""

def gen_csv_parser():
    return """
    <script>
    function parseCSVLine(str) {
        const res = []; let cur = ''; let inQuote = false;
        for (let i = 0; i < str.length; i++) {
            const c = str[i];
            if (c === '"') { if (inQuote && str[i+1] === '"') { cur += '"'; i++; } else { inQuote = !inQuote; } }
            else if (c === ',' && !inQuote) { res.push(cur.trim()); cur = ''; }
            else { cur += c; }
        }
        res.push(cur.trim()); return res;
    }
    // Markdown Parser for client-side rendering
    function parseMarkdown(text) {
        if (!text) return '';
        let html = text
            .replace(/\\r\\n/g, '\\n')
            .replace(/\\n/g, '<br>')
            .replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>')
            .replace(/\\*(.*?)\\*/g, '<em>$1</em>');
        
        // Simple List Handler
        if (html.includes('* ')) {
            const lines = html.split('<br>');
            let inList = false;
            let finalHtml = '';
            lines.forEach(line => {
                if (line.trim().startsWith('* ')) {
                    if (!inList) { finalHtml += '<ul>'; inList = true; }
                    finalHtml += '<li>' + line.trim().substring(2) + '</li>';
                } else {
                    if (inList) { finalHtml += '</ul>'; inList = false; }
                    finalHtml += line + '<br>';
                }
            });
            if (inList) finalHtml += '</ul>';
            return finalHtml;
        }
        return html;
    }
    </script>
    """

def gen_inventory_js(is_demo=False):
    demo_flag = "const isDemo = true;" if is_demo else "const isDemo = false;"
    return f"""
    {gen_csv_parser()}
    <script>
    {demo_flag}
    async function loadInv() {{
        try {{
            const res = await fetch('{sheet_url}');
            const txt = await res.text();
            const lines = txt.split(/\\r\\n|\\n/);
            const box = document.getElementById('inv-grid');
            if(!box) return;
            box.innerHTML = '';
            for(let i=1; i<lines.length; i++) {{
                if(!lines[i].trim()) continue;
                const clean = parseCSVLine(lines[i]);
                let img = clean[3] || '{custom_feat}'; 
                if(clean.length > 1) {{
                    const prodName = encodeURIComponent(clean[0]);
                    box.innerHTML += `<div class="card reveal"><img src="${{img}}" class="prod-img" loading="lazy"><div><h3 style="color:var(--p);">${{clean[0]}}</h3><p style="color:var(--s); font-weight:bold;">${{clean[1]}}</p><p>${{clean[2] ? clean[2].substring(0,60)+'...' : ''}}</p><a href="product.html?item=${{prodName}}" class="btn btn-primary" style="padding:0.5rem; width:100%;">Details</a></div></div>`;
                }}
            }}
        }} catch(e) {{ console.log(e); }}
    }}
    if(document.getElementById('inv-grid')) window.addEventListener('load', loadInv);
    </script>
    """

def gen_inventory():
    if not show_inventory: return ""
    return f"""<section id="inventory" style="background:rgba(0,0,0,0.02)"><div class="container"><div class="section-head reveal"><h2>Portfolio</h2></div><div id="inv-grid" class="grid-3"><div style="grid-column:1/-1; text-align:center; padding:4rem;">Loading...</div></div></div></section>{gen_inventory_js(is_demo=False)}"""

def gen_about_section():
    return f"""<section id="about"><div class="container"><div class="about-grid"><div class="reveal"><h2>{about_h}</h2><div style="opacity:0.9;">{format_text(about_short)}</div><a href="about.html" class="btn btn-primary" style="margin-top:1.5rem;">Read More</a></div><img src="{about_img}" class="reveal" style="width:100%; border-radius:var(--radius);"></div></div></section>"""

def gen_faq_section():
    items = "".join([f"<details class='reveal'><summary>{l.split('?')[0]}?</summary><p>{l.split('?')[1]}</p></details>" for l in faq_data.split('\n') if "?" in l])
    return f"""<section id="faq"><div class="container" style="max-width:800px;"><div class="section-head reveal"><h2>FAQ</h2></div>{items}</div></section>"""

def gen_footer():
    return f"""<footer><div class="container"><div class="footer-grid"><div><h3>{biz_name}</h3><p>{biz_addr}</p><p>{biz_email}</p></div><div><h4>Explore</h4><a href="index.html">Home</a><a href="blog.html">Blog</a></div><div><h4>Legal</h4><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></div></div><div style="text-align:center; margin-top:3rem; opacity:0.4; font-size:0.8rem;">&copy; {biz_name}. Powered by Titan.</div></div></footer>"""

def gen_scripts():
    return """<script>
    window.addEventListener('scroll', () => {
        var reveals = document.querySelectorAll('.reveal');
        for (var i = 0; i < reveals.length; i++) {
            if (reveals[i].getBoundingClientRect().top < window.innerHeight - 150) reveals[i].classList.add('active');
        }
    });
    window.dispatchEvent(new Event('scroll'));
    </script>"""

def build_page(title, content, extra_js=""):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>{title} | {biz_name}</title>{gen_schema()}<link href="https://fonts.googleapis.com/css2?family={h_font.replace(' ', '+')}:wght@400;700;900&family={b_font.replace(' ', '+')}:wght@300;400;600&display=swap" rel="stylesheet"><style>{get_theme_css()}</style></head><body>{gen_nav()}{content}{gen_footer()}{gen_scripts()}{extra_js}</body></html>"""

# --- BLOG GENERATION LOGIC ---

def gen_blog_index_html():
    # Grid Logic for Blog
    return f"""
    <section class="hero" style="min-height:40vh; background-image: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)), url('{hero_img_1}'); background-size: cover; background-position: center;">
        <div class="container"><h1>{blog_hero_title}</h1><p>{blog_hero_sub}</p></div>
    </section>
    <section>
        <div class="container">
            <div id="blog-grid" class="grid-3">
                <div style="text-align:center; grid-column:1/-1;">Loading Articles...</div>
            </div>
        </div>
    </section>
    {gen_csv_parser()}
    <script>
    async function loadBlog() {{
        try {{
            const res = await fetch('{blog_sheet_url}');
            const txt = await res.text();
            const lines = txt.split(/\\r\\n|\\n/);
            const box = document.getElementById('blog-grid');
            if(!box) return;
            box.innerHTML = '';
            // Start from 1 to skip header
            for(let i=1; i<lines.length; i++) {{
                if(!lines[i].trim()) continue;
                const r = parseCSVLine(lines[i]);
                // r[0]=Slug, r[1]=Title, r[2]=Date, r[3]=Cat, r[4]=Sum, r[5]=Img
                if(r.length > 4) {{
                    box.innerHTML += `
                    <div class="card reveal">
                        <img src="${{r[5] || '{hero_img_1}'}}" class="prod-img" alt="${{r[1]}}">
                        <div>
                            <span class="blog-badge">${{r[3]}}</span>
                            <span style="float:right; font-size:0.8rem; opacity:0.7;">${{r[2]}}</span>
                            <h3 style="margin-top:0.5rem; color:var(--p);"><a href="post.html?id=${{r[0]}}" style="text-decoration:none; color:inherit;">${{r[1]}}</a></h3>
                            <p style="font-size:0.95rem; opacity:0.8;">${{r[4]}}</p>
                            <a href="post.html?id=${{r[0]}}" style="color:var(--s); font-weight:bold; text-decoration:none;">Read Article &rarr;</a>
                        </div>
                    </div>`;
                }}
            }}
        }} catch(e) {{ console.log(e); }}
    }}
    window.addEventListener('load', loadBlog);
    </script>
    """

def gen_blog_post_html():
    # Dynamic Single Post Page
    return f"""
    <div id="post-container" style="padding-top:100px; min-height:60vh;">
        <div class="container" style="text-align:center; padding:5rem 0;">
            <h1>Loading Article...</h1>
        </div>
    </div>
    
    {gen_csv_parser()}
    <script>
    async function loadPost() {{
        const params = new URLSearchParams(window.location.search);
        const slug = params.get('id');
        if(!slug) {{ window.location.href = 'blog.html'; return; }}
        
        try {{
            const res = await fetch('{blog_sheet_url}');
            const txt = await res.text();
            const lines = txt.split(/\\r\\n|\\n/);
            const container = document.getElementById('post-container');
            
            let found = false;
            for(let i=1; i<lines.length; i++) {{
                const r = parseCSVLine(lines[i]);
                // Check if slug matches
                if(r[0] === slug) {{
                    found = true;
                    // Inject Metadata dynamically for SEO (Basic JS interpretation)
                    document.title = r[1] + " | {biz_name}";
                    
                    const contentHtml = parseMarkdown(r[6]);
                    
                    container.innerHTML = `
                        <div style="background:var(--p); padding:6rem 0 4rem 0; color:white; text-align:center;">
                            <div class="container">
                                <span class="blog-badge" style="background:rgba(255,255,255,0.2); margin-bottom:1rem; display:inline-block;">${{r[3]}}</span>
                                <h1 style="font-size:clamp(2rem, 5vw, 3.5rem); margin-bottom:1rem; color:white;">${{r[1]}}</h1>
                                <p style="opacity:0.8;">Published on ${{r[2]}}</p>
                            </div>
                        </div>
                        <div class="container" style="max-width:800px; padding:4rem 1rem;">
                            <img src="${{r[5]}}" style="width:100%; border-radius:12px; margin-bottom:3rem; box-shadow:0 10px 30px rgba(0,0,0,0.1);">
                            <div class="article-content" style="line-height:1.8; color:var(--txt);">
                                ${{contentHtml}}
                            </div>
                            <hr style="margin:3rem 0; border:0; border-top:1px solid #eee;">
                            <a href="blog.html" class="btn btn-primary">&larr; Back to Blog</a>
                        </div>
                    `;
                    break;
                }}
            }}
            if(!found) container.innerHTML = '<div class="container" style="text-align:center; padding:5rem;"><h2>Article Not Found</h2><a href="blog.html" class="btn btn-primary">Back</a></div>';
            
        }} catch(e) {{ console.log(e); }}
    }}
    window.addEventListener('load', loadPost);
    </script>
    """

# --- 6. PAGE CONTENT GENERATION ---
home_content = ""
if show_hero: home_content += gen_hero()
if show_stats: home_content += gen_stats()
if show_features: home_content += gen_features()
if show_pricing: home_content += gen_pricing_table()
if show_inventory: home_content += gen_inventory()
if show_gallery: home_content += gen_about_section()
if show_testimonials: 
    t_cards = "".join([f'<div class="card reveal" style="text-align:center;"><i>"{x.split("|")[1]}"</i><br><br><b>- {x.split("|")[0]}</b></div>' for x in testi_data.split('\n') if "|" in x])
    home_content += f'<section style="background:#f8fafc"><div class="container"><div class="section-head reveal"><h2>Client Stories</h2></div><div class="grid-3">{t_cards}</div></div></section>'
if show_faq: home_content += gen_faq_section()
if show_cta: home_content += f'<section style="background:var(--s); color:white; text-align:center;"><div class="container reveal"><h2>Start Owning Your Future</h2><p style="margin-bottom:2rem;">Stop paying rent. Start building equity.</p><a href="contact.html" class="btn" style="background:white; color:var(--s);">Get Started</a></div></section>'

# Inner Pages
about_content = f"""<section class="hero" style="min-height: 40vh; background-image: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)), url('{hero_img_1}'); background-size: cover; background-position: center;"><div class="container"><h1>About Us</h1></div></section><section><div class="container"><div class="about-grid"><div class="legal-text">{format_text(about_long)}</div><img src="{about_img}" style="width:100%; border-radius:12px;"></div></div></section>"""

contact_content = f"""
<section class="hero" style="min-height: 40vh; background-image: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)), url('{hero_img_1}'); background-size: cover; background-position: center;"><div class="container"><h1>Contact Us</h1></div></section>
<section><div class="container"><div class="contact-grid">
<div><div style="background:var(--card); padding:2rem; border-radius:12px; border:1px solid #eee;"><h3>Get In Touch</h3><p><strong>📍 Address:</strong><br>{biz_addr.replace(chr(10),'<br>')}</p><p><strong>📞 Phone:</strong><br>{biz_phone}</p><p><strong>📧 Email:</strong><br>{biz_email}</p><br><a href="https://wa.me/{wa_num}" target="_blank" class="btn btn-accent" style="width:100%; text-align:center;">Chat on WhatsApp</a></div></div>
<div class="card"><h3 style="margin-bottom:1.5rem;">Send a Message</h3><form action="https://formsubmit.co/{biz_email}" method="POST"><div style="display:grid; grid-template-columns:1fr 1fr; gap:1rem;"><div><label>Name</label><input type="text" name="name" required></div><div><label>Email</label><input type="email" name="email" required></div></div><label>Message</label><textarea name="message" rows="5" required></textarea><button type="submit" class="btn btn-primary" style="width:100%;">Send Message</button><input type="hidden" name="_next" value="{prod_url}/contact.html"></form></div>
</div><br><br><div style="border-radius:12px; overflow:hidden;">{map_iframe}</div></div></section>
"""

# --- PREVIEW & DOWNLOAD ---
st.divider()
st.subheader("🚀 Launchpad")

preview_mode = st.radio("Preview Page:", ["Home", "About", "Blog Index", "Blog Post (Demo)", "Contact", "Privacy"], horizontal=True)

c1, c2 = st.columns([3, 1])
with c1:
    if preview_mode == "Home": st.components.v1.html(build_page("Home", home_content), height=600, scrolling=True)
    elif preview_mode == "About": st.components.v1.html(build_page("About", about_content), height=600, scrolling=True)
    elif preview_mode == "Blog Index": st.components.v1.html(build_page("Blog", gen_blog_index_html()), height=600, scrolling=True)
    elif preview_mode == "Blog Post (Demo)": 
        st.info("ℹ️ This preview tries to load a post from your CSV. If CSV is empty, it shows 'Loading'.")
        st.components.v1.html(build_page("Blog Post", gen_blog_post_html()), height=600, scrolling=True)
    elif preview_mode == "Contact": st.components.v1.html(build_page("Contact", contact_content), height=600, scrolling=True)
    elif preview_mode == "Privacy": st.components.v1.html(build_page("Privacy", f"<div class='container' style='padding:5rem 0;'>{format_text(priv_txt)}</div>"), height=600, scrolling=True)

with c2:
    st.success("System Ready.")
    if st.button("DOWNLOAD WEBSITE ZIP", type="primary"):
        z_b = io.BytesIO()
        with zipfile.ZipFile(z_b, "a", zipfile.ZIP_DEFLATED, False) as zf:
            zf.writestr("index.html", build_page("Home", home_content))
            zf.writestr("about.html", build_page("About", about_content))
            zf.writestr("contact.html", build_page("Contact", contact_content))
            zf.writestr("privacy.html", build_page("Privacy Policy", f"<div class='container' style='padding:5rem 0;'>{format_text(priv_txt)}</div>"))
            zf.writestr("terms.html", build_page("Terms of Service", f"<div class='container' style='padding:5rem 0;'>{format_text(term_txt)}</div>"))
            
            # Inventory Product Page
            zf.writestr("product.html", build_page("Product Details", f"""<section style="padding-top:150px;"><div class="container"><div id="product-detail" class="detail-view">Loading...</div></div></section>{gen_inventory_js(False)}<script>async function loadP(){{const p=new URLSearchParams(window.location.search);const t=p.get('item');const r=await fetch('{sheet_url}');const tx=await r.text();const l=tx.split(/\\r\\n|\\n/);for(let i=1;i<l.length;i++){{const c=parseCSVLine(l[i]);if(c[0]===t){{document.getElementById('product-detail').innerHTML=`<img src="${{c[3]}}" style="width:100%;border-radius:12px;"><div><h1>${{c[0]}}</h1><p style="font-size:1.5rem;color:var(--s);font-weight:bold;">${{c[1]}}</p><p>${{c[2]}}</p><a href="https://wa.me/{wa_num}?text=I want ${{c[0]}}" class="btn btn-primary" style="margin-top:2rem;">Buy on WhatsApp</a></div>`;}}}}}}loadP();</script>"""))
            
            # Blog Pages
            if show_blog:
                zf.writestr("blog.html", build_page("Blog", gen_blog_index_html()))
                zf.writestr("post.html", build_page("Article", gen_blog_post_html()))

            zf.writestr("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {prod_url}/sitemap.xml")
            
            date_str = datetime.date.today().isoformat()
            sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
   <url><loc>{prod_url}/</loc><lastmod>{date_str}</lastmod></url>
   <url><loc>{prod_url}/index.html</loc><lastmod>{date_str}</lastmod></url>
   <url><loc>{prod_url}/blog.html</loc><lastmod>{date_str}</lastmod></url>
   <url><loc>{prod_url}/contact.html</loc><lastmod>{date_str}</lastmod></url>
</urlset>"""
            zf.writestr("sitemap.xml", sitemap_xml)
            
        st.download_button("📥 Click to Save", z_b.getvalue(), f"{biz_name.lower().replace(' ','_')}_site.zip", "application/zip")
