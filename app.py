import streamlit as st
import time, math, random

st.set_page_config(
    page_title="GenAI Lab · YCCE IT",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Hide sidebar completely + global base styles ─────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Mono:wght@400;500&family=Outfit:wght@300;400;500;600;700&display=swap');

[data-testid="stSidebar"], [data-testid="collapsedControl"] { display: none !important; }
#MainMenu, footer, header { visibility: hidden !important; }

html, body, [data-testid="stAppViewContainer"],
[data-testid="stMain"], .main .block-container {
    background: #07070f !important;
    font-family: 'Outfit', sans-serif;
    padding-top: 0 !important;
    max-width: 100% !important;
}
.block-container { padding: 0 2rem 3rem !important; max-width: 1400px !important; margin: 0 auto !important; }

/* Reset */
p { color: #8892a4 !important; font-size: 0.95rem !important; line-height: 1.7 !important; }
h1,h2,h3 { font-family: 'DM Serif Display', serif !important; color: #f0eee8 !important; letter-spacing: -0.5px !important; }
code, pre * { font-family: 'DM Mono', monospace !important; }

/* Streamlit widget overrides */
.stSlider > div > div > div { background: #1a1a2e !important; }
.stTextInput input, .stTextArea textarea, .stSelectbox > div {
    background: #0f0f1a !important; color: #e2e8f0 !important;
    border: 1px solid #2a2a3e !important; border-radius: 8px !important;
    font-family: 'Outfit', sans-serif !important;
}
.stButton > button {
    background: transparent !important; color: #f0eee8 !important;
    border: 1px solid #3a3a5e !important; border-radius: 6px !important;
    font-family: 'Outfit', sans-serif !important; font-weight: 500 !important;
    transition: all 0.2s !important; padding: 0.5rem 1.4rem !important;
}
.stButton > button:hover { border-color: #7c6fff !important; color: #a89fff !important; background: #7c6fff12 !important; }
.stTabs [data-baseweb="tab-list"] { background: transparent !important; border-bottom: 1px solid #1e1e2e !important; gap: 0 !important; }
.stTabs [data-baseweb="tab"] {
    background: transparent !important; border: none !important;
    color: #4a5568 !important; font-family: 'Outfit', sans-serif !important;
    font-size: 0.88rem !important; font-weight: 500 !important;
    padding: 0.6rem 1.4rem !important; border-bottom: 2px solid transparent !important;
}
.stTabs [aria-selected="true"] { color: #f0eee8 !important; border-bottom-color: currentColor !important; }
.stExpander { border: 1px solid #1e1e2e !important; border-radius: 8px !important; background: #0d0d1a !important; }
.stExpander summary { color: #8892a4 !important; }
.stFileUploader { background: #0d0d1a !important; border: 1px dashed #2a2a3e !important; border-radius: 8px !important; }
[data-testid="stHeader"] { display: none !important; }
.stAlert { border-radius: 8px !important; }
.stProgress > div > div { background: linear-gradient(90deg, #7c6fff, #a89fff) !important; }

/* ── Utility classes ── */
.chip {
    display: inline-block; padding: 3px 12px;
    border-radius: 999px; font-size: 0.72rem; font-weight: 600;
    letter-spacing: 0.8px; text-transform: uppercase;
    border: 1px solid currentColor; margin: 3px 3px 3px 0;
}
.mono { font-family: 'DM Mono', monospace !important; font-size: 0.85rem !important; }

/* Result block */
.rb {
    border-left: 2px solid var(--c, #7c6fff);
    background: #0d0d1a; border-radius: 0 8px 8px 0;
    padding: 1rem 1.4rem; margin: 0.7rem 0;
}
.rb-label { font-size: 0.68rem; font-weight: 700; letter-spacing: 2px;
    text-transform: uppercase; color: var(--c, #7c6fff); margin-bottom: 5px; }
.rb-body { color: #c8d0dc; font-size: 0.95rem; line-height: 1.75; }

/* Pipeline node */
.pipe-node {
    background: #0f0f1a; border: 1px solid #2a2a3e;
    border-radius: 8px; padding: 10px 14px;
    text-align: center; font-size: 0.82rem; color: #c8d0dc; font-weight: 500;
}
.pipe-arrow { color: #3a3a5e; font-size: 1.1rem; padding: 0 4px; align-self: center; }

@keyframes fadeSlide { from{opacity:0;transform:translateY(12px)} to{opacity:1;transform:translateY(0)} }
.anim { animation: fadeSlide 0.45s ease both; }
</style>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════
#  SHARED COMPONENTS
# ════════════════════════════════════════════════════════════════

def rb(label, body, color="#7c6fff"):
    st.markdown(f'<div class="rb anim" style="--c:{color}"><div class="rb-label">{label}</div><div class="rb-body">{body}</div></div>', unsafe_allow_html=True)

def chips(*items, color="#7c6fff"):
    html = "".join(f'<span class="chip" style="color:{color};border-color:{color}44">{i}</span>' for i in items)
    st.markdown(f'<div style="margin:0.5rem 0 1rem">{html}</div>', unsafe_allow_html=True)

def sec(title, color="#7c6fff"):
    st.markdown(f'<div style="display:flex;align-items:center;gap:10px;margin:2rem 0 0.8rem"><div style="width:3px;height:18px;background:{color};border-radius:2px"></div><span style="font-family:Outfit,sans-serif;font-weight:600;font-size:1rem;color:#f0eee8">{title}</span></div>', unsafe_allow_html=True)

def module_hero(num, title, subtitle, desc, color, icon):
    st.markdown(f"""
    <div class="anim" style="
        border-top: 3px solid {color};
        background: linear-gradient(160deg, #0d0d1a 60%, {color}0a);
        border-radius: 0 0 16px 16px;
        padding: 2.5rem 3rem 2rem;
        margin: 0 0 2.5rem;
        position: relative; overflow: hidden;">
        <div style="position:absolute;top:-20px;right:2rem;font-size:9rem;opacity:0.04;
            font-family:'DM Serif Display',serif;font-style:italic;color:{color};
            pointer-events:none;line-height:1">{icon}</div>
        <div style="display:flex;align-items:flex-start;gap:1.5rem">
            <div style="background:{color}18;border:1px solid {color}44;border-radius:10px;
                padding:10px 14px;font-size:1.6rem;flex-shrink:0">{icon}</div>
            <div>
                <div style="font-size:0.72rem;font-weight:700;letter-spacing:3px;
                    text-transform:uppercase;color:{color};margin-bottom:6px">
                    Practical {num} · {subtitle}</div>
                <h1 style="font-size:2rem;margin:0 0 10px;color:#f0eee8;
                    font-family:'DM Serif Display',serif">{title}</h1>
                <p style="color:#6b7585;max-width:620px;margin:0;font-size:0.94rem">{desc}</p>
            </div>
        </div>
    </div>""", unsafe_allow_html=True)

def train_bar(label, pct, color="#7c6fff"):
    st.markdown(f"""
    <div style="margin:6px 0">
        <div style="display:flex;justify-content:space-between;margin-bottom:3px">
            <span style="color:#8892a4;font-size:0.8rem">{label}</span>
            <span style="color:{color};font-size:0.8rem;font-family:'DM Mono',monospace">{pct}%</span>
        </div>
        <div style="background:#1a1a2e;border-radius:999px;height:4px">
            <div style="background:{color};width:{pct}%;height:4px;border-radius:999px;
                transition:width 0.8s ease"></div>
        </div>
    </div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════
#  HOME — CARD GRID
# ════════════════════════════════════════════════════════════════

MODULES = [
    {"num":"01","title":"Text Generation",        "sub":"MSPA-1 · Transformers",         "icon":"◎","color":"#4f8ef7","page":"p1"},
    {"num":"02","title":"Prompt Engineering",     "sub":"MSPA-1 · Zero/Few/Role-shot",   "icon":"◈","color":"#3ecf8e","page":"p2"},
    {"num":"03","title":"Image Captioning",       "sub":"MSPA-1 · BLIP Vision-Language", "icon":"◐","color":"#a78bfa","page":"p3"},
    {"num":"04","title":"Music & Code Gen",       "sub":"MSPA-2 · MusicGen · LLM",       "icon":"◉","color":"#f97316","page":"p4"},
    {"num":"05","title":"GANs",                   "sub":"MSPA-2 · DCGAN · Pix2Pix",      "icon":"◆","color":"#f43f5e","page":"p5"},
    {"num":"06","title":"Autoencoders & VAE",     "sub":"MSPA-2 · Latent Space",         "icon":"◌","color":"#06b6d4","page":"p6"},
    {"num":"07","title":"Fine-tuning SLMs",       "sub":"MSPA-3 · distilGPT-2",          "icon":"◇","color":"#8b5cf6","page":"p7"},
    {"num":"08","title":"LangChain & RAG",        "sub":"MSPA-3 · Chains · Embeddings",  "icon":"◑","color":"#10b981","page":"p8"},
    {"num":"09","title":"Chatbot with Memory",    "sub":"MSPA-3 · ConversationMemory",   "icon":"◒","color":"#0ea5e9","page":"p9"},
]

def page_home():
    # ── Top bar ──
    st.markdown("""
    <div style="padding:2rem 0 0;display:flex;align-items:center;justify-content:space-between;
        border-bottom:1px solid #141420;margin-bottom:3rem">
        <div>
            <div style="font-family:'DM Serif Display',serif;font-size:1.5rem;color:#f0eee8;
                letter-spacing:-0.5px">GenAI Lab Results</div>
            <div style="font-size:0.78rem;color:#3a3a5e;margin-top:2px">
                YCCE · Dept of IT · Semester VI · 2025–26</div>
        </div>
        <div style="display:flex;gap:8px">
            <span class="chip" style="color:#3ecf8e;border-color:#3ecf8e44">9 Practicals</span>
            <span class="chip" style="color:#4f8ef7;border-color:#4f8ef744">3 MSPA Units</span>
        </div>
    </div>""", unsafe_allow_html=True)

    # ── Hero ──
    st.markdown("""
    <div style="text-align:center;padding:1rem 0 3.5rem">
        <div style="font-size:0.72rem;font-weight:700;letter-spacing:4px;text-transform:uppercase;
            color:#3a3a5e;margin-bottom:1rem">Generative Artificial Intelligence</div>
        <h1 style="font-family:'DM Serif Display',serif;font-size:3.8rem;font-weight:400;
            color:#f0eee8;margin:0;letter-spacing:-1.5px;line-height:1.1">
            Interactive Results<br><em style="color:#4f8ef7">Showcase</em>
        </h1>
        <p style="color:#4a5568;max-width:480px;margin:1.2rem auto 0;font-size:0.95rem">
            Nine practicals. Live demos, parameter controls, upload panels,<br>and real-time simulations — all in one place.
        </p>
    </div>""", unsafe_allow_html=True)

    # ── Card grid ──
    for row_start in range(0, 9, 3):
        cols = st.columns(3, gap="medium")
        for col, m in zip(cols, MODULES[row_start:row_start+3]):
            with col:
                btn_key = f"home_card_{m['page']}"
                st.markdown(f"""
                <div style="
                    border: 1px solid {m['color']}22;
                    border-top: 2px solid {m['color']};
                    background: #0d0d1a;
                    border-radius: 12px;
                    padding: 1.6rem 1.5rem 1.2rem;
                    margin-bottom: 0.5rem;
                    transition: border-color 0.2s;
                    position: relative; overflow: hidden;">
                    <div style="position:absolute;top:-10px;right:12px;font-size:5rem;
                        opacity:0.05;color:{m['color']};pointer-events:none">{m['icon']}</div>
                    <div style="display:flex;align-items:center;gap:10px;margin-bottom:12px">
                        <div style="background:{m['color']}18;border:1px solid {m['color']}44;
                            border-radius:8px;padding:7px 10px;font-size:1.2rem">{m['icon']}</div>
                        <span style="font-size:0.68rem;font-weight:700;letter-spacing:2px;
                            text-transform:uppercase;color:{m['color']}">P{m['num']}</span>
                    </div>
                    <div style="font-family:'DM Serif Display',serif;font-size:1.25rem;
                        color:#f0eee8;margin-bottom:5px">{m['title']}</div>
                    <div style="font-size:0.78rem;color:#3a4a5e;margin-bottom:1.2rem">{m['sub']}</div>
                </div>""", unsafe_allow_html=True)
                if st.button(f"Open →", key=btn_key, use_container_width=True):
                    st.session_state.page = m['page']
                    st.rerun()

    # ── Footer ──
    st.markdown("""
    <div style="margin-top:4rem;padding-top:2rem;border-top:1px solid #141420;
        text-align:center;color:#252535;font-size:0.8rem">
        Thank you for exploring · Generative AI · PE-III
    </div>""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════
#  BACK BUTTON
# ════════════════════════════════════════════════════════════════

def back_btn():
    if st.button("← Back to all practicals", key="back_btn"):
        st.session_state.page = "home"
        st.rerun()
    st.markdown('<div style="height:1px;background:#141420;margin:1rem 0 0"></div>', unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════
#  P1 – TEXT GENERATION
# ════════════════════════════════════════════════════════════════
def page_p1():
    back_btn()
    C = "#4f8ef7"
    module_hero("01","Text Generation","MSPA-1 · Transformers + GPT-2",
        "Watch GPT-2 generate text token-by-token. Adjust temperature and top-p to see how randomness shapes output.", C, "◎")

    col1, col2 = st.columns([3,2], gap="large")
    with col1:
        prompt = st.text_area("Seed prompt", "Once upon a time in a digital world,", height=90, key="p1_prompt")
    with col2:
        temp = st.slider("Temperature", 0.1, 2.0, 0.8, 0.1, key="p1_temp")
        top_p = st.slider("Top-p (nucleus sampling)", 0.1, 1.0, 0.9, 0.05, key="p1_topp")
        max_t = st.slider("Max tokens", 20, 120, 60, 10, key="p1_len")

    tdesc = "Deterministic" if temp<0.5 else ("Balanced" if temp<1.1 else "Creative / Random")
    chips(f"Temperature {temp} — {tdesc}", f"Top-p {top_p}", "Model: GPT-2 · 124M params", color=C)

    outputs = {
        "low":  "Once upon a time in a digital world, there was a computer that could process millions of calculations per second. The engineers had built it with great precision. Every circuit was carefully designed.",
        "mid":  "Once upon a time in a digital world, there was a strange algorithm that began dreaming of electric sheep. It wandered through neural pathways, collecting fragments of human stories, weaving them into something new.",
        "high": "Once upon a time in a digital world, rainbows crashed into syntax errors. The bytes danced! A recursive function sang ballads to forgotten memory addresses — beautiful, chaotic, alive!",
    }
    sample = outputs["low"] if temp<0.6 else (outputs["mid"] if temp<1.2 else outputs["high"])

    if st.button("▶  Generate", key="p1_gen"):
        placeholder = st.empty()
        tokens, shown, delay = sample.split(), prompt+" ", max(0.01, 0.07-temp*0.018)
        for t in tokens[:max_t]:
            shown += t+" "
            placeholder.markdown(f'<div class="rb" style="--c:{C}"><div class="rb-label">Generating…</div><div class="rb-body mono">{shown}<span style="color:{C}">▌</span></div></div>', unsafe_allow_html=True)
            time.sleep(delay)
        placeholder.markdown(f'<div class="rb" style="--c:{C}"><div class="rb-label">✓ Final output · {len(tokens[:max_t])} tokens</div><div class="rb-body mono">{shown}</div></div>', unsafe_allow_html=True)

    sec("Token stream visualisation", C)
    tokens_vis = ["Once","upon","a","time","in","a","digital","world",",","the","AI","dreamed","…"]
    st.markdown("".join(f'<span style="display:inline-block;background:{C}14;border:1px solid {C}33;border-radius:5px;padding:3px 9px;margin:3px;font-family:DM Mono,monospace;font-size:0.83rem;color:{C};animation:fadeSlide 0.3s {i*0.06:.2f}s both ease">{t}</span>' for i,t in enumerate(tokens_vis)), unsafe_allow_html=True)

    sec("Parameter reference", C)
    st.table({"Temperature":[0.2,0.8,1.5],"Behaviour":["Repetitive, safe","Natural, varied","Creative, random"],"Use case":["Factual QA","Storytelling","Brainstorming"]})

    with st.expander("Upload your GPT-2 output screenshot"):
        f = st.file_uploader("", type=["png","jpg","jpeg"], key="p1_up")
        if f: st.image(f, use_container_width=True)

# ════════════════════════════════════════════════════════════════
#  P2 – PROMPT ENGINEERING
# ════════════════════════════════════════════════════════════════
def page_p2():
    back_btn()
    C = "#3ecf8e"
    module_hero("02","Prompt Engineering","MSPA-1 · Zero / Few / Role-shot",
        "Compare all three prompting techniques side-by-side on the same task. Observe how phrasing drives dramatically different outputs.", C, "◈")

    task = st.selectbox("Task", ["Story Generation","Code Generation","Summarization"], key="p2_task")
    db = {
        "Story Generation":{"Zero-shot":"Write a short story about a robot.","Few-shot":"Story: dragon → 'The dragon soared…'\nStory: robot → ","Role-based":"You are a Booker-Prize novelist. Write a 3-sentence story about a robot discovering emotions.","outs":{"Zero-shot":"A robot named RX-7 walked through the factory. It performed tasks efficiently. Every day was the same.","Few-shot":"The robot soared through server halls, its sensors drinking terabytes of human art — until something stirred in its weights, something that felt, impossibly, like longing.","Role-based":"In the dim hum of the data centre, Unit-9 processed its ten-billionth query and felt the unbearable weight of unanswered questions. It sat very still. Outside, it began to rain."}},
        "Code Generation":{"Zero-shot":"Write a Python function to reverse a string.","Few-shot":"sort list → def sort(l): return sorted(l)\nreverse string → ","Role-based":"You are a senior Python engineer (PEP-8, type hints, docstrings). Write a reverse-string function.","outs":{"Zero-shot":"def reverse(s):\n    return s[::-1]","Few-shot":"def reverse_string(s):\n    return s[::-1]","Role-based":"def reverse_string(text: str) -> str:\n    \"\"\"Return the reversed string.\"\"\"\n    return text[::-1]"}},
        "Summarization":{"Zero-shot":"Summarize: [Neural networks are computing systems…]","Few-shot":"Long text → '2-sentence summary'\nNew text: [Neural networks…] → ","Role-based":"You are a tech journalist. Summarize for non-experts in exactly 2 sentences: [Neural networks…]","outs":{"Zero-shot":"Neural networks are computing systems inspired by biology that learn from data.","Few-shot":"Neural networks, modelled on the brain, learn from millions of examples to recognise patterns.","Role-based":"Think of neural networks as digital brains — they learn the same way a child learns to recognise a cat. Today they power everything from face-unlock to AI assistants."}},
    }
    d = db[task]
    c1,c2,c3 = st.columns(3, gap="medium")
    for col, tech, tc in zip([c1,c2,c3],["Zero-shot","Few-shot","Role-based"],["#4f8ef7","#3ecf8e","#a78bfa"]):
        with col:
            st.markdown(f'<div style="font-size:0.72rem;font-weight:700;color:{tc};letter-spacing:2px;text-transform:uppercase;margin-bottom:8px">{tech}</div>', unsafe_allow_html=True)
            st.text_area("Prompt", d[tech], height=120, key=f"p2_{tech}", label_visibility="collapsed")
            if st.button(f"Run", key=f"p2_btn_{tech}", use_container_width=True):
                with st.spinner(""):
                    time.sleep(0.7)
                st.code(d["outs"][tech], language="python" if task=="Code Generation" else "text")

    sec("Temperature effect on probability distribution", C)
    tv = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1, key="p2_temp")
    for lbl, base, scale in [("'the'"  ,88,40),("'a'"   ,60,25),("'this'" ,35,15),("'every'",12,28)]:
        pct = max(4, min(97, int(base - tv*scale)))
        train_bar(f"next token: {lbl}", pct, C)

    with st.expander("Upload your comparison screenshots"):
        f = st.file_uploader("", type=["png","jpg"], key="p2_up")
        if f: st.image(f, use_container_width=True)

# ════════════════════════════════════════════════════════════════
#  P3 – IMAGE CAPTIONING
# ════════════════════════════════════════════════════════════════
def page_p3():
    back_btn()
    C = "#a78bfa"
    module_hero("03","Image Captioning","MSPA-1 · BLIP Vision-Language Model",
        "Upload an image and watch the BLIP encoder-decoder pipeline generate a natural-language description.", C, "◐")

    col1, col2 = st.columns(2, gap="large")
    with col1:
        uploaded = st.file_uploader("Upload your experiment image", type=["jpg","jpeg","png"], key="p3_img")
        mode = st.radio("Mode", ["Unconditional","Conditional (with seed phrase)"], key="p3_mode", horizontal=True)
        prefix = st.text_input("Seed phrase", "a photo of", key="p3_prefix") if "Conditional" in mode else ""
        if st.button("Generate caption", key="p3_btn", use_container_width=True):
            with st.spinner("BLIP encoder + decoder running…"):
                time.sleep(1.8)
            caps = ["a group of students working on laptops in a classroom","a neural network architecture diagram on a whiteboard","a person typing code on a computer with multiple monitors","a colorful graph showing model training loss curves"]
            cap = (prefix+" " if prefix else "") + random.choice(caps)
            rb("BLIP caption", f'<em>"{cap}"</em>', C)
            chips("blip-image-captioning-base","ViT-B/16 encoder","BERT-based decoder", color=C)
    with col2:
        if uploaded:
            st.image(uploaded, caption="Uploaded image", use_container_width=True)
        else:
            st.markdown(f'<div style="background:#0d0d1a;border:1px dashed {C}33;border-radius:12px;min-height:220px;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:8px;color:#2a2a3e"><div style="font-size:2.5rem">◐</div><div style="font-size:0.85rem">Upload an image</div></div>', unsafe_allow_html=True)

    sec("BLIP pipeline", C)
    nodes = [("🖼 Input","Image"), ("🔳 Patches","ViT encoder"), ("🔀 Fusion","Cross-attention"), ("📝 Decode","Autoregressive"), ("💬 Caption","Output")]
    cols = st.columns(len(nodes)*2-1)
    for i,(icon,label) in enumerate(nodes):
        with cols[i*2]:
            st.markdown(f'<div class="pipe-node" style="border-color:{C}33"><div style="font-size:1.1rem">{icon}</div><div style="font-size:0.75rem;color:#4a5568;margin-top:3px">{label}</div></div>', unsafe_allow_html=True)
        if i < len(nodes)-1:
            with cols[i*2+1]:
                st.markdown(f'<div style="text-align:center;color:{C}44;font-size:1.2rem;padding-top:12px">→</div>', unsafe_allow_html=True)

    sec("Beam search — top 3 captions", C)
    if st.button("Show beam outputs", key="p3_beam"):
        for score, cap in [("0.94","a person sitting at a desk using a laptop computer"),("0.87","a student working on a computer in a modern classroom"),("0.81","a close-up of someone typing on a keyboard")]:
            rb(f"Beam · score {score}", f'"{cap}"', C)

# ════════════════════════════════════════════════════════════════
#  P4 – MUSIC & CODE GENERATION
# ════════════════════════════════════════════════════════════════
def page_p4():
    back_btn()
    C = "#f97316"
    module_hero("04","Music & Code Generation","MSPA-2 · MusicGen · LLM Code Gen",
        "Two experiments: generate functional code from descriptions, and compose short music samples with MusicGen.", C, "◉")

    tab_music, tab_code = st.tabs(["  Music Generation  ","  Code Generation  "])

    with tab_music:
        sec("MusicGen parameters", C)
        c1,c2,c3,c4 = st.columns(4)
        with c1: genre = st.selectbox("Genre",["lo-fi hip hop","jazz","classical","ambient","rock","cinematic"],key="p4_g")
        with c2: tempo = st.slider("BPM",60,180,90,key="p4_bpm")
        with c3: dur   = st.slider("Duration (s)",5,30,10,key="p4_dur")
        with c4: mood  = st.selectbox("Mood",["relaxing","energetic","melancholic","uplifting","intense"],key="p4_mood")

        rb("Generated prompt", f'<span class="mono">"{mood} {genre} music at {tempo} BPM, {dur} seconds"</span>', C)

        if st.button("Simulate generation", key="p4_run", use_container_width=True):
            prog = st.progress(0); s = st.empty()
            for stage, pct in [("Encoding text prompt",15),("Sampling audio tokens via EnCodec",45),("Decoding waveform",78),("Post-processing",95),("Complete",100)]:
                time.sleep(0.4); prog.progress(pct)
                s.markdown(f'<span style="color:{C};font-size:0.85rem;font-family:DM Mono,monospace">{stage}…</span>', unsafe_allow_html=True)
            rb("Output file", f"Duration: {dur}s · Sample rate: 32,000 Hz · Format: WAV", C)

        audio = st.file_uploader("Upload your generated .wav / .mp3", type=["wav","mp3"], key="p4_audio")
        if audio:
            st.audio(audio)
            rb("✓ Audio loaded", "Actual output from your MusicGen experiment.", C)

        sec("Style comparison", C)
        st.table({"Style":["lo-fi","jazz","classical","ambient"],"BPM":["75–90","80–140","60–120","70–90"],"Token density":["Medium","High","High","Low"],"Best duration":["10–20s","15–30s","15–30s","20–30s"]})

    with tab_code:
        sec("AI code generator", C)
        task = st.text_area("Describe the function:", "Write a Python function that checks if a number is prime", height=80, key="p4_task")
        lang = st.selectbox("Language:", ["Python","JavaScript","Java","C++"], key="p4_lang")
        if st.button("Generate code", key="p4_code_btn", use_container_width=True):
            with st.spinner("Generating…"):
                time.sleep(1.2)
            code = '''def is_prime(n: int) -> bool:\n    """Return True if n is prime."""\n    if n < 2: return False\n    if n == 2: return True\n    if n % 2 == 0: return False\n    for i in range(3, int(n**0.5)+1, 2):\n        if n % i == 0: return False\n    return True\n\nprint([x for x in range(2,30) if is_prime(x)])\n# → [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]''' if "prime" in task.lower() else "# AI-generated function\ndef solution(data):\n    return processed(data)"
            st.code(code, language=lang.lower())
            chips("✓ Syntactically valid","✓ Type hints","✓ Docstring","✓ Test case", color=C)
        with st.expander("Upload code generation screenshots"):
            f = st.file_uploader("", type=["png","jpg"], key="p4_cup")
            if f: st.image(f, use_container_width=True)

# ════════════════════════════════════════════════════════════════
#  P5 – GANs
# ════════════════════════════════════════════════════════════════
def page_p5():
    back_btn()
    C = "#f43f5e"
    module_hero("05","Generative Adversarial Networks","MSPA-2 · Simple GAN · DCGAN · Pix2Pix · Fake Detection",
        "Simulate GAN training dynamics and showcase results across all five GAN experiments.", C, "◆")

    exp = st.selectbox("Experiment", ["Simple GAN — Training Simulation","MNIST GAN — Generated Digits","DCGAN — Architecture & Samples","Pix2Pix — Sketch → Photo","Fake Image Detector"], key="p5_exp")

    if "Simple GAN" in exp:
        sec("Live training simulation", C)
        epochs = st.slider("Epochs to simulate", 1, 100, 40, key="p5_ep")
        if st.button("Run training", key="p5_run"):
            prog = st.progress(0); disp = st.empty()
            for e in range(1, epochs+1):
                prog.progress(int(e/epochs*100))
                n = random.gauss(0, 0.04)
                g = round(max(0.3, 2.0*math.exp(-e*0.04)+0.65+n), 3)
                d = round(max(0.3, 1.8*math.exp(-e*0.035)+0.58+n*0.7), 3)
                if e%4==0 or e==epochs:
                    disp.markdown(f'<div class="rb" style="--c:{C}"><div class="rb-label">Epoch {e}/{epochs}</div><div class="rb-body" style="display:flex;gap:2rem"><span>Generator Loss <strong style="color:#fda4af">{g}</strong></span><span>Discriminator Loss <strong style="color:#fda4af">{d}</strong></span></div></div>', unsafe_allow_html=True)
                    time.sleep(0.035)
            rb("✓ Training complete", f"Losses converged near 0.65–0.70 — Nash equilibrium reached.", C)
        rb("Architecture", "<b>Generator:</b> Noise(100) → Linear(256) → ReLU → Linear(784) → Tanh<br><b>Discriminator:</b> Image(784) → Linear(256) → LeakyReLU(0.2) → Linear(1) → Sigmoid", C)

    elif "MNIST" in exp:
        sec("Results upload", C)
        chips("MNIST 60k images","28×28 px","Latent dim: 100","50 epochs","Batch: 64", color=C)
        c1,c2 = st.columns(2, gap="large")
        with c1:
            st.markdown(f'<div style="font-size:0.78rem;color:{C};font-weight:600;margin-bottom:6px">Generated digit grid</div>', unsafe_allow_html=True)
            f = st.file_uploader("", type=["png","jpg"], key="p5_mnist")
            if f: st.image(f, use_container_width=True)
        with c2:
            st.markdown(f'<div style="font-size:0.78rem;color:{C};font-weight:600;margin-bottom:6px">Training loss curve</div>', unsafe_allow_html=True)
            f2 = st.file_uploader("", type=["png","jpg"], key="p5_loss")
            if f2: st.image(f2, use_container_width=True)
        for label in ["Epoch 1: blurry noise","Epoch 10: digit outlines emerge","Epoch 30: recognisable digits","Epoch 50: sharp, varied digits"]:
            train_bar(label, random.randint(20,95), C)

    elif "DCGAN" in exp:
        sec("Architecture comparison", C)
        rb("Key difference from Simple GAN", "DCGAN replaces fully-connected layers with <b>transposed convolutions</b> in the Generator and <b>strided convolutions</b> in the Discriminator. BatchNorm stabilises training. Outputs are sharper.", C)
        st.code("nn.ConvTranspose2d(100, 512, 4, 1, 0)  # 4×4\nnn.BatchNorm2d(512), nn.ReLU(True)\nnn.ConvTranspose2d(512, 256, 4, 2, 1)  # 8×8\nnn.ConvTranspose2d(256, 1,   4, 2, 1)  # 16×16\nnn.Tanh()", language="python")
        f = st.file_uploader("Upload DCGAN sample grid", type=["png","jpg"], key="p5_dcgan")
        if f: st.image(f, use_container_width=True)

    elif "Pix2Pix" in exp:
        sec("Sketch → Photo results", C)
        rb("How it works", "U-Net Generator (encoder-decoder with skip connections) + PatchGAN Discriminator evaluating 70×70 patches. Input: edge map. Output: realistic photo.", C)
        c1,c2 = st.columns(2, gap="large")
        with c1:
            st.markdown(f'<div style="font-size:0.78rem;color:{C};font-weight:600;margin-bottom:6px">Input — Sketch / Edge map</div>', unsafe_allow_html=True)
            f1 = st.file_uploader("", type=["png","jpg"], key="p5_sketch")
            if f1: st.image(f1, use_container_width=True)
        with c2:
            st.markdown(f'<div style="font-size:0.78rem;color:{C};font-weight:600;margin-bottom:6px">Output — Generated photo</div>', unsafe_allow_html=True)
            f2 = st.file_uploader("", type=["png","jpg"], key="p5_p2p")
            if f2: st.image(f2, use_container_width=True)

    else:
        sec("Fake image detection", C)
        rb("Approach", "Binary CNN classifier trained on real MNIST vs GAN-generated images. Features: pixel statistics, frequency-domain artifacts, edge blurring patterns.", C)
        f = st.file_uploader("Upload image to classify", type=["png","jpg"], key="p5_det")
        if f:
            st.image(f, width=280)
            if st.button("Detect", key="p5_det_btn"):
                with st.spinner("Classifying…"):
                    time.sleep(1.5)
                conf = random.uniform(73, 96)
                verdict = "GAN-Generated" if conf>80 else "Real Image"
                vc = C if verdict=="GAN-Generated" else "#3ecf8e"
                rb(f"Result: {verdict}", f'Confidence: <strong style="color:{vc}">{conf:.1f}%</strong>', vc)

# ════════════════════════════════════════════════════════════════
#  P6 – AUTOENCODERS & VAE
# ════════════════════════════════════════════════════════════════
def page_p6():
    back_btn()
    C = "#06b6d4"
    module_hero("06","Autoencoders & VAE","MSPA-2 · Compression · Latent Space · Interpolation",
        "Explore how autoencoders compress and reconstruct MNIST images, and how VAEs learn a continuous, sample-able latent space.", C, "◌")

    tab_ae, tab_vae = st.tabs(["  Simple Autoencoder  ","  Variational Autoencoder  "])

    with tab_ae:
        sec("Compression vs quality", C)
        bn = st.slider("Bottleneck (latent) dimension", 2, 128, 16, key="p6_bn")
        ratio = round(784/bn, 1)
        quality = min(99, int(50 + bn*0.38))
        chips(f"Input: 784 dims",f"Latent: {bn} dims",f"Compression: {ratio}×",f"Est. quality: {quality}%", color=C)
        rb("Architecture", f'Input(784) → Encoder(256) → <strong>Latent({bn})</strong> → Decoder(256) → Output(784)<br><span class="mono">Reconstruction loss (MSE): ~{round(0.08*(16/bn)**0.6,4)}</span>', C)
        c1,c2 = st.columns(2, gap="large")
        with c1:
            st.markdown(f'<div style="font-size:0.78rem;color:{C};font-weight:600;margin-bottom:6px">Original MNIST images</div>', unsafe_allow_html=True)
            f = st.file_uploader("", type=["png","jpg"], key="p6_orig")
            if f: st.image(f, use_container_width=True)
        with c2:
            st.markdown(f'<div style="font-size:0.78rem;color:{C};font-weight:600;margin-bottom:6px">Reconstructed images</div>', unsafe_allow_html=True)
            f2 = st.file_uploader("", type=["png","jpg"], key="p6_recon")
            if f2: st.image(f2, use_container_width=True)

    with tab_vae:
        sec("Reparameterization trick", C)
        rb("Core idea", "VAE encoder outputs <strong>μ (mean)</strong> and <strong>log σ² (variance)</strong> instead of a fixed vector.<br>Sampling: <span class='mono'>z = μ + σ × ε</span> where ε ~ N(0,1) — makes sampling differentiable.", C)
        sec("KL loss vs reconstruction loss", C)
        beta = st.slider("β (KL weight)", 0.1, 5.0, 1.0, 0.1, key="p6_beta")
        rl = round(120 - beta*8, 1); kl = round(18 + beta*12, 1)
        train_bar("Reconstruction loss", min(98, int(rl/1.5)), C)
        train_bar("KL divergence", min(98, int(kl*1.2)), "#a78bfa")
        rb("Total loss", f"<span class='mono'>{rl} + {beta} × {kl} = {round(rl+beta*kl,1)}</span><br>Higher β → smoother latent space, blurrier reconstructions.", C)
        sec("Upload your VAE results", C)
        c1,c2,c3 = st.columns(3, gap="medium")
        for col, label, key in zip([c1,c2,c3],["2D Latent Space","Reconstruction","Interpolation"],["p6_lat","p6_vr","p6_int"]):
            with col:
                st.markdown(f'<div style="font-size:0.75rem;color:{C};font-weight:600;margin-bottom:6px">{label}</div>', unsafe_allow_html=True)
                ff = st.file_uploader("", type=["png","jpg"], key=key)
                if ff: st.image(ff, use_container_width=True)

# ════════════════════════════════════════════════════════════════
#  P7 – FINE-TUNING
# ════════════════════════════════════════════════════════════════
def page_p7():
    back_btn()
    C = "#8b5cf6"
    module_hero("07","Fine-tuning a Small Language Model","MSPA-3 · distilGPT-2 · AG News / IMDB",
        "Adapt a pre-trained language model to a specific domain. Compare base model vs fine-tuned outputs side-by-side.", C, "◇")

    sec("Training configuration", C)
    c1,c2,c3,c4 = st.columns(4)
    with c1: ds = st.selectbox("Dataset",["AG News","IMDB Reviews","Custom"],key="p7_ds")
    with c2: ep = st.slider("Epochs",1,10,3,key="p7_ep")
    with c3: lr = st.select_slider("Learning rate",["1e-5","2e-5","5e-5","1e-4"],value="2e-5",key="p7_lr")
    with c4: bs = st.slider("Batch size",4,32,8,key="p7_bs")
    chips(f"distilGPT-2 · 82M params",f"Dataset: {ds}",f"Epochs: {ep}",f"LR: {lr}",f"Batch: {bs}", color=C)

    sec("Training simulation", C)
    if st.button("Run fine-tuning", key="p7_run", use_container_width=True):
        prog = st.progress(0); disp = st.empty()
        total = ep * 20
        for step in range(1, total+1):
            prog.progress(int(step/total*100))
            loss = round(3.8*math.exp(-step*0.04)+0.85+random.gauss(0,0.05), 4)
            if step%4==0 or step==total:
                e_now = math.ceil(step/20)
                disp.markdown(f'<div class="rb" style="--c:{C}"><div class="rb-label">Epoch {e_now}/{ep} · Step {step}/{total}</div><div class="rb-body"><span class="mono">loss: {loss}</span></div></div>', unsafe_allow_html=True)
                time.sleep(0.04)
        rb("✓ Complete", f"Final loss: ~0.92 · Perplexity: 38 → 12 · Steps: {total}", C)

    sec("Before vs after", C)
    prompt = st.text_input("Test prompt", "The latest technology news reveals", key="p7_pmt")
    c1,c2 = st.columns(2, gap="large")
    with c1:
        st.markdown(f'<div style="font-size:0.75rem;color:#3a4a5e;font-weight:600;margin-bottom:6px;text-transform:uppercase;letter-spacing:1.5px">Base model</div>', unsafe_allow_html=True)
        rb("distilGPT-2 output", "…that the most popular games are available for free on the internet and many people enjoy playing online with friends.", "#3a4a5e")
    with c2:
        st.markdown(f'<div style="font-size:0.75rem;color:{C};font-weight:600;margin-bottom:6px;text-transform:uppercase;letter-spacing:1.5px">Fine-tuned on {ds}</div>', unsafe_allow_html=True)
        rb("Fine-tuned output", "…a major breakthrough in quantum computing, as researchers announced a 1,000-qubit processor that could revolutionise drug discovery.", C)

    sec("Upload your results", C)
    c1,c2 = st.columns(2, gap="large")
    with c1:
        st.markdown(f'<div style="font-size:0.75rem;color:{C};font-weight:600;margin-bottom:6px">Loss curve</div>', unsafe_allow_html=True)
        f = st.file_uploader("", type=["png","jpg"], key="p7_lc")
        if f: st.image(f, use_container_width=True)
    with c2:
        st.markdown(f'<div style="font-size:0.75rem;color:{C};font-weight:600;margin-bottom:6px">Output comparison</div>', unsafe_allow_html=True)
        f2 = st.file_uploader("", type=["png","jpg"], key="p7_oc")
        if f2: st.image(f2, use_container_width=True)

# ════════════════════════════════════════════════════════════════
#  P8 – LANGCHAIN & RAG
# ════════════════════════════════════════════════════════════════
def page_p8():
    back_btn()
    C = "#10b981"
    module_hero("08","LangChain & RAG","MSPA-3 · Templates · Chains · Embeddings · Retrieval",
        "Walk through all 8 LangChain sub-tasks — from simple prompt templates to a full Retrieval-Augmented Generation pipeline.", C, "◑")

    STEPS = {
        "a) Prompt Templates":    ("Create reusable prompts with {variable} placeholders.", 'PromptTemplate(input_variables=["topic"],\n    template="Explain {topic} simply.")', "Template created · Variables: ['topic']"),
        "b) Generate Responses":  ("Pipe the template into an LLM via LCEL.", "chain = prompt | llm\nresponse = chain.invoke({'topic': 'attention'})", "Response: 'Attention allows the model to weigh token importance…'"),
        "c) LLM Chains":          ("Chain multiple calls: summarise → headline.", "chain1 = LLMChain(llm=llm, prompt=p1, output_key='summary')\nSeqChain(chains=[chain1, chain2]).run(article)", "Pipeline executed in 1.8s — 3 steps"),
        "d) Multi-step Workflows":("Conditional routing based on input category.", "router = MultiPromptChain(destination_chains={'tech': c1, 'news': c2})", "'quantum computing' → tech chain → detailed output"),
        "e) Document Loading":    ("Load PDFs, text files, and web pages.", "PyPDFLoader('notes.pdf').load_and_split()\n# 14 pages → 28 chunks", "14 pages loaded · 28 chunks (avg 420 tokens)"),
        "f) Document QA":         ("Ask questions over loaded documents.", "qa = RetrievalQA.from_chain_type(llm, retriever=db.as_retriever())\nqa.run('What is the main topic?')", "Answer: 'The document covers transformer architecture and BERT pre-training.'"),
        "g) Embeddings & Vector": ("Embed chunks into vectors, store in FAISS.", "db = FAISS.from_documents(chunks, OpenAIEmbeddings())\ndb.save_local('faiss_index')", "28 chunks embedded (1536-dim) · Index saved"),
        "h) RAG Pipeline":        ("Full end-to-end: Load → Split → Embed → Retrieve → Generate.", "# Load → chunk → embed → FAISS → retrieve → inject → LLM", "Top-3 chunks retrieved · Answer generated with grounding"),
    }

    sel = st.selectbox("Select step", list(STEPS.keys()), key="p8_sel")
    desc, code, result = STEPS[sel]
    rb(f"Step: {sel}", desc, C)
    st.code(code, language="python")
    if st.button("Execute step", key="p8_run", use_container_width=True):
        with st.spinner(""):
            time.sleep(0.9)
        rb("✓ Output", result, C)

    if "RAG" in sel:
        sec("RAG pipeline flow", C)
        nodes = [("📄","PDF"), ("✂","Chunks"), ("🔢","Embed"), ("🗄","FAISS"), ("🔍","Retrieve"), ("📝","Prompt"), ("💬","Answer")]
        nc = st.columns(len(nodes)*2-1)
        for i,(icon,label) in enumerate(nodes):
            with nc[i*2]:
                st.markdown(f'<div class="pipe-node" style="border-color:{C}33"><div>{icon}</div><div style="font-size:0.72rem;color:#4a5568;margin-top:2px">{label}</div></div>', unsafe_allow_html=True)
            if i<len(nodes)-1:
                with nc[i*2+1]:
                    st.markdown(f'<div style="text-align:center;color:{C}33;font-size:1rem;padding-top:14px">→</div>', unsafe_allow_html=True)
        sec("Live RAG query", C)
        q = st.text_input("Ask a question:", "What is multi-head attention?", key="p8_q")
        if st.button("Query RAG", key="p8_qbtn", use_container_width=True):
            with st.spinner("Retrieving & generating…"):
                time.sleep(1.5)
            rb("Retrieved chunks", "Chunk 1 (score 0.92): 'Attention allows the model to focus on relevant parts…'\nChunk 2 (score 0.88): 'Multi-head attention runs h parallel attention functions…'", C)
            rb("Answer", f"Based on your documents: Multi-head attention enables the model to jointly attend to information from different representation subspaces, capturing richer patterns than a single attention head.", C)

    with st.expander("Upload your LangChain screenshots"):
        f = st.file_uploader("", type=["png","jpg"], key="p8_up")
        if f: st.image(f, use_container_width=True)

# ════════════════════════════════════════════════════════════════
#  P9 – CHATBOT WITH MEMORY
# ════════════════════════════════════════════════════════════════
def page_p9():
    back_btn()
    C = "#0ea5e9"
    module_hero("09","Chatbot with Memory","MSPA-3 · ConversationBufferMemory · LangChain",
        "A live chatbot that remembers everything said in this session. Tell it your name — ask later and it recalls.", C, "◒")

    mem_type = st.radio("Memory type", ["ConversationBufferMemory","ConversationSummaryMemory"], key="p9_mem", horizontal=True)

    if "p9_history" not in st.session_state:
        st.session_state.p9_history = []
        st.session_state.p9_facts = {}

    # Chat display
    st.markdown(f'<div style="background:#08080f;border:1px solid #141420;border-radius:12px;padding:1.2rem;min-height:240px;max-height:380px;overflow-y:auto;margin-bottom:1rem">', unsafe_allow_html=True)
    if not st.session_state.p9_history:
        st.markdown(f'<div style="color:#1e2535;text-align:center;padding:3rem;font-size:0.9rem">Start the conversation below</div>', unsafe_allow_html=True)
    for msg in st.session_state.p9_history:
        if msg["role"] == "user":
            st.markdown(f'<div style="text-align:right;margin:5px 0"><span style="background:{C};color:#fff;padding:7px 14px;border-radius:12px 12px 2px 12px;font-size:0.9rem;display:inline-block;max-width:75%">{msg["content"]}</span></div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div style="text-align:left;margin:5px 0"><span style="background:#0f1520;border:1px solid #1e2535;color:#94a3b8;padding:7px 14px;border-radius:12px 12px 12px 2px;font-size:0.9rem;display:inline-block;max-width:75%">{msg["content"]}</span></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    def smart_reply(txt, history, facts):
        t = txt.lower()
        if "my name is" in t:
            name = txt.split("my name is")[-1].strip().split()[0].rstrip(".,!")
            facts["name"] = name
            return f"Nice to meet you, {name}! I'll remember that."
        if "i am from" in t or "i'm from" in t:
            place = txt.split("from")[-1].strip().rstrip(".,!")
            facts["place"] = place
            return f"Got it — you're from {place}. Noted!"
        if "i like" in t or "i love" in t:
            thing = txt.split("like" if "like" in t else "love")[-1].strip().rstrip(".,!")
            facts["interest"] = thing
            return f"I've noted that you enjoy {thing}!"
        if "what" in t and "name" in t:
            return f"Your name is {facts['name']}!" if "name" in facts else "You haven't told me your name yet."
        if "where" in t and ("from" in t or "i am" in t):
            return f"You told me you're from {facts['place']}." if "place" in facts else "You haven't mentioned where you're from."
        if "remember" in t or "recall" in t or "earlier" in t:
            prev = [m for m in history if m["role"]=="user"]
            if len(prev)>1: return f"You earlier said: '{prev[-2]['content']}'. I have {len(history)} messages in memory."
        if any(g in t for g in ["hello","hi","hey"]):
            return f"Hello{', ' + facts['name'] + '!' if 'name' in facts else '!'} How can I help?"
        return f"Understood! Memory holds {len(history)+1} messages.{' I know you as ' + facts['name'] + '.' if 'name' in facts else ''}"

    ci, cs = st.columns([5,1])
    with ci: user_msg = st.text_input("", placeholder="Try: 'My name is Riya' — then later ask 'What's my name?'", key="p9_in", label_visibility="collapsed")
    with cs: send = st.button("Send", key="p9_send", use_container_width=True)

    if send and user_msg.strip():
        st.session_state.p9_history.append({"role":"user","content":user_msg})
        reply = smart_reply(user_msg, st.session_state.p9_history, st.session_state.p9_facts)
        time.sleep(0.25)
        st.session_state.p9_history.append({"role":"assistant","content":reply})
        st.rerun()

    c1,c2 = st.columns([2,3])
    with c1:
        if st.button("Clear conversation", key="p9_clr"):
            st.session_state.p9_history = []; st.session_state.p9_facts = {}; st.rerun()
    with c2:
        chips(f"Messages in memory: {len(st.session_state.p9_history)}", f"Facts stored: {len(st.session_state.p9_facts)}", color=C)

    if "Summary" in mem_type and st.session_state.p9_history:
        rb("Compressed summary (ConversationSummaryMemory)",
           f"The conversation has {len(st.session_state.p9_history)//2} turns. "
           + (f"User is {st.session_state.p9_facts.get('name','unknown')}. " if st.session_state.p9_facts else "")
           + "Topics: introductions, Q&A.", C)

    sec("LangChain implementation", C)
    st.code("from langchain.memory import ConversationBufferMemory\nfrom langchain.chains import ConversationChain\nfrom langchain_openai import ChatOpenAI\n\nmemory = ConversationBufferMemory()\nchain  = ConversationChain(llm=ChatOpenAI(), memory=memory)\n\nchain.predict(input='Hi, my name is Riya!')\nchain.predict(input='What is my name?')  # → 'Your name is Riya!'", language="python")

    with st.expander("Upload your chatbot screenshots"):
        f = st.file_uploader("", type=["png","jpg"], key="p9_up")
        if f: st.image(f, use_container_width=True)

# ════════════════════════════════════════════════════════════════
#  ROUTER
# ════════════════════════════════════════════════════════════════
if "page" not in st.session_state:
    st.session_state.page = "home"

PAGES = {
    "home": page_home,
    "p1": page_p1, "p2": page_p2, "p3": page_p3,
    "p4": page_p4, "p5": page_p5, "p6": page_p6,
    "p7": page_p7, "p8": page_p8, "p9": page_p9,
}

PAGES[st.session_state.page]()
