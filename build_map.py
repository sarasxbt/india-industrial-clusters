import json

with open("clusters.json", "r", encoding="utf-8") as f:
    clusters = json.load(f)

def normalize_sector(raw):
    r = raw.lower()
    if any(x in r for x in ["pharma","drug","api","biotech","life science","medicine","health","medical"]): return "Pharmaceuticals & Biotech"
    if any(x in r for x in ["automotive","auto","vehicle","ev","electric vehicle","two-wheel","bicycle"]): return "Automotive & EV"
    if any(x in r for x in ["it","software","ites","bpo","digital","tech","space","semiconductor","electronic"]): return "IT, Electronics & Space"
    if any(x in r for x in ["textile","garment","handloom","weav","knitwear","saree","silk","cotton fabric","apparel","powerloom","loom","dyeing","embroidery"]): return "Textiles & Garments"
    if any(x in r for x in ["handicraft","craft","art","toy","jewel","gem","pearl","bead","pottery","ceramic","glass","woodcraft","furniture","leather good","cutlery","lock","brass","metal art","incense","fragrance","aroma"]): return "Handicrafts, Gems & Artisan"
    if any(x in r for x in ["steel","iron","metal","foundry","forging","aluminum","aluminium","copper","zinc","alloy","sponge","billet","casting"]): return "Steel, Metals & Mining"
    if any(x in r for x in ["chemical","pharma chemical","petrochemical","fertilizer","fertiliser","polymer","plastics","paint","dye","pigment","salt","rubber","oil refin"]): return "Chemicals & Petrochemicals"
    if any(x in r for x in ["agri","food process","agriculture","cashew","tea","spice","chilli","sugar","dairy","rice","turmeric","grape","cotton","tobacco","mango","horticulture","organic farm","bamboo","coir","jute","natural fibre","forest"]): return "Agri-Processing & Food"
    if any(x in r for x in ["engineering","machine","tool","pump","valve","instrument","precision","lathe","gear","bearing","fastener","boiler","fabricat","welding","scientific"]): return "Engineering & Machinery"
    if any(x in r for x in ["port","logistic","shipping","transport","rail","cargo","warehouse","multimodal","free trade"]): return "Ports, Logistics & Trade"
    if any(x in r for x in ["defense","defence","aerospace","shipbuild","naval","military","space","rocket","satellite","isro"]): return "Defence & Aerospace"
    if any(x in r for x in ["tourism","religious","pilgrim","heritage","education","coaching","wellness"]): return "Tourism, Education & Services"
    if any(x in r for x in ["energy","solar","wind","renewable","power","coal","oil","gas","nuclear","mining"]): return "Energy & Mining"
    return "Other Industries"

SECTOR_COLORS = {
    "Pharmaceuticals & Biotech":     "#06b6d4",
    "Automotive & EV":               "#f97316",
    "IT, Electronics & Space":       "#818cf8",
    "Textiles & Garments":           "#f472b6",
    "Handicrafts, Gems & Artisan":   "#fbbf24",
    "Steel, Metals & Mining":        "#94a3b8",
    "Chemicals & Petrochemicals":    "#34d399",
    "Agri-Processing & Food":        "#86efac",
    "Engineering & Machinery":       "#60a5fa",
    "Ports, Logistics & Trade":      "#fb923c",
    "Defence & Aerospace":           "#f87171",
    "Tourism, Education & Services": "#e879f9",
    "Energy & Mining":               "#facc15",
    "Other Industries":              "#cbd5e1",
}

SECTOR_ICONS = {
    "Pharmaceuticals & Biotech":     "💊",
    "Automotive & EV":               "🚗",
    "IT, Electronics & Space":       "💻",
    "Textiles & Garments":           "🧵",
    "Handicrafts, Gems & Artisan":   "💎",
    "Steel, Metals & Mining":        "⚙️",
    "Chemicals & Petrochemicals":    "🧪",
    "Agri-Processing & Food":        "🌾",
    "Engineering & Machinery":       "🔧",
    "Ports, Logistics & Trade":      "🚢",
    "Defence & Aerospace":           "🛡️",
    "Tourism, Education & Services": "🏛️",
    "Energy & Mining":               "⚡",
    "Other Industries":              "🏭",
}

for c in clusters:
    c["sector"] = normalize_sector(c["category"])
    c["sector_color"] = SECTOR_COLORS[c["sector"]]
    c["sector_icon"]  = SECTOR_ICONS[c["sector"]]

states  = sorted(set(c["location"]["state"] for c in clusters))
sectors = sorted(SECTOR_COLORS.keys())
states_opts  = "\n".join(f'<option value="{s}">{s}</option>' for s in states)
sector_opts  = "\n".join(f'<option value="{s}">{s}</option>' for s in sectors)
legend_items = "\n".join(
    f'<button class="leg-btn" data-sector="{s}" style="--sc:{c}">'
    f'<span class="leg-dot"></span>'
    f'<span class="leg-icon">{SECTOR_ICONS[s]}</span>'
    f'<span class="leg-txt">{s}</span>'
    f'<span class="leg-count" data-sector="{s}">0</span>'
    f'</button>'
    for s, c in SECTOR_COLORS.items()
)

clusters_js = json.dumps(clusters, ensure_ascii=False)
colors_js   = json.dumps(SECTOR_COLORS, ensure_ascii=False)
icons_js    = json.dumps(SECTOR_ICONS, ensure_ascii=False)

HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>India Industrial Clusters — Interactive Map</title>
<meta name="description" content="Explore {len(clusters)} industrial clusters across all states of India — their products, trading partners, synergies, and histories.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;0,9..40,800;1,9..40,400&family=DM+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<link rel="stylesheet" href="https://unpkg.com/leaflet.markercluster@1.5.3/dist/MarkerCluster.css">
<style>
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}

/* ═══ TOKENS ═══════════════════════════════════════════════════════════ */
:root{{
  --bg:#080c14;
  --glass:rgba(10,14,22,0.88);
  --glass-light:rgba(255,255,255,0.95);
  --border-d:rgba(255,255,255,0.08);
  --border-l:rgba(0,0,0,0.07);
  --text-d:#e8edf5;
  --text-l:#0f172a;
  --muted-d:rgba(255,255,255,0.42);
  --muted-l:#6b7280;
  --accent:#6366f1;
  --accent-glow:rgba(99,102,241,0.35);
  --panel-w:420px;
  --topbar-h:62px;
  --filterbar-h:48px;
  --chrome-h:110px;
  --radius-sm:8px;
  --radius-md:14px;
  --radius-lg:20px;
  --shadow-popup:0 20px 60px rgba(0,0,0,0.28),0 4px 16px rgba(0,0,0,0.14);
  --shadow-panel:0 0 60px rgba(0,0,0,0.2);
}}
html,body{{height:100%;font-family:'DM Sans',sans-serif;background:var(--bg);overflow:hidden;-webkit-font-smoothing:antialiased;}}

