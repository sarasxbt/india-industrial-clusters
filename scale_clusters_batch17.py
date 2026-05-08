import json

new_clusters = [
    {
        "id": "cluster_391", "name": "Kolkata Fish Processing & Marine Products",
        "location": {"city": "Diamond Harbour/Kolkata", "state": "West Bengal", "approx_lat": 22.1924, "approx_lng": 88.1900},
        "category": "Marine & Aquaculture", "products": ["Hilsa fish", "Rohu/Catla freshwater fish", "Prawn processing"],
        "major_trading_partners": ["Bangladesh (Hilsa)", "Middle East", "Southeast Asia"],
        "business_size_approx": "₹8,000+ Crores. India's largest freshwater fish producer.",
        "major_players": ["WB Fisheries Department", "MPEDA-registered exporters", "National Fisheries Dev. Board"],
        "cluster_synergies": "Sunderbans mangrove delta = world's richest freshwater fish biodiversity. Hilsa (Ilish) — national fish of Bangladesh — jointly harvested in Ganga-Padma estuary. GI tag application for Ganga Hilsa.",
        "year_of_existence_origin": "Ancient. Organized export: 1970s."
    },
    {
        "id": "cluster_392", "name": "Daman Industrial Estate Cluster",
        "location": {"city": "Daman", "state": "Daman & Diu", "approx_lat": 20.4142, "approx_lng": 72.8328},
        "category": "Multi-Product Manufacturing", "products": ["Plastic products", "Chemicals", "Metal castings", "FMCG"],
        "major_trading_partners": ["Domestic market"],
        "business_size_approx": "₹8,000 Crores. India's most industrialized UT by density.",
        "major_players": ["SRF Ltd", "Garware Technical Fibres", "Various MSME units"],
        "cluster_synergies": "UT status historically provided central excise exemption attracting Gujarat/Maharashtra MSME overflow. Port access for raw material. Excellent NH-48 Mumbai-Ahmedabad highway connectivity.",
        "year_of_existence_origin": "1970s (post-Portuguese integration)"
    },
    {
        "id": "cluster_393", "name": "Lakshadweep Coconut & Tourism Cluster",
        "location": {"city": "Kavaratti", "state": "Lakshadweep", "approx_lat": 10.5626, "approx_lng": 72.6369},
        "category": "Agri-Processing & Tourism", "products": ["Virgin coconut oil", "Copra", "Eco-marine tourism"],
        "major_trading_partners": ["Global (VCO premium market)", "Global tourists"],
        "business_size_approx": "₹300 Crores. India's only coral island archipelago economy.",
        "major_players": ["LAKSHADWEEP Development Corporation", "Eco-tourism resort operators"],
        "cluster_synergies": "Lakshadweep's coral lagoons are UNESCO-registered bio-diversity hotspots. Virgin Coconut Oil (VCO) from island-grown trees commands $15/litre premium. India's only coral island reef tourism.",
        "year_of_existence_origin": "Pre-independence (coconut). Tourism: 2000s."
    },
    {
        "id": "cluster_394", "name": "Andaman & Nicobar Island Fisheries Cluster",
        "location": {"city": "Port Blair", "state": "Andaman & Nicobar Islands", "approx_lat": 11.6234, "approx_lng": 92.7265},
        "category": "Marine Products & Tourism", "products": ["Deep sea tuna", "Lobster", "Reef fish", "Shell products", "Eco-tourism"],
        "major_trading_partners": ["Japan (tuna)", "Singapore", "Global divers/eco-tourists"],
        "business_size_approx": "₹2,000 Crores. Massive untapped EEZ (exclusive economic zone).",
        "major_players": ["FISHCOPFED", "Andaman Fisheries Society", "Andaman Tourism"],
        "cluster_synergies": "India's Exclusive Economic Zone here is 600,000 sq km — barely exploited. Deep-sea tuna fishing potential. Havelock Island diving tourism attracts premium global eco-tourists.",
        "year_of_existence_origin": "1857 (British penal colony). Tourism: 1990s."
    },
    {
        "id": "cluster_395", "name": "Sikkim Organic Cardamom & Pharma Cluster",
        "location": {"city": "Mangan/Sikkim", "state": "Sikkim", "approx_lat": 27.5126, "approx_lng": 88.5292},
        "category": "Organic Agri & Pharma", "products": ["Large cardamom (organic)", "Ginger (organic)", "Herbal medicines"],
        "major_trading_partners": ["Middle East (cardamom)", "UK/Germany (organic)"],
        "business_size_approx": "₹2,000 Crores. India's first 100% organic state (certified 2016).",
        "major_players": ["SMFED (Sikkim Milk Federation)", "Sikkim Organic Mission", "CEPCI (cardamom cooperative)"],
        "cluster_synergies": "Sikkim achieved 100% organic certification — the world's only organic state. Organic premium (2x-3x price) for global buyers. Large cardamom (Elaichi) production 60% of world supply.",
        "year_of_existence_origin": "Organic certification: 2016. Cardamom: pre-independence."
    },
    {
        "id": "cluster_396", "name": "Ziro Valley Apong & Organic Rice Cluster (Arunachal Pradesh)",
        "location": {"city": "Ziro", "state": "Arunachal Pradesh", "approx_lat": 27.5947, "approx_lng": 93.8225},
        "category": "Organic Agri & Cultural Tourism", "products": ["Organic red rice", "Apong (rice beer)", "Adi tribal textiles"],
        "major_trading_partners": ["Domestic premium organic market", "Global eco-tourists"],
        "business_size_approx": "₹500 Crores.",
        "major_players": ["Arunachal Organic Mission", "Ziro Music Festival (annual event)"],
        "cluster_synergies": "Ziro Valley UNESCO World Heritage nomination site. Apatani tribe's paddy-cum-fish cultivation — one of world's most sustainable farming systems. Ziro Festival of Music attracts global visitors annually.",
        "year_of_existence_origin": "Ancient Apatani tribal. UNESCO nomination: 2014."
    },
    {
        "id": "cluster_397", "name": "Tawang Yak Wool & Buddhist Tourism (Arunachal Pradesh)",
        "location": {"city": "Tawang", "state": "Arunachal Pradesh", "approx_lat": 27.5851, "approx_lng": 91.8592},
        "category": "Luxury Textiles & Tourism", "products": ["Yak wool products", "Thangka paintings", "Buddhist monastery tourism"],
        "major_trading_partners": ["Japan", "USA (Buddhist art collectors)", "Tibet (historical)"],
        "business_size_approx": "₹500 Crores.",
        "major_players": ["Tawang Monastery (2nd largest Buddhist monastery globally)", "Local yak herder communities"],
        "cluster_synergies": "Tawang monastery (17th century) is world's 2nd largest Buddhist monastery after Lhasa. Yak wool (warmer than cashmere) at high altitude. India's strategic northern gateway to China/Tibet.",
        "year_of_existence_origin": "1681 (monastery). Tourism: 1990s."
    },
    {
        "id": "cluster_398", "name": "Shillong IT & Tourism Cluster (Meghalaya)",
        "location": {"city": "Shillong", "state": "Meghalaya", "approx_lat": 25.5788, "approx_lng": 91.8933},
        "category": "IT & Tourism", "products": ["IT/BPO services", "Music tourism", "Organic produce"],
        "major_trading_partners": ["Bangladesh (services)", "Global musicians/tourists"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["NIC (National Informatics Centre)", "Local music industry", "MRDC (Meghalaya Rural Development Corporation)"],
        "cluster_synergies": "Shillong is 'Rock Music Capital of India' — unique rock culture since 1950s (British missionary legacy). Nongpoh-Shillong NHAI highway improving connectivity to Bangladesh. Bangladesh digital economy creates BPO demand.",
        "year_of_existence_origin": "1874 (British hill station). IT: 2000s."
    },
    {
        "id": "cluster_399", "name": "Cooch Behar Tea & Border Trade Cluster (West Bengal)",
        "location": {"city": "Cooch Behar", "state": "West Bengal", "approx_lat": 26.3452, "approx_lng": 89.4436},
        "category": "Tea & Border Trade", "products": ["Dooars tea", "Jute products", "Agri-produce border trade"],
        "major_trading_partners": ["Bangladesh (border trade)", "UK (tea)"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Dooars Tea Industry Association", "Bangladesh border traders"],
        "cluster_synergies": "Dooars tea belt adjacent to Darjeeling produces Assam-style CTC. Changrabandha border crossing to Bangladesh = major agri-trade point. Bhutan proximity creates unique NE trade corridor.",
        "year_of_existence_origin": "1860s (British tea estates)"
    },
    {
        "id": "cluster_400", "name": "Balurghat-Malda Mango & Agri Cluster (West Bengal)",
        "location": {"city": "Malda", "state": "West Bengal", "approx_lat": 25.0108, "approx_lng": 88.1435},
        "category": "Horticulture & Agri-Processing", "products": ["Malda mango (Fazli/Lakshmanbhog/Himsagar)", "Silk", "Jute"],
        "major_trading_partners": ["Bangladesh (mango)", "Domestic premium market", "Middle East (mango)"],
        "business_size_approx": "₹4,000 Crores.",
        "major_players": ["Malda Mango Producers Cooperative", "APEDA-registered exporters"],
        "cluster_synergies": "Malda GI-tagged mangoes (Fazli, Lakshmanbhog, Himsagar) command premium over Alphonso in North India. Bangladesh border proximity drives massive informal mango trade. Silk worm cultivation parallel.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_401", "name": "Bengaluru Biotech & Life Sciences Cluster",
        "location": {"city": "Bengaluru", "state": "Karnataka", "approx_lat": 12.9716, "approx_lng": 77.5946},
        "category": "Biotechnology & Life Sciences", "products": ["Diagnostics kits", "Vaccines (seeds)", "Agri-biotech seeds", "Bioplastics"],
        "major_trading_partners": ["USA", "Europe", "Southeast Asia"],
        "business_size_approx": "₹30,000+ Crores. India's largest biotech cluster outside Hyderabad.",
        "major_players": ["Biocon (HQ)", "Strides Pharma", "GN Biosystems", "UAS (University of Agricultural Sciences)"],
        "cluster_synergies": "Biotechnology Park Bengaluru (KBITS managed). Biocon's biosimilars leadership in insulin and Herceptin biosimilar (first global). IISc bioscience research. Agri-biotech (Mahyco, Bayer seeds R&D Bengaluru).",
        "year_of_existence_origin": "1978 (Biocon founded). Biotech park: 2005."
    },
    {
        "id": "cluster_402", "name": "Navi Mumbai JNPT Container Logistics",
        "location": {"city": "Navi Mumbai (Nhava Sheva)", "state": "Maharashtra", "approx_lat": 18.9452, "approx_lng": 72.9486},
        "category": "Port & Logistics", "products": ["Container handling", "Cold chain", "Customs bonded warehousing"],
        "major_trading_partners": ["Global (all regions via JNPT)"],
        "business_size_approx": "₹1,00,000+ Crores cargo. Handles 45%+ of India's container trade.",
        "major_players": ["JNPA (Jawaharlal Nehru Port Authority)", "DP World Mumbai (NSICT)", "APM Terminals", "PSA Mumbai"],
        "cluster_synergies": "India's largest container port. 5 container terminals. Dedicated Freight Corridor (DFC) connecting to JNPT to Delhi, Ahmedabad. Logistics SEZ. JNPT master plan Phase-IV expands to 10 MTEU.",
        "year_of_existence_origin": "1989"
    },
    {
        "id": "cluster_403", "name": "Bhavnagar-Rajkot Petrochemical Downstream",
        "location": {"city": "Bhavnagar", "state": "Gujarat", "approx_lat": 21.7645, "approx_lng": 72.1519},
        "category": "Petrochemical Downstream", "products": ["PVC pipes", "PP compounds", "HDPE products", "Adhesives"],
        "major_trading_partners": ["Domestic construction (PVC pipes)", "Domestic auto (PP)"],
        "business_size_approx": "₹8,000 Crores.",
        "major_players": ["Prince Pipes (units)", "Wavin India", "Astral (pipes)"],
        "cluster_synergies": "Proximity to Dahej PCPIR and Hazira petrochemical feedstock enables downstream plastics. Prince Pipes (Gujarat-origin) and Astral (Ahmedabad) leverage local resin availability.",
        "year_of_existence_origin": "1990s"
    },
    {
        "id": "cluster_404", "name": "Cochin Shipyard & Naval Systems Cluster",
        "location": {"city": "Kochi", "state": "Kerala", "approx_lat": 9.9312, "approx_lng": 76.2673},
        "category": "Shipbuilding & Naval", "products": ["Offshore platforms", "LNG carriers", "Naval ships", "Ship repair"],
        "major_trading_partners": ["Global shipping (LNG carriers)", "Indian Navy"],
        "business_size_approx": "₹10,000+ Crores. India's premier shipyard.",
        "major_players": ["Cochin Shipyard Ltd (CSL)", "L&T Kochi (repair), DRDO NPOL (naval acoustics)"],
        "cluster_synergies": "CSL built INS Vikrant (India's first indigenous aircraft carrier). LNG carrier construction for global clients (GAIL, Shell). Kerala Maritime Board. Kerala's skilled technical workforce from shipbuilding training institutes.",
        "year_of_existence_origin": "1972 (CSL established)"
    },
    {
        "id": "cluster_405", "name": "Tirupur Dyeing & Zero Liquid Discharge Cluster",
        "location": {"city": "Tirupur", "state": "Tamil Nadu", "approx_lat": 11.1085, "approx_lng": 77.3411},
        "category": "Textile Dyeing & Environment", "products": ["Dyed knitwear", "GOTS-certified organic", "Recycled water"],
        "major_trading_partners": ["EU (sustainability compliance)", "USA (sustainability compliance)"],
        "business_size_approx": "₹40,000+ Crores. India's green textile model.",
        "major_players": ["Tirupur Exporters Association (TEA)", "Premier Aqua Technologies", "Common Effluent Treatment Plants (50+)"],
        "cluster_synergies": "After 2011 Madras HC order to treat effluent, Tirupur built 50+ CETPs in 3 years. Now 100% ZLD compliant. EU's sustainability clauses now give Tirupur competitive advantage over Bangladesh (not ZLD-compliant).",
        "year_of_existence_origin": "1970s knitwear. ZLD compliance: 2014."
    },
    {
        "id": "cluster_406", "name": "Coimbatore Medical Devices Cluster",
        "location": {"city": "Coimbatore", "state": "Tamil Nadu", "approx_lat": 11.0168, "approx_lng": 76.9558},
        "category": "Medical Devices & Healthcare", "products": ["Surgical instruments", "Orthopaedic implants", "Diagnostic equipment"],
        "major_trading_partners": ["USA", "Germany", "UK", "Middle East"],
        "business_size_approx": "₹5,000+ Crores.",
        "major_players": ["HLL Lifecare (Govt plant)", "Sievert Larsen (ortho)", "Coimbatore Medical Equipment cluster MSMEs"],
        "cluster_synergies": "Coimbatore's precision engineering base (pumps, motors, foundry) naturally evolved into medical devices. CDSCO (Central Drugs Standard Control) compliance pathway supported by PSG College biomedical engineering.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_407", "name": "Tirunelveli-Sattur Fireworks & Wind Cluster",
        "location": {"city": "Sattur", "state": "Tamil Nadu", "approx_lat": 9.3542, "approx_lng": 77.9082},
        "category": "Pyrotechnics & Wind Energy", "products": ["Crackers", "Sparklers", "Wind energy"],
        "major_trading_partners": ["Domestic (Diwali)", "Southeast Asia", "Middle East"],
        "business_size_approx": "₹4,000 Crores.",
        "major_players": ["Standard Fireworks (Sattur)", "Muppandal wind farms", "INox Wind"],
        "cluster_synergies": "Sattur is sub-cluster of Sivakasi belt. Southern Tamil Nadu wind corridor has India's 2nd highest wind density after Rajasthan. Fireworks dry climate = wind energy microclimate coincidence.",
        "year_of_existence_origin": "1920s (Sivakasi expansion). Wind: 1990s."
    },
    {
        "id": "cluster_408", "name": "Bhilwara Extended Technical Textiles",
        "location": {"city": "Bhilwara", "state": "Rajasthan", "approx_lat": 25.3478, "approx_lng": 74.6408},
        "category": "Technical Textiles", "products": ["Geotextiles", "Industrial filtration fabric", "Flame-retardant workwear"],
        "major_trading_partners": ["Infrastructure sector (geotextiles)", "Mining sector (filtration)"],
        "business_size_approx": "₹5,000+ Crores.",
        "major_players": ["RSWM Ltd", "Sangam India", "Sutlej Textiles and Industries"],
        "cluster_synergies": "Bhilwara's established PV suiting infrastructure being adapted for technical textiles. Rajasthan government's textile policy incentives. National infrastructure boom driving geotextile demand.",
        "year_of_existence_origin": "2010s (Technical textiles pivot)"
    },
    {
        "id": "cluster_409", "name": "Ambikapur Forest Products & Minor Forest Produce (Chhattisgarh)",
        "location": {"city": "Ambikapur", "state": "Chhattisgarh", "approx_lat": 23.1188, "approx_lng": 83.1969},
        "category": "Forest Products & Tribal Economy", "products": ["Tendu leaves (bidi wrapper)", "Lac", "Mahua", "Herbal plants"],
        "major_trading_partners": ["Domestic bidi industry", "Cosmetics industry (Mahua oil)"],
        "business_size_approx": "₹5,000 Crores. Chhattisgarh is India's largest Tendu leaves state.",
        "major_players": ["Chhattisgarh State Cooperative Minor Forest Produce Federation"],
        "cluster_synergies": "Chhattisgarh government's 'Minor Forest Produce pricing' scheme gives tribal communities fair prices. Mahua (for liquor, oil, cosmetics) and Lac are growing export commodities.",
        "year_of_existence_origin": "Ancient tribal. Organized trade: 1940s (Tendu leaves)."
    },
    {
        "id": "cluster_410", "name": "Jagdalpur Iron Ore Beneficiation Cluster",
        "location": {"city": "Bacheli/Kirandul", "state": "Chhattisgarh", "approx_lat": 18.7500, "approx_lng": 81.5800},
        "category": "Iron Ore Mining & Processing", "products": ["High-grade iron ore pellets", "Iron ore fines", "Sponge iron"],
        "major_trading_partners": ["China (iron ore)", "Domestic steel plants"],
        "business_size_approx": "₹15,000+ Crores. Bailadila iron ore is among world's finest.",
        "major_players": ["NMDC (National Mineral Development Corporation)", "Essar Steel (pellet plant at Vizag fed from here)"],
        "cluster_synergies": "Bailadila has 14 deposits of 65%+ Fe purity ore (some deposits 69% Fe) — world's best. NMDC's 35 MTPA production. Dedicated rail line (Kirandul-Vizag) for ore transport to steel plants.",
        "year_of_existence_origin": "1968 (NMDC Kirandul)"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
