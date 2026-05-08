import json

new_clusters = [
    {
        "id": "cluster_351", "name": "Nagaur Spices & Specialty Minerals Cluster",
        "location": {"city": "Nagaur", "state": "Rajasthan", "approx_lat": 27.2024, "approx_lng": 73.7334},
        "category": "Minerals & Spices", "products": ["Gypsum (industrial grade)", "Rock phosphate", "Coriander seeds", "Henna/Mehendi"],
        "major_trading_partners": ["Cement industry (gypsum)", "Middle East (henna/mehendi)"],
        "business_size_approx": "₹4,000 Crores.",
        "major_players": ["RSMML (Rajasthan State Mines)", "Local spice and henna exporters"],
        "cluster_synergies": "Sojat (Pali district adjacent) is world's largest henna (mehndi) trading point. Nagaur belt gypsum critical for Indian cement industry. Arid climate ensures coriander quality.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_352", "name": "Kolhapur Automotive Foundry Extended",
        "location": {"city": "Kolhapur", "state": "Maharashtra", "approx_lat": 16.7050, "approx_lng": 74.2433},
        "category": "Automotive Foundry", "products": ["Grey iron castings", "SG iron castings", "Aluminum castings", "Machined components"],
        "major_trading_partners": ["Germany", "USA", "Japan (Tier 1 auto suppliers)"],
        "business_size_approx": "₹12,000+ Crores. 350+ foundries. India's leading auto casting export hub.",
        "major_players": ["Kirloskar Ferrous (unit)", "Ghatge Patil Auto", "Premier Auto (castings)", "Badve Engineering"],
        "cluster_synergies": "Kolhapur-Sangli-Solapur golden triangle for foundry castings. MSME foundries supply Tata Motors, Cummins, Caterpillar, and German OEMs directly. Unique 'Kolhapur Greening' nodular iron proprietary alloy.",
        "year_of_existence_origin": "1945"
    },
    {
        "id": "cluster_353", "name": "Mysuru Garment & Silk IT Corridor",
        "location": {"city": "Mysuru", "state": "Karnataka", "approx_lat": 12.2958, "approx_lng": 76.6394},
        "category": "Garments, Silk & IT", "products": ["Readymade garments (export)", "Mysore Silk", "IT services"],
        "major_trading_partners": ["EU", "USA", "Japan"],
        "business_size_approx": "₹8,000 Crores. Karnataka's 2nd largest city economy.",
        "major_players": ["KSIC (silk)", "Orient Craft (garment units)", "Infosys Campus (HQ for one campus)", "GE India Technology Center"],
        "cluster_synergies": "Mysuru's textile history + Infosys' research campus (250 acres) creates knowledge economy. Belagola garment SEZ. ITPL Mysuru. Heritage tourism multiplies economic base.",
        "year_of_existence_origin": "1912 (KSIC). IT: 2000s."
    },
    {
        "id": "cluster_354", "name": "Bhopal Energy & Defense Cluster",
        "location": {"city": "Bhopal", "state": "Madhya Pradesh", "approx_lat": 23.2599, "approx_lng": 77.4126},
        "category": "Defense & Energy", "products": ["Defense systems (DRDO Bhopal)", "Power electronics", "IT services"],
        "major_trading_partners": ["Indian Defense (MoD)", "Domestic power sector"],
        "business_size_approx": "₹10,000 Crores defense and energy economy.",
        "major_players": ["DRDO DARE (Defense Avionics R&E)", "BHEL Bhopal (large transformers — world's largest)", "NIC (IT)", "HMT Bhopal"],
        "cluster_synergies": "BHEL Bhopal manufactures the world's largest power transformers (1,500 MVA). DRDO defense avionics. Bhopal's lakes and planned city infrastructure attract white-collar economy.",
        "year_of_existence_origin": "1956 (BHEL). DRDO: 1960s."
    },
    {
        "id": "cluster_355", "name": "Goa Mining Recovery & Tourism Cluster",
        "location": {"city": "Panaji/Goa", "state": "Goa", "approx_lat": 15.4989, "approx_lng": 73.8278},
        "category": "Tourism & Mining", "products": ["Tourism (beach, heritage, casinos)", "Iron ore (post-ban resumption)", "Cashew feni"],
        "major_trading_partners": ["Global tourists (UK, Russia, Germany)", "China (iron ore - historical)"],
        "business_size_approx": "₹30,000+ Crores tourism. Iron ore: ₹5,000 Crores (resuming).",
        "major_players": ["Goa Tourism Board", "Fomento Resources", "Vedanta (iron ore)", "Dempo Mines"],
        "cluster_synergies": "Goa's 8-10 million tourists annually drive hotel-services-gaming economy. Post-2018 Supreme Court resumption of mining is adding revenue. Feni (cashew-apple distillation) is GI-protected artisan spirit.",
        "year_of_existence_origin": "Tourism: 1960s (post-independence). Mining: 1905."
    },
    {
        "id": "cluster_356", "name": "Vasco da Gama Port & Pharma Cluster",
        "location": {"city": "Vasco da Gama/Mormugao", "state": "Goa", "approx_lat": 15.3960, "approx_lng": 73.8145},
        "category": "Port & Pharma", "products": ["Iron ore export", "Pharma formulations", "Ship repair"],
        "major_trading_partners": ["China (iron ore)", "EU (pharma)"],
        "business_size_approx": "₹15,000+ Crores port economy.",
        "major_players": ["Mormugao Port Authority", "Cipla Goa", "Emcure Pharma (units)"],
        "cluster_synergies": "Mormugao was India's main iron ore export point (before ban). Cipla's Goa plant produces 20% of Cipla's output. Goa's pharma cluster serves EU under GMP standards.",
        "year_of_existence_origin": "Port: 1885 (British). Pharma: 1980s."
    },
    {
        "id": "cluster_357", "name": "Coimbatore EV & Aerospace Components Cluster",
        "location": {"city": "Coimbatore", "state": "Tamil Nadu", "approx_lat": 11.0168, "approx_lng": 76.9558},
        "category": "EV & Aerospace Components", "products": ["Electric motor components", "Aerospace sub-assemblies", "Defense components"],
        "major_trading_partners": ["Domestic EV OEMs", "Global aerospace (Airbus/Boeing supply chain)"],
        "business_size_approx": "₹10,000+ Crores. Coimbatore's engineering depth entering high-value aerospace.",
        "major_players": ["Roots Industries", "Elgi Ultra (EV motors)", "Roots Cast (aerospace casting)", "SAFRAN (aerospace sourcing from Coimbatore MSMEs)"],
        "cluster_synergies": "Coimbatore's precision engineering and foundry skills adapting to aerospace standards (AS9100). EV revolution amplifies motor/casting demand. PSG College engineering talent.",
        "year_of_existence_origin": "2010s (Aerospace pivot)"
    },
    {
        "id": "cluster_358", "name": "Tiruppur Extended EV & Technical Textiles",
        "location": {"city": "Tiruppur", "state": "Tamil Nadu", "approx_lat": 11.1085, "approx_lng": 77.3411},
        "category": "Technical Textiles & EV", "products": ["Technical textiles (geotextiles, medical)", "EV battery casings", "Knitwear"],
        "major_trading_partners": ["EU", "USA", "Domestic EV OEMs"],
        "business_size_approx": "₹50,000+ Crores combined.",
        "major_players": ["KPR Mill", "Eastman Exports", "SP Apparels", "Sievert (technical textiles)"],
        "cluster_synergies": "Tiruppur's cotton knitwear dominance extending to technical textiles (sportswear-grade moisture-wicking). EV component manufacturing entering via Hosur proximity (40km). Circular economy model (water recycling ZLD mandate met by 2023).",
        "year_of_existence_origin": "1970s. Technical textiles: 2015+."
    },
    {
        "id": "cluster_359", "name": "Kolkata Port & Trade Cluster",
        "location": {"city": "Kolkata (Shalimar/Kidderpore)", "state": "West Bengal", "approx_lat": 22.5333, "approx_lng": 88.3200},
        "category": "Port & Trade", "products": ["Tea export", "Jute export", "Container handling", "Bulk cargo"],
        "major_trading_partners": ["Bangladesh", "Myanmar", "Southeast Asia", "UK (tea)"],
        "business_size_approx": "₹40,000+ Crores gateway economy. India's principal eastern gateway.",
        "major_players": ["Kolkata Port Trust (Syama Prasad Mookerjee Port)", "HALDIA Dock", "Kolkata Tea Auction Centre"],
        "cluster_synergies": "Ganga river gateway to Northeast. Bangladesh (via Petrapole-Benapole) India's busiest land border. Kolkata Tea Auction Centre (world's 2nd largest). Inland waterway potential via NW-1.",
        "year_of_existence_origin": "1696 (Job Charnock). Modern port: 1870."
    },
    {
        "id": "cluster_360", "name": "Manali-Spiti High Altitude Horticulture & Tourism",
        "location": {"city": "Kullu/Manali", "state": "Himachal Pradesh", "approx_lat": 32.2396, "approx_lng": 77.1887},
        "category": "Horticulture & Adventure Tourism", "products": ["Apples", "Peas (off-season)", "Hemp textiles", "Adventure tourism"],
        "major_trading_partners": ["Pan-India (apples)", "Global adventure tourists"],
        "business_size_approx": "₹3,000 Crores. Kullu-Manali is India's top adventure tourism destination.",
        "major_players": ["HP Tourism Board", "Club Mahindra (resort)", "Local apple grower cooperatives"],
        "cluster_synergies": "Rohtang Pass gateway to Central Asia. Unique microclimate for off-season vegetables. Paragliding at Billing (world's 2nd best paragliding site). Hemp (legal industrial cultivation) emerging as textile raw material.",
        "year_of_existence_origin": "Horticulture: pre-independence. Adventure tourism: 1990s."
    },
    {
        "id": "cluster_361", "name": "Raipur Handloom & Tribal Craft Cluster (Chhattisgarh)",
        "location": {"city": "Raipur", "state": "Chhattisgarh", "approx_lat": 21.2514, "approx_lng": 81.6296},
        "category": "Handlooms & Tribal Crafts", "products": ["Kosa silk (Tussar)", "Baster bell metal craft", "Dhokra art"],
        "major_trading_partners": ["Domestic premium market", "Europe", "USA"],
        "business_size_approx": "₹1,500 Crores. Chhattisgarh's soft-power export.",
        "major_players": ["Chhattisgarh Hastshilp Vikas Board", "TRIFED-supported cooperatives"],
        "cluster_synergies": "Chhattisgarh produces 60% of India's Kosa (Tussar) silk. Bastar's 35+ distinct tribal crafts (bell metal, terracotta, bamboo, Dhokra). National Crafts Museum showcases Chhattisgarh art globally.",
        "year_of_existence_origin": "Ancient tribal traditions. Commercially organized: 1970s."
    },
    {
        "id": "cluster_362", "name": "Patna Agri-Trade & Education Cluster (Bihar)",
        "location": {"city": "Patna", "state": "Bihar", "approx_lat": 25.5941, "approx_lng": 85.1376},
        "category": "Agri-Trade & Education", "products": ["Rice (GI Bhagalpuri organic)", "Makhana (fox nuts)", "Medical education"],
        "major_trading_partners": ["China (Makhana)", "Bangladesh", "Middle East"],
        "business_size_approx": "₹10,000 Crores gateway economy. AIIMS Patna.",
        "major_players": ["AIIMS Patna (medical education & research)", "Indus Best Mega Food Park", "CIFF (Bihar rural agri cooperative)"],
        "cluster_synergies": "Bihar's Mithila region (Darbhanga/Madhubani) produces 90% of world's Makhana (superfood). GI-tagged Shahi Litchi from Muzaffarpur. AIIMS Patna drives medical tourism.",
        "year_of_existence_origin": "Antiquity (Pataliputra). Makhana industry: 1970s."
    },
    {
        "id": "cluster_363", "name": "Madhubani Painting & Arts Cluster (Bihar)",
        "location": {"city": "Madhubani", "state": "Bihar", "approx_lat": 26.3534, "approx_lng": 86.0720},
        "category": "Handicrafts & Visual Arts", "products": ["Madhubani paintings (Mithila art)", "Sujni embroidery", "Bamboo crafts"],
        "major_trading_partners": ["USA", "Japan", "Europe", "NRI collectors"],
        "business_size_approx": "₹500 Crores. UNESCO heritage-acknowledged art.",
        "major_players": ["Mithila Art Institute", "TRIFED sourcing", "Individual master artists"],
        "cluster_synergies": "Madhubani art GI tag. UNESCO records Mithila art. Natural earth color pigments. Sujni embroidery — unique appliqué patchwork. Bihar government's 'One District One Product' push.",
        "year_of_existence_origin": "Ancient (Ramayana period). Commercialized: 1968 (drought relief program)."
    },
    {
        "id": "cluster_364", "name": "Bhagalpur Tussar Silk Cluster (Bihar)",
        "location": {"city": "Bhagalpur", "state": "Bihar", "approx_lat": 25.2470, "approx_lng": 86.9723},
        "category": "Silk & Handlooms", "products": ["Bhagalpuri Silk (Tassar)", "Kathua/Dupion silk fabric"],
        "major_trading_partners": ["USA", "Middle East", "Europe", "Domestic premium"],
        "business_size_approx": "₹2,000 Crores. GI-tagged Bhagalpuri Silk — 'Silk City of India'.",
        "major_players": ["BSIC (Bihar State Industries Corporation silk units)", "Local weaver families (Tantis)"],
        "cluster_synergies": "Bhagalpur's 'GI Silk' leverages Eri silkworm unique to Bihar forests. Unique rustic 'slub' texture of Tussar fabric globally popular. Chhath Puja creates seasonal domestic surge.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_365", "name": "Guwahati-Jorhat Silk Cluster (Assam)",
        "location": {"city": "Sualkuchi/Guwahati", "state": "Assam", "approx_lat": 26.3196, "approx_lng": 91.6534},
        "category": "Silk & Handlooms", "products": ["Muga silk (golden silk unique to Assam)", "Pat silk", "Eri silk shawls"],
        "major_trading_partners": ["Japan (Muga silk premium)", "Europe", "Domestic NRI"],
        "business_size_approx": "₹2,000 Crores. Muga silk commands ₹5,000-15,000/metre — world's most expensive silk.",
        "major_players": ["Assam Silk Board", "Sualkuchi Weavers Cooperative", "NESTS (Northeastern tribal craft)"],
        "cluster_synergies": "Sualkuchi village is 'Manchester of Assam' — entire village is a silk-weaving factory. Muga silk is exclusive to Assam (geographical constraint). GI-protected Muga cannot be replicated globally.",
        "year_of_existence_origin": "Pre-historic. Commercially organized: 1950s."
    },
    {
        "id": "cluster_366", "name": "Jagatsinghpur-Paradip Industrial Cluster",
        "location": {"city": "Jagatsinghpur", "state": "Odisha", "approx_lat": 20.2651, "approx_lng": 86.1694},
        "category": "Port, Steel & Fertilizers", "products": ["Steel (JSPL Angul nearby)", "Fertilizers", "Bulk cargo port logistics"],
        "major_trading_partners": ["Global (port cargo)", "Domestic (fertilizer supply)"],
        "business_size_approx": "₹20,000+ Crores.",
        "major_players": ["IFFCO Paradeep (largest urea plant)", "IOCL Paradeep Refinery", "Odisha Mining Corporation (OMC)"],
        "cluster_synergies": "Paradip port handles 100+ MTPA cargo. India's largest refinery (IOCL 15 MTPA) and largest urea plant co-located. Dedicated 4-lane road to NH-16.",
        "year_of_existence_origin": "1966 (Port). 2013 (Refinery)."
    },
    {
        "id": "cluster_367", "name": "Ranchi IT & Mineral Processing Cluster (Jharkhand)",
        "location": {"city": "Ranchi", "state": "Jharkhand", "approx_lat": 23.3441, "approx_lng": 85.3096},
        "category": "IT & Mineral Processing", "products": ["IT services", "Steel products", "Mica products"],
        "major_trading_partners": ["Global (IT)", "Domestic (steel, minerals)"],
        "business_size_approx": "₹10,000 Crores.",
        "major_players": ["TCS (units)", "MECON (Metallurgical & Engineering Consultants — HQ)", "SAIL Township units"],
        "cluster_synergies": "MECON Ranchi is India's premier metallurgical design consultancy — designed all SAIL plants. IIT ISM Dhanbad (50km) talent. Ranchi's Smart City initiative.",
        "year_of_existence_origin": "1964 (MECON). IT: 2000s."
    },
    {
        "id": "cluster_368", "name": "Dumka Tasar Silk & Tribal Cluster (Jharkhand)",
        "location": {"city": "Dumka", "state": "Jharkhand", "approx_lat": 24.2677, "approx_lng": 87.2487},
        "category": "Silk & Tribal Crafts", "products": ["Tasar (Tussar) silk cocoons & fabric", "Santali tribal craft", "Dokra metal"],
        "major_trading_partners": ["Domestic (fabric)", "Europe (ethnic art)"],
        "business_size_approx": "₹1,000 Crores. Jharkhand is India's largest Tasar silk producer.",
        "major_players": ["JHARCRAFT (Jharkhand Silk Textile)", "Santali tribal cooperatives"],
        "cluster_synergies": "Santhalparagna plateau's Arjuna/Asan trees feed Tasar silkworms. Jharkhand produces 65% of India's Tasar silk. TRIFED supports tribal artisans selling Dokra and Santali craft to global markets.",
        "year_of_existence_origin": "Ancient. Organized: 1970s."
    },
    {
        "id": "cluster_369", "name": "Dimapur-Kohima Bamboo & Organic Cluster (Nagaland)",
        "location": {"city": "Dimapur", "state": "Nagaland", "approx_lat": 25.9057, "approx_lng": 93.7260},
        "category": "Bamboo & Organic Farming", "products": ["Bamboo shoot", "King chilli (Naga Mircha/Ghost Pepper)", "Adi & Naga weave"],
        "major_trading_partners": ["Domestic (King chilli)", "Global (ghost pepper export)"],
        "business_size_approx": "₹1,000 Crores.",
        "major_players": ["Nagaland Bamboo Mission", "Morung Agri Producers Cooperative"],
        "cluster_synergies": "GI-tagged Naga King Chilli (Bhut Jolokia) is world's hottest chilli — Guinness Book record holder. Myanmar border trade gateway. Dense bamboo forests of Nagaland.",
        "year_of_existence_origin": "Ancient. GI: 2008."
    },
    {
        "id": "cluster_370", "name": "Imphal Valley Organic Farming & Tourism Cluster",
        "location": {"city": "Bishnupur/Imphal", "state": "Manipur", "approx_lat": 24.7672, "approx_lng": 93.9019},
        "category": "Organic Farming & Eco-Tourism", "products": ["Kangchup chilli", "Black rice (Chakhao)", "Tourism (Loktak lake)", "Handlooms"],
        "major_trading_partners": ["Domestic premium organic market", "Southeast Asia tourism"],
        "business_size_approx": "₹1,500 Crores.",
        "major_players": ["Manipur Organic Mission (MOMA)", "Tourism Manipur"],
        "cluster_synergies": "GI-tagged Black Rice (Chakhao Poireiton) — world's most nutritious rice (highest anthocyanin). Loktak Lake (India's only floating lake phumdis) = unique eco-tourism. Ima Keithel women's market anchors economy.",
        "year_of_existence_origin": "Ancient. Organized: 2010s."
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