/* ═══ TOPBAR ════════════════════════════════════════════════════════════ */
#topbar{{
  position:fixed;top:0;left:0;right:0;z-index:1100;height:var(--topbar-h);
  background:var(--glass);backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);
  border-bottom:1px solid var(--border-d);
  display:flex;align-items:center;padding:0 20px;gap:16px;
}}
#brand{{display:flex;align-items:center;gap:11px;flex-shrink:0;}}
#brand-icon{{
  width:36px;height:36px;border-radius:10px;
  background:linear-gradient(135deg,#6366f1 0%,#8b5cf6 100%);
  display:flex;align-items:center;justify-content:center;font-size:18px;
  box-shadow:0 4px 16px rgba(99,102,241,0.4);
}}
#brand-text{{line-height:1.1;}}
#brand-title{{font-size:14px;font-weight:700;color:var(--text-d);letter-spacing:-0.2px;}}
#brand-sub{{font-size:11px;color:var(--muted-d);font-weight:400;margin-top:1px;}}
#topbar-flex{{flex:1;}}
#search-wrap{{position:relative;}}
#search-ico{{position:absolute;left:10px;top:50%;transform:translateY(-50%);color:var(--muted-d);font-size:13px;pointer-events:none;}}
#search{{
  font-family:'DM Sans',sans-serif;background:rgba(255,255,255,0.06);
  border:1px solid rgba(255,255,255,0.1);color:#fff;font-size:13px;font-weight:400;
  padding:8px 14px 8px 32px;border-radius:10px;width:250px;outline:none;
  transition:all .2s;
}}
#search::placeholder{{color:var(--muted-d);}}
#search:focus{{background:rgba(255,255,255,0.09);border-color:rgba(99,102,241,0.6);box-shadow:0 0 0 3px rgba(99,102,241,0.15);}}
#count-pill{{
  font-size:11px;font-weight:700;color:#818cf8;
  background:rgba(99,102,241,0.12);border:1px solid rgba(99,102,241,0.25);
  padding:5px 12px;border-radius:20px;white-space:nowrap;flex-shrink:0;
  font-family:'DM Mono',monospace;letter-spacing:.3px;
}}

/* MAP STYLE SWITCHER */
#map-style-switcher{{
  display:flex;gap:4px;background:rgba(255,255,255,0.06);
  border:1px solid rgba(255,255,255,0.1);border-radius:10px;padding:3px;flex-shrink:0;
}}
.ms-btn{{
  font-family:'DM Sans',sans-serif;background:none;border:none;
  color:var(--muted-d);font-size:11px;font-weight:600;
  padding:5px 10px;border-radius:7px;cursor:pointer;
  transition:all .2s;white-space:nowrap;display:flex;align-items:center;gap:4px;
}}
.ms-btn:hover{{color:#fff;}}
.ms-btn.active{{background:rgba(255,255,255,0.12);color:#fff;}}

/* ═══ FILTER BAR ════════════════════════════════════════════════════════ */
#filterbar{{
  position:fixed;top:var(--topbar-h);left:0;right:0;z-index:1090;
  height:var(--filterbar-h);
  background:rgba(8,12,20,0.92);backdrop-filter:blur(16px);
  border-bottom:1px solid var(--border-d);
  display:flex;align-items:center;padding:0 20px;gap:10px;
  overflow-x:auto;scrollbar-width:none;
}}
#filterbar::-webkit-scrollbar{{display:none;}}
.fl{{font-size:10px;font-weight:700;color:var(--muted-d);text-transform:uppercase;letter-spacing:.6px;white-space:nowrap;}}
.fsel{{
  font-family:'DM Sans',sans-serif;
  background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.1);
  color:#fff;font-size:12px;font-weight:500;padding:5px 10px;border-radius:8px;
  outline:none;cursor:pointer;white-space:nowrap;flex-shrink:0;
  transition:border .2s;
}}
.fsel option{{background:#1e2a3a;color:#fff;}}
.fsel:focus{{border-color:rgba(99,102,241,0.5);}}
.fdiv{{width:1px;height:18px;background:var(--border-d);flex-shrink:0;}}
#state-boundary-toggle{{
  display:flex;align-items:center;gap:6px;cursor:pointer;white-space:nowrap;
  flex-shrink:0;
}}
#state-boundary-toggle input{{accent-color:#6366f1;cursor:pointer;}}
#state-boundary-toggle span{{font-size:11px;color:var(--muted-d);font-weight:600;}}
#reset-btn{{
  font-family:'DM Sans',sans-serif;background:none;
  border:1px solid rgba(255,255,255,0.1);color:var(--muted-d);
  font-size:11px;font-weight:600;padding:5px 12px;border-radius:8px;
  cursor:pointer;white-space:nowrap;flex-shrink:0;transition:all .2s;
}}
#reset-btn:hover{{border-color:rgba(255,255,255,0.28);color:#fff;}}

/* ═══ MAP ═══════════════════════════════════════════════════════════════ */
#map{{position:fixed;top:var(--chrome-h);left:0;right:0;bottom:0;z-index:1;}}

/* ═══ CLUSTER MARKERS ═══════════════════════════════════════════════════ */
.pm{{
  display:flex;flex-direction:column;align-items:center;
  transform:translate(-50%,-100%);cursor:pointer;
}}
.pm-bubble{{
  background:#fff;border-radius:10px;
  padding:5px 10px;display:flex;align-items:center;gap:6px;
  box-shadow:0 3px 14px rgba(0,0,0,0.22);
  border:2px solid transparent;max-width:155px;
  transition:transform .15s,box-shadow .15s;
}}
.pm:hover .pm-bubble{{transform:translateY(-2px);box-shadow:0 8px 24px rgba(0,0,0,0.3);}}
.pm-dot{{width:8px;height:8px;border-radius:50%;flex-shrink:0;}}
.pm-label{{
  font-size:11px;font-weight:600;color:#0f172a;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:118px;
  line-height:1.2;
}}
.pm-sector{{
  font-size:9px;font-weight:500;color:#6b7280;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:118px;
}}
.pm-tail{{width:2px;height:7px;border-radius:1px;margin-top:-1px;opacity:.55;}}

/* cluster group icons */
.mc-icon{{
  border-radius:50%;display:flex;align-items:center;justify-content:center;
  font-family:'DM Sans',sans-serif;font-weight:700;
}}

/* ═══ POPUP CARD ════════════════════════════════════════════════════════ */
#popup{{
  position:fixed;z-index:1200;width:330px;
  background:#fff;border-radius:20px;
  box-shadow:var(--shadow-popup);
  transform:scale(0.94) translateY(6px);opacity:0;pointer-events:none;
  transition:opacity .22s cubic-bezier(.4,0,.2,1), transform .22s cubic-bezier(.4,0,.2,1);
  overflow:hidden;
}}
#popup.show{{opacity:1;pointer-events:all;transform:scale(1) translateY(0);}}

/* top accent strip */
#popup-strip{{height:4px;width:100%;}}

#popup-head{{padding:16px 16px 12px;border-bottom:1px solid #f1f5f9;position:relative;}}
#popup-badge{{
  display:inline-flex;align-items:center;gap:4px;
  font-size:9px;font-weight:800;text-transform:uppercase;letter-spacing:.7px;
  padding:3px 8px;border-radius:6px;margin-bottom:7px;
}}
#popup-title{{font-size:15px;font-weight:700;color:#0f172a;line-height:1.25;margin-bottom:3px;}}
#popup-loc{{font-size:11px;color:#6b7280;margin-bottom:0;}}
#popup-x{{
  position:absolute;top:12px;right:12px;
  width:26px;height:26px;border-radius:8px;background:#f8fafc;border:1px solid #e5e7eb;
  cursor:pointer;display:flex;align-items:center;justify-content:center;
  font-size:12px;color:#9ca3af;transition:all .15s;
}}
#popup-x:hover{{background:#f1f5f9;color:#374151;}}

/* stats row */
#popup-kpis{{display:flex;border-bottom:1px solid #f1f5f9;}}
.pkpi{{flex:1;padding:10px 8px;text-align:center;border-right:1px solid #f1f5f9;}}
.pkpi:last-child{{border-right:none;}}
.pkpi-v{{font-size:12px;font-weight:700;color:#0f172a;line-height:1;font-family:'DM Mono',monospace;}}
.pkpi-l{{font-size:9px;color:#9ca3af;font-weight:600;text-transform:uppercase;letter-spacing:.4px;margin-top:3px;}}

/* products preview */
#popup-body{{padding:12px 14px 10px;}}
.stag-row{{display:flex;flex-wrap:wrap;gap:4px;}}
.stag{{
  font-size:10px;font-weight:500;background:#f8fafc;border:1px solid #e8ecf0;
  color:#374151;padding:3px 8px;border-radius:6px;
}}

/* CTA */
#popup-cta{{
  margin:0 14px 14px;
  display:flex;gap:8px;
}}
#know-btn{{
  flex:1;font-family:'DM Sans',sans-serif;font-size:13px;font-weight:700;
  color:#fff;border:none;border-radius:10px;padding:10px;cursor:pointer;
  background:linear-gradient(135deg,#6366f1,#8b5cf6);
  box-shadow:0 4px 16px rgba(99,102,241,0.3);
  transition:all .18s;
}}
#know-btn:hover{{transform:translateY(-1px);box-shadow:0 6px 22px rgba(99,102,241,0.4);}}

/* ═══ DETAIL PANEL ══════════════════════════════════════════════════════ */
#panel{{
  position:fixed;top:var(--chrome-h);right:0;bottom:0;z-index:1150;
  width:var(--panel-w);
  background:#fff;border-left:1px solid #e5e7eb;
  transform:translateX(100%);
  transition:transform .34s cubic-bezier(.4,0,.2,1);
  display:flex;flex-direction:column;overflow:hidden;
  box-shadow:var(--shadow-panel);
}}
#panel.open{{transform:translateX(0);}}

/* panel accent bar */
#panel-strip{{height:5px;width:100%;flex-shrink:0;}}

#panel-head{{
  padding:20px 20px 16px;border-bottom:1px solid #f1f5f9;
  flex-shrink:0;position:relative;
}}
#panel-close{{
  position:absolute;top:14px;right:14px;
  width:30px;height:30px;border-radius:9px;background:#f8fafc;border:1px solid #e5e7eb;
  cursor:pointer;display:flex;align-items:center;justify-content:center;
  font-size:13px;color:#9ca3af;transition:all .15s;
}}
#panel-close:hover{{background:#f1f5f9;color:#374151;}}
#panel-badge{{
  display:inline-flex;align-items:center;gap:5px;
  font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:.7px;
  padding:4px 10px;border-radius:7px;margin-bottom:9px;
}}
#panel-title{{font-size:20px;font-weight:800;color:#0f172a;line-height:1.2;margin-bottom:5px;}}
#panel-loc{{font-size:12px;color:#6b7280;display:flex;align-items:center;gap:3px;}}

/* kpi row in panel */
#panel-kpis{{
  display:grid;grid-template-columns:1fr 1fr 1fr;
  gap:0;border-bottom:1px solid #f1f5f9;background:#fff;flex-shrink:0;
}}
.ppkpi{{
  padding:12px 10px;text-align:center;
  border-right:1px solid #f1f5f9;
}}
.ppkpi:last-child{{border-right:none;}}
.ppkpi-v{{font-size:13px;font-weight:800;color:#0f172a;font-family:'DM Mono',monospace;}}
.ppkpi-l{{font-size:9px;color:#9ca3af;font-weight:600;text-transform:uppercase;letter-spacing:.4px;margin-top:3px;}}

/* panel body */
#panel-body{{flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:12px;}}
#panel-body::-webkit-scrollbar{{width:3px;}}
#panel-body::-webkit-scrollbar-thumb{{background:#e5e7eb;border-radius:2px;}}
#panel-body::-webkit-scrollbar-track{{background:transparent;}}

.sec{{background:#f8fafc;border:1px solid #f0f4f8;border-radius:13px;padding:14px;}}
.sec-label{{
  font-size:9px;font-weight:800;text-transform:uppercase;letter-spacing:.7px;
  color:#9ca3af;margin-bottom:9px;display:flex;align-items:center;gap:5px;
}}
.sec-label em{{font-size:14px;font-style:normal;}}
.sec-body{{font-size:13px;line-height:1.65;color:#374151;}}
.tags{{display:flex;flex-wrap:wrap;gap:5px;}}
.tag{{
  font-size:11px;font-weight:500;
  background:#fff;border:1px solid #e5e7eb;
  color:#374151;padding:4px 10px;border-radius:7px;
}}
.tag.accent{{border-color:var(--c,#6366f1);color:var(--c,#6366f1);}}
.synergy{{
  font-size:13px;line-height:1.72;color:#374151;
  border-left:3px solid var(--accent);padding-left:12px;
  font-style:italic;margin:0;
}}
.year-big{{
  font-size:36px;font-weight:800;letter-spacing:-2px;color:var(--accent);
  font-family:'DM Mono',monospace;line-height:1;
}}
.year-note{{font-size:11px;color:#9ca3af;margin-top:4px;}}
.scale-bar-wrap{{margin-top:8px;}}
.scale-bar-bg{{background:#f1f5f9;border-radius:4px;height:6px;overflow:hidden;}}
.scale-bar-fill{{height:100%;border-radius:4px;background:linear-gradient(90deg,#6366f1,#8b5cf6);}}
.scale-note{{font-size:10px;color:#9ca3af;margin-top:4px;}}
.fed-list{{display:flex;flex-direction:column;gap:6px;}}
.fed-item{{background:#fff;border:1px solid #e5e7eb;border-radius:9px;padding:9px 12px;}}
.fed-name{{font-size:12px;font-weight:700;color:#0f172a;margin-bottom:2px;}}
.fed-meta{{display:flex;align-items:center;gap:8px;margin-top:3px;flex-wrap:wrap;}}
.fed-type{{font-size:9px;font-weight:700;text-transform:uppercase;letter-spacing:.5px;color:#9ca3af;background:#f1f5f9;padding:2px 7px;border-radius:5px;}}
.fed-link{{font-size:11px;color:#6366f1;text-decoration:none;font-weight:600;}}
.fed-link:hover{{text-decoration:underline;}}
.pub-tag{{font-size:11px;font-weight:500;background:#fff8f0;border:1px solid #fed7aa;color:#c2410c;padding:4px 10px;border-radius:7px;}}

/* ═══ LEGEND ════════════════════════════════════════════════════════════ */
#legend{{
  position:fixed;bottom:20px;left:16px;z-index:1050;
  background:rgba(8,12,20,0.91);backdrop-filter:blur(14px);
  border:1px solid rgba(255,255,255,0.08);border-radius:16px;
  padding:14px;max-height:310px;overflow-y:auto;
  scrollbar-width:none;min-width:220px;
}}
#legend::-webkit-scrollbar{{display:none;}}
#leg-title{{
  font-size:9px;font-weight:800;text-transform:uppercase;letter-spacing:.7px;
  color:var(--muted-d);margin-bottom:10px;padding-bottom:8px;
  border-bottom:1px solid var(--border-d);
}}
.leg-btn{{
  display:flex;align-items:center;gap:7px;background:none;border:none;
  cursor:pointer;padding:4px 0;width:100%;text-align:left;
  transition:opacity .18s;border-radius:4px;
}}
.leg-btn:hover{{opacity:.72;}}
.leg-btn.active .leg-txt{{color:#fff;font-weight:600;}}
.leg-btn.active .leg-count{{background:rgba(255,255,255,0.15);}}
.leg-dot{{width:9px;height:9px;border-radius:50%;background:var(--sc);flex-shrink:0;}}
.leg-icon{{font-size:12px;}}
.leg-txt{{font-size:11px;color:rgba(255,255,255,0.65);flex:1;font-weight:400;}}
.leg-count{{
  font-size:9px;font-weight:700;color:rgba(255,255,255,0.4);
  background:rgba(255,255,255,0.08);padding:1px 5px;border-radius:4px;
  font-family:'DM Mono',monospace;
}}

/* ═══ STAT CHIPS ════════════════════════════════════════════════════════ */
#stats{{
  position:fixed;bottom:20px;right:16px;z-index:1050;
  display:flex;flex-direction:column;gap:6px;align-items:flex-end;
}}
.schip{{
  background:rgba(8,12,20,0.91);backdrop-filter:blur(14px);
  border:1px solid rgba(255,255,255,0.08);border-radius:10px;
  padding:8px 14px;display:flex;align-items:center;gap:10px;
}}
.schip-n{{font-size:19px;font-weight:800;color:#818cf8;font-family:'DM Mono',monospace;}}
.schip-l{{font-size:9px;font-weight:700;text-transform:uppercase;letter-spacing:.5px;color:rgba(255,255,255,0.35);}}

/* ═══ WELCOME ════════════════════════════════════════════════════════════ */
#welcome{{
  position:fixed;inset:0;z-index:3000;
  background:rgba(5,8,18,0.88);backdrop-filter:blur(10px);
  display:flex;align-items:center;justify-content:center;
  transition:opacity .4s;
}}
#welcome.gone{{opacity:0;pointer-events:none;}}
#wcard{{
  background:#fff;border-radius:28px;width:90%;max-width:480px;
  box-shadow:0 32px 100px rgba(0,0,0,0.35);padding:44px 40px;text-align:center;
  animation:cardUp .45s cubic-bezier(.4,0,.2,1) both;
}}
@keyframes cardUp{{from{{transform:translateY(20px);opacity:0}}to{{transform:none;opacity:1}}}}
#wcard-icon{{font-size:56px;display:block;margin-bottom:18px;}}
#wcard-title{{font-size:26px;font-weight:800;color:#0f172a;margin-bottom:10px;letter-spacing:-0.5px;}}
#wcard-sub{{font-size:14px;color:#6b7280;line-height:1.75;margin-bottom:28px;}}
#wcard-sub strong{{color:#0f172a;}}
.wstat{{display:inline-block;background:#f8fafc;border:1px solid #e5e7eb;border-radius:8px;padding:6px 14px;margin:3px;font-size:13px;font-weight:600;color:#0f172a;}}
#wbtn{{
  font-family:'DM Sans',sans-serif;font-size:15px;font-weight:700;
  background:linear-gradient(135deg,#6366f1,#8b5cf6);color:#fff;border:none;
  border-radius:14px;padding:15px 36px;cursor:pointer;width:100%;margin-top:10px;
  box-shadow:0 6px 24px rgba(99,102,241,0.4);transition:all .2s;
}}
#wbtn:hover{{transform:translateY(-2px);box-shadow:0 10px 32px rgba(99,102,241,0.5);}}

/* ─── Leaflet Overrides ─────────────────────────────────────────────── */
.leaflet-container{{background:#0a0f1c!important;}}
.leaflet-popup-content-wrapper,.leaflet-popup-tip{{display:none;}}
.leaflet-control-zoom a{{
  background:rgba(8,12,20,0.9)!important;border-color:rgba(255,255,255,0.12)!important;
  color:#fff!important;backdrop-filter:blur(8px);
}}
.leaflet-control-zoom a:hover{{background:rgba(30,42,60,0.95)!important;}}

/* cluster group */
.marker-cluster>div{{
  background:rgba(99,102,241,0.55)!important;
  color:#fff!important;font-weight:700!important;font-family:'DM Sans',sans-serif!important;
}}
.marker-cluster{{background:rgba(99,102,241,0.18)!important;}}

@media(max-width:640px){{
  :root{{--panel-w:100vw;}}
  #legend,#stats{{display:none;}}
  #popup{{width:calc(100vw - 28px);}}
  #map-style-switcher{{display:none;}}
}}
</style>
</head>
<body>

<!-- ═══ TOPBAR ═══════════════════════════════════════════════════════════ -->
<header id="topbar">
  <div id="brand">
    <div id="brand-icon">🏭</div>
    <div id="brand-text">
      <div id="brand-title">India's Industrial Clusters</div>
      <div id="brand-sub">What industries actually power India?</div>
    </div>
  </div>
  <div id="topbar-flex"></div>
  <div id="search-wrap">
    <span id="search-ico">🔍</span>
    <input id="search" type="text" placeholder="Search cluster, city, product…" autocomplete="off">
  </div>
  <div id="map-style-switcher">
    <button class="ms-btn active" data-style="dark">🌑 Dark</button>
    <button class="ms-btn" data-style="light">☀️ Light</button>
    <button class="ms-btn" data-style="topo">🗺 Terrain</button>
  </div>
  <div id="count-pill">Loading…</div>
</header>

<!-- ═══ FILTER BAR ════════════════════════════════════════════════════════ -->
<div id="filterbar">
  <span class="fl">State</span>
  <select id="f-state" class="fsel">
    <option value="">All States / UTs</option>
    {states_opts}
  </select>
  <div class="fdiv"></div>
  <span class="fl">Sector</span>
  <select id="f-sector" class="fsel">
    <option value="">All Sectors</option>
    {sector_opts}
  </select>
  <div class="fdiv"></div>
  <label id="state-boundary-toggle" title="Show state borders">
    <input type="checkbox" id="boundary-cb" checked>
    <span>State Boundaries</span>
  </label>
  <div class="fdiv"></div>
  <button id="reset-btn">✕ Reset</button>
</div>

<!-- ═══ MAP ════════════════════════════════════════════════════════════════ -->
<div id="map"></div>

<!-- ═══ POPUP CARD ════════════════════════════════════════════════════════ -->
<div id="popup">
  <div id="popup-strip"></div>
  <div id="popup-head">
    <button id="popup-x" onclick="hidePopup()">✕</button>
    <div id="popup-badge"></div>
    <div id="popup-title"></div>
    <div id="popup-loc"></div>
  </div>
  <div id="popup-kpis">
    <div class="pkpi"><div class="pkpi-v" id="pk-year"></div><div class="pkpi-l">Founded</div></div>
    <div class="pkpi"><div class="pkpi-v" id="pk-state"></div><div class="pkpi-l">State</div></div>
    <div class="pkpi"><div class="pkpi-v" id="pk-sector"></div><div class="pkpi-l">Broad Sector</div></div>
  </div>
  <div id="popup-body">
    <div style="font-size:9px;font-weight:800;text-transform:uppercase;letter-spacing:.6px;color:#9ca3af;margin-bottom:7px;">Products Made Here</div>
    <div class="stag-row" id="popup-prods"></div>
  </div>
  <div id="popup-cta">
    <button id="know-btn" onclick="openPanel()">Explore Full Profile →</button>
  </div>
</div>

<!-- ═══ DETAIL PANEL ══════════════════════════════════════════════════════ -->
<div id="panel">
  <div id="panel-strip"></div>
  <div id="panel-head">
    <button id="panel-close" onclick="closePanel()">✕</button>
    <div id="panel-badge"></div>
    <div id="panel-title"></div>
    <div id="panel-loc"></div>
  </div>
  <div id="panel-kpis">
    <div class="ppkpi"><div class="ppkpi-v" id="pp-year"></div><div class="ppkpi-l">Founded</div></div>
    <div class="ppkpi"><div class="ppkpi-v" id="pp-units"></div><div class="ppkpi-l">Approx Scale</div></div>
    <div class="ppkpi"><div class="ppkpi-v" id="pp-age"></div><div class="ppkpi-l">Age (Years)</div></div>
  </div>
  <div id="panel-body">
    <div class="sec">
      <div class="sec-label"><em>📅</em> Origin &amp; History</div>
      <div class="year-big" id="pp-year-big"></div>
      <div class="year-note" id="pp-year-note"></div>
    </div>
    <div class="sec">
      <div class="sec-label"><em>🏭</em> Products Made Here</div>
      <div class="tags" id="pp-products"></div>
    </div>
    <div class="sec" id="sec-all-sectors" style="display:none">
      <div class="sec-label"><em>🏗️</em> All Industries at this Cluster</div>
      <div class="tags" id="pp-all-sectors"></div>
    </div>
    <div class="sec">
      <div class="sec-label"><em>📊</em> Business Scale &amp; Market Size</div>
      <div class="sec-body" id="pp-scale"></div>
    </div>
    <div class="sec">
      <div class="sec-label"><em>🌐</em> Trading Partners &amp; Exported To</div>
      <div class="tags" id="pp-partners"></div>
    </div>
    <div class="sec">
      <div class="sec-label"><em>🔵</em> Private Players</div>
      <div class="tags" id="pp-private-players"></div>
    </div>
    <div class="sec" id="sec-public-players" style="display:none">
      <div class="sec-label"><em>🟡</em> Public / Govt Players</div>
      <div class="tags" id="pp-public-players"></div>
    </div>
    <div class="sec" id="sec-federations" style="display:none">
      <div class="sec-label"><em>🏛️</em> Federations &amp; Industry Bodies</div>
      <div class="fed-list" id="pp-federations"></div>
    </div>
    <div class="sec">
      <div class="sec-label"><em>🔗</em> Why This Cluster Exists — The Synergy Story</div>
      <p class="synergy" id="pp-synergy"></p>
    </div>
    <div class="sec">
      <div class="sec-label"><em>📍</em> Coordinates</div>
      <div class="sec-body" style="font-family:'DM Mono',monospace;font-size:12px;color:#6b7280;" id="pp-coords"></div>
    </div>
  </div>
</div>

<!-- ═══ LEGEND ════════════════════════════════════════════════════════════ -->
<div id="legend">
  <div id="leg-title">Sectors — click to filter</div>
  {legend_items}
</div>

<!-- ═══ STATS ═════════════════════════════════════════════════════════════ -->
<div id="stats">
  <div class="schip">
    <div class="schip-n" id="sc-n">{len(clusters)}</div>
    <div class="schip-l">Clusters Shown</div>
  </div>
  <div class="schip">
    <div class="schip-n" id="sc-s">38</div>
    <div class="schip-l">States / UTs</div>
  </div>
</div>

<!-- ═══ WELCOME ════════════════════════════════════════════════════════════ -->
<div id="welcome">
  <div id="wcard">
    <span id="wcard-icon">🏭</span>
    <div id="wcard-title">India's Industrial Clusters</div>
    <div id="wcard-sub">
      These clusters didn't come from policy documents.<br>
      They formed because <strong>proximity, shared suppliers, and word of mouth</strong>
      are more powerful than any government scheme.<br><br>
      <span class="wstat">🏭 {len(clusters)} Clusters</span>
      <span class="wstat">🗺 38 States &amp; UTs</span>
      <span class="wstat">⏳ 40+ Years Average</span>
    </div>
    <button id="wbtn" onclick="dismissWelcome()">Explore India's Industrial Map →</button>
  </div>
</div>

<!-- ═══ SCRIPTS ════════════════════════════════════════════════════════════ -->
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script src="https://unpkg.com/leaflet.markercluster@1.5.3/dist/leaflet.markercluster.js"></script>
<script>
'use strict';

const CLUSTERS      = {clusters_js};
const SECTOR_COLORS = {colors_js};
const SECTOR_ICONS  = {icons_js};
const TOTAL         = CLUSTERS.length;

// ── TILE LAYERS ──────────────────────────────────────────────────────────────
const TILES = {{
  dark: L.tileLayer(
    'https://{{s}}.basemaps.cartocdn.com/dark_all/{{z}}/{{x}}/{{y}}{{r}}.png',
    {{ attribution:'© OpenStreetMap © CARTO', subdomains:'abcd', maxZoom:18 }}
  ),
  light: L.tileLayer(
    'https://{{s}}.basemaps.cartocdn.com/light_all/{{z}}/{{x}}/{{y}}{{r}}.png',
    {{ attribution:'© OpenStreetMap © CARTO', subdomains:'abcd', maxZoom:18 }}
  ),
  topo: L.tileLayer(
    'https://tile.opentopomap.org/{{z}}/{{x}}/{{y}}.png',
    {{ attribution:'© OpenTopoMap (CC-BY-SA)', maxZoom:17 }}
  ),
}};

// India bounding box — hard-restrict the view
const INDIA_BOUNDS = L.latLngBounds([[6.5,68.1],[37.1,97.4]]);
const INDIA_CENTER = [22.5, 82.5];

const map = L.map('map', {{
  center: INDIA_CENTER,
  zoom: 5,
  minZoom: 4,
  maxZoom: 14,
  maxBounds: INDIA_BOUNDS,
  maxBoundsViscosity: 0.92,
  zoomControl: false,
}});
L.control.zoom({{ position:'bottomright' }}).addTo(map);
TILES.dark.addTo(map);

let currentStyle = 'dark';

// ── STATE BOUNDARIES ────────────────────────────────────────────────────────
let boundaryLayer = null;
const BOUNDARY_STYLE_DARK  = {{ color:'rgba(255,255,255,0.22)', weight:1, fill:false }};
const BOUNDARY_STYLE_LIGHT = {{ color:'rgba(0,0,0,0.22)', weight:1, fill:false }};
const BOUNDARY_STYLE_TOPO  = {{ color:'rgba(80,40,10,0.5)', weight:1, fill:false }};

async function loadBoundaries() {{
  try {{
    const r = await fetch('./India_States_GOI.geojson');
    const gj = await r.json();
    boundaryLayer = L.geoJSON(gj, {{
      style: getBoundaryStyle,
      onEachFeature(feature, layer) {{
        const name = feature.properties?.ST_NM || feature.properties?.NAME_1 || feature.properties?.st_nm || '';
        if (name) layer.bindTooltip(name, {{ className:'state-tip', sticky:true, direction:'center' }});
      }}
    }});
    if (document.getElementById('boundary-cb').checked) boundaryLayer.addTo(map);
  }} catch(e) {{
    // Fallback silently — boundaries are enhancement only
    console.warn('State boundaries could not load:', e.message);
  }}
}}
loadBoundaries();

function getBoundaryStyle() {{
  return currentStyle === 'dark' ? BOUNDARY_STYLE_DARK
       : currentStyle === 'light' ? BOUNDARY_STYLE_LIGHT
       : BOUNDARY_STYLE_TOPO;
}}

document.getElementById('boundary-cb').addEventListener('change', e => {{
  if (!boundaryLayer) return;
  e.target.checked ? boundaryLayer.addTo(map) : map.removeLayer(boundaryLayer);
}});

// ── MAP STYLE SWITCHER ────────────────────────────────────────────────────────
document.querySelectorAll('.ms-btn').forEach(btn => {{
  btn.addEventListener('click', () => {{
    const style = btn.dataset.style;
    if (style === currentStyle) return;
    map.removeLayer(TILES[currentStyle]);
    TILES[style].addTo(map);
    // Put boundaries on top if enabled
    if (boundaryLayer && map.hasLayer(boundaryLayer)) {{
      map.removeLayer(boundaryLayer);
    }}
    TILES[style].addTo(map);
    currentStyle = style;
    if (boundaryLayer) {{
      boundaryLayer.setStyle(getBoundaryStyle());
      if (document.getElementById('boundary-cb').checked) boundaryLayer.addTo(map);
    }}
    document.querySelectorAll('.ms-btn').forEach(b => b.classList.toggle('active', b === btn));
  }});
}});

// ── MARKER CLUSTER GROUP ──────────────────────────────────────────────────────
const clusterGroup = L.markerClusterGroup({{
  maxClusterRadius: 40,
  showCoverageOnHover: false,
  zoomToBoundsOnClick: true,
  iconCreateFunction(cluster) {{
    const n = cluster.getChildCount();
    const sz = n < 10 ? 34 : n < 50 ? 42 : 52;
    const opacity = n < 10 ? .5 : n < 50 ? .65 : .8;
    return L.divIcon({{
      html:`<div style="width:${{sz}}px;height:${{sz}}px;border-radius:50%;
                background:rgba(99,102,241,${{opacity}});
                border:2px solid rgba(139,92,246,0.75);
                display:flex;align-items:center;justify-content:center;
                font-size:${{n>99?10:12}}px;font-weight:700;color:#fff;
                font-family:'DM Sans',sans-serif;
                box-shadow:0 4px 18px rgba(99,102,241,${{opacity*.7}});">
              ${{n}}
           </div>`,
      className:'', iconSize:[sz,sz]
    }});
  }}
}});

// ── MARKERS ───────────────────────────────────────────────────────────────────
let allM = [];
let currentCluster = null;

function shortName(n){{ return n.length > 20 ? n.slice(0,18)+'…' : n; }}

// Sector count for legend
const sectorCount = {{}};
CLUSTERS.forEach(c => sectorCount[c.sector] = (sectorCount[c.sector]||0) + 1);
document.querySelectorAll('.leg-count').forEach(el => {{
  const s = el.dataset.sector;
  el.textContent = sectorCount[s] || 0;
}});

function buildMarker(c) {{
  const color = c.sector_color;
  const jitter = (Math.random() - .5) * .06;
  const lat = c.location.approx_lat;
  const lng = c.location.approx_lng + jitter;

  const icon = L.divIcon({{
    html:`<div class="pm">
            <div class="pm-bubble" style="border-color:${{color}}40;">
              <div class="pm-dot" style="background:${{color}};box-shadow:0 0 7px ${{color}}99;"></div>
              <div>
                <div class="pm-label">${{shortName(c.name)}}</div>
                <div class="pm-sector">${{c.sector_icon}} ${{c.sector.split(',')[0].split(' & ')[0]}}</div>
              </div>
            </div>
            <div class="pm-tail" style="background:${{color}};"></div>
          </div>`,
    className:'', iconSize:[160,50], iconAnchor:[80,50]
  }});

  const m = L.marker([lat, lng], {{ icon }});
  m.on('click', e => {{ L.DomEvent.stopPropagation(e); showPopup(c, e.containerPoint); }});
  m._data = c;
  return m;
}}

CLUSTERS.forEach(c => {{
  const m = buildMarker(c);
  allM.push({{ m, c }});
  clusterGroup.addLayer(m);
}});
map.addLayer(clusterGroup);
updateCount(TOTAL);

// ── POPUP ─────────────────────────────────────────────────────────────────────
const popup = document.getElementById('popup');

function showPopup(c, pt) {{
  currentCluster = c;
  const col = c.sector_color;

  // strip
  document.getElementById('popup-strip').style.background = col;

  // badge
  const badge = document.getElementById('popup-badge');
  badge.textContent = c.sector_icon + ' ' + c.sector;
  badge.style.cssText = `background:${{col}}1a;border:1px solid ${{col}}55;color:${{col}};font-size:9px;font-weight:800;text-transform:uppercase;letter-spacing:.7px;padding:3px 9px;border-radius:6px;margin-bottom:7px;display:inline-flex;align-items:center;gap:4px;`;

  document.getElementById('popup-title').textContent = c.name;
  document.getElementById('popup-loc').innerHTML = `📍 ${{c.location.city}}, ${{c.location.state}}`;

  const yr = (c.year_of_existence_origin||'').match(/\\d{{4}}/);
  document.getElementById('pk-year').textContent = yr ? yr[0] : '—';
  document.getElementById('pk-state').textContent = c.location.state.split(' ')[0].slice(0,9);
  document.getElementById('pk-sector').textContent = c.sector.split(',')[0].split(' & ')[0].slice(0,9);

  const prods = Array.isArray(c.products) ? c.products : [c.products];
  document.getElementById('popup-prods').innerHTML =
    prods.slice(0,4).map(p=>`<span class="stag">${{p}}</span>`).join('');

  // Position
  const mapEl = document.getElementById('map');
  const mx = mapEl.getBoundingClientRect();
  const cw = 330, approxH = 260;
  let left = pt.x + mx.left + 14;
  let top  = pt.y + mx.top  - approxH - 20;
  if (left + cw > window.innerWidth - 16) left = window.innerWidth - cw - 16;
  if (left < 16) left = 16;
  if (top < mx.top + 8) top = pt.y + mx.top + 24;
  popup.style.left = left+'px';
  popup.style.top  = top+'px';
  popup.classList.add('show');
}}

function hidePopup() {{
  popup.classList.remove('show');
  currentCluster = null;
}}
map.on('click', hidePopup);

// ── DETAIL PANEL ──────────────────────────────────────────────────────────────
const panel = document.getElementById('panel');

function openPanel() {{
  if (!currentCluster) return;
  const c = currentCluster;
  const col = c.sector_color;

  document.getElementById('panel-strip').style.background =
    `linear-gradient(90deg, ${{col}}, ${{col}}88)`;

  const badge = document.getElementById('panel-badge');
  badge.textContent = c.sector_icon + ' ' + c.sector;
  badge.style.cssText = `background:${{col}}1a;border:1px solid ${{col}}55;color:${{col}};font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:.7px;padding:4px 10px;border-radius:7px;margin-bottom:9px;display:inline-flex;align-items:center;gap:5px;`;

  document.getElementById('panel-title').textContent = c.name;
  document.getElementById('panel-loc').innerHTML = `📍 ${{c.location.city}}, ${{c.location.state}}`;

  const yr = (c.year_of_existence_origin||'').match(/\\d{{4}}/);
  const foundYear = yr ? parseInt(yr[0]) : null;
  const age = foundYear ? (2025 - foundYear) : '—';

  document.getElementById('pp-year').textContent = yr ? yr[0] : '—';
  document.getElementById('pp-units').textContent = '₹ Scale';
  document.getElementById('pp-age').textContent = typeof age === 'number' ? `~${{age}}yr` : '—';

  // year big
  document.getElementById('pp-year-big').textContent = yr ? yr[0] : '—';
  document.getElementById('pp-year-note').textContent = c.year_of_existence_origin || '';

  // products
  const prods = Array.isArray(c.products) ? c.products : [c.products];
  document.getElementById('pp-products').innerHTML = prods.map(p=>`<span class="tag">${{p}}</span>`).join('');

  // all sectors
  const allSectors = c.all_sectors && c.all_sectors.length ? c.all_sectors : [];
  const secAS = document.getElementById('sec-all-sectors');
  if (allSectors.length) {{
    secAS.style.display = '';
    document.getElementById('pp-all-sectors').innerHTML = allSectors.map(s=>`<span class="tag">${{s}}</span>`).join('');
  }} else {{
    secAS.style.display = 'none';
  }}

  document.getElementById('pp-scale').textContent = c.business_size_approx;

  // partners
  const ptrs = Array.isArray(c.major_trading_partners) ? c.major_trading_partners : [c.major_trading_partners];
  document.getElementById('pp-partners').innerHTML =
    ptrs.map(p=>`<span class="tag accent" style="--c:${{col}}">${{p}}</span>`).join('');

  // private players (new field, falls back to major_players)
  const privPlrs = c.private_sector_players && c.private_sector_players.length
    ? c.private_sector_players
    : (Array.isArray(c.major_players) ? c.major_players : [c.major_players]);
  document.getElementById('pp-private-players').innerHTML = privPlrs.map(p=>`<span class="tag">${{p}}</span>`).join('');

  // public players
  const pubPlrs = c.public_sector_players && c.public_sector_players.length ? c.public_sector_players : [];
  const secPub = document.getElementById('sec-public-players');
  if (pubPlrs.length) {{
    secPub.style.display = '';
    document.getElementById('pp-public-players').innerHTML = pubPlrs.map(p=>`<span class="pub-tag">${{p}}</span>`).join('');
  }} else {{
    secPub.style.display = 'none';
  }}

  // federations
  const feds = c.federations && c.federations.length ? c.federations : [];
  const secFed = document.getElementById('sec-federations');
  if (feds.length) {{
    secFed.style.display = '';
    document.getElementById('pp-federations').innerHTML = feds.map(fed => {{
      const link = fed.website
        ? `<a class="fed-link" href="${{fed.website}}" target="_blank" rel="noopener">${{fed.website.replace(/^https?:\\/\\//, '')}} ↗</a>`
        : '';
      return `<div class="fed-item">
        <div class="fed-name">${{fed.name}}</div>
        <div class="fed-meta">
          ${{fed.type ? `<span class="fed-type">${{fed.type}}</span>` : ''}}
          ${{link}}
        </div>
      </div>`;
    }}).join('');
  }} else {{
    secFed.style.display = 'none';
  }}

  document.getElementById('pp-synergy').textContent = c.cluster_synergies;

  document.getElementById('pp-coords').textContent =
    `Lat ${{c.location.approx_lat.toFixed(4)}}°N  Lng ${{c.location.approx_lng.toFixed(4)}}°E`;

  panel.classList.add('open');
  hidePopup();
  map.invalidateSize();
}}

function closePanel() {{
  panel.classList.remove('open');
  map.invalidateSize();
}}

// ── FILTERS ───────────────────────────────────────────────────────────────────
let filters = {{ state:'', sector:'', q:'' }};

function applyFilters() {{
  clusterGroup.clearLayers();
  const q = filters.q.toLowerCase();
  let shown = 0;
  const stSet = new Set();

  allM.forEach(({{m, c}}) => {{
    const ok =
      (!filters.state  || c.location.state === filters.state)  &&
      (!filters.sector || c.sector === filters.sector) &&
      (!q
        || c.name.toLowerCase().includes(q)
        || (c.location.city||'').toLowerCase().includes(q)
        || (c.location.state||'').toLowerCase().includes(q)
        || (Array.isArray(c.products)?c.products:[c.products]).some(p=>p.toLowerCase().includes(q))
        || (c.category||'').toLowerCase().includes(q)
        || (c.cluster_synergies||'').toLowerCase().includes(q)
      );
    if (ok) {{ clusterGroup.addLayer(m); shown++; stSet.add(c.location.state); }}
  }});

  updateCount(shown);
  document.getElementById('sc-s').textContent = stSet.size;
  hidePopup();
}}

function updateCount(n) {{
  document.getElementById('count-pill').textContent = n + ' clusters';
  document.getElementById('sc-n').textContent = n;
}}

document.getElementById('f-state').addEventListener('change',  e=>{{ filters.state  = e.target.value; applyFilters(); }});
document.getElementById('f-sector').addEventListener('change', e=>{{ filters.sector = e.target.value; applyFilters(); }});
document.getElementById('search').addEventListener('input',    e=>{{ filters.q      = e.target.value; applyFilters(); }});
document.getElementById('reset-btn').addEventListener('click', ()=>{{
  ['f-state','f-sector'].forEach(id=>document.getElementById(id).value='');
  document.getElementById('search').value='';
  filters = {{state:'',sector:'',q:''}};
  document.querySelectorAll('.leg-btn').forEach(b=>b.classList.remove('active'));
  applyFilters();
}});

// Legend
document.querySelectorAll('.leg-btn').forEach(btn => {{
  btn.addEventListener('click', ()=>{{
    const s = btn.dataset.sector;
    const sel = document.getElementById('f-sector');
    const isActive = sel.value === s;
    document.querySelectorAll('.leg-btn').forEach(b=>b.classList.remove('active'));
    sel.value = isActive ? '' : s;
    filters.sector = sel.value;
    if (!isActive) btn.classList.add('active');
    applyFilters();
  }});
}});

// ── WELCOME ────────────────────────────────────────────────────────────────
function dismissWelcome() {{
  const w = document.getElementById('welcome');
  w.classList.add('gone');
  setTimeout(()=>w.style.display='none', 420);
}}
</script>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(HTML)

print(f"✅ Premium map built: index.html")
print(f"   Clusters: {len(clusters)}")
print(f"   File size: {len(HTML)/1024:.1f} KB")
