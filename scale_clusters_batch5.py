import json

new_clusters = [
    {
        "id": "cluster_096", "name": "Ludhiana Surgical Instruments Cluster",
        "location": {"city": "Ludhiana", "state": "Punjab", "approx_lat": 30.9010, "approx_lng": 75.8523},
        "category": "Medical Devices", "products": ["Surgical scissors", "Forceps", "Clamps", "Dental instruments"],
        "major_trading_partners": ["USA", "Germany", "UK", "Australia", "Middle East"],
        "business_size_approx": "₹1,500 Crores. Competes with Sialkot (Pakistan) globally.",
        "major_players": ["Surgitronics", "Stainless India", "HMC Group"],
        "cluster_synergies": "Muslim craftsman families who migrated from Sialkot post-partition brought world-class surgical steel forging skills.",
        "year_of_existence_origin": "1947 (Post-partition migration)"
    },
    {
        "id": "cluster_097", "name": "Tinsukia Oil & Gas Cluster",
        "location": {"city": "Tinsukia", "state": "Assam", "approx_lat": 27.4892, "approx_lng": 95.3614},
        "category": "Oil & Gas", "products": ["Crude oil", "Natural gas", "Petrochemicals"],
        "major_trading_partners": ["Domestic refineries"],
        "business_size_approx": "India's oldest oil field. ONGC dominates. ₹20,000 Crores.",
        "major_players": ["ONGC", "Oil India Limited (OIL)"],
        "cluster_synergies": "Asia's oldest oil well (Digboi, 1889). Dense pipeline network connecting to Numaligarh and Bongaigaon refineries.",
        "year_of_existence_origin": "1889"
    },
    {
        "id": "cluster_098", "name": "Mysuru Incense Sticks (Agarbatti) Cluster",
        "location": {"city": "Bengaluru/Mysuru", "state": "Karnataka", "approx_lat": 12.2958, "approx_lng": 76.6394},
        "category": "Agarbatti & Fragrances", "products": ["Incense sticks", "Dhoop", "Essential oils"],
        "major_trading_partners": ["Middle East", "Southeast Asia", "USA", "Europe"],
        "business_size_approx": "Karnataka produces ~70% of India's agarbatti. ₹8,000 Crores market.",
        "major_players": ["Cycle Pure Agarbathi", "Prabhat Agarbathi", "Heritage Naturals"],
        "cluster_synergies": "Bamboo sticks sourced from Northeast India. Sandalwood paste from Kodagu/Mysuru forests. Unique fragrance blending knowledge.",
        "year_of_existence_origin": "1950s"
    },
    {
        "id": "cluster_099", "name": "Sikar & Jhunjhunu Marble Handicraft Cluster",
        "location": {"city": "Sikar", "state": "Rajasthan", "approx_lat": 27.6094, "approx_lng": 75.1399},
        "category": "Handicrafts", "products": ["Marble inlay work", "Blue Pottery", "Miniature paintings"],
        "major_trading_partners": ["Domestic tourism", "USA", "Europe"],
        "business_size_approx": "₹800 Crores. Rural Rajasthan handicraft aggregation.",
        "major_players": ["Rajasthan Small Industries Corporation (RSIC) supported vendors"],
        "cluster_synergies": "Overlapping skills of Shekhawati fresco painted havelis and stone carvers producing a unique export-grade craft vocabulary.",
        "year_of_existence_origin": "19th Century (Shekhawati trading era)"
    },
    {
        "id": "cluster_100", "name": "Perundurai Textile & Spinning Cluster",
        "location": {"city": "Perundurai", "state": "Tamil Nadu", "approx_lat": 11.2744, "approx_lng": 77.5868},
        "category": "Textiles", "products": ["Cotton yarn", "Open-end yarn", "Compact yarn"],
        "major_trading_partners": ["China", "Bangladesh", "Domestic mills"],
        "business_size_approx": "₹5,000 Crores, major yarn production hub.",
        "major_players": ["KPR Mill", "Bannari Amman Spinning Mills", "Super Spinning Mills"],
        "cluster_synergies": "SIPCOT Perundurai estate. Close captive water supply from Bhavani river. Power-intensive spinning industry draws on Tamil Nadu industrial tariff arrangement.",
        "year_of_existence_origin": "1990s"
    },
    {
        "id": "cluster_101", "name": "Ludhiana Auto Parts Cluster (Two Wheeler)",
        "location": {"city": "Ludhiana", "state": "Punjab", "approx_lat": 30.9065, "approx_lng": 75.8570},
        "category": "Automotive Components", "products": ["Hero & TVS ancillary parts", "Engine components", "Forgings"],
        "major_trading_partners": ["Domestic OEMs (Hero, TVS, Honda)"],
        "business_size_approx": "₹8,000+ Crores, feeds national two-wheeler OEMs.",
        "major_players": ["Munjal Auto", "Sandhar Auto", "Hi-Tech Gears"],
        "cluster_synergies": "Ludhiana's existing precision engineering base and cold-heading skills for fasteners made it natural Tier-1 supplier to bicycle-turned-motorcycle companies.",
        "year_of_existence_origin": "1980s"
    },
    {
        "id": "cluster_102", "name": "Hooghly Chemical & Jute Cluster",
        "location": {"city": "Hooghly", "state": "West Bengal", "approx_lat": 22.9002, "approx_lng": 88.3873},
        "category": "Chemicals & Natural Fibres", "products": ["Jute bags", "Jute composites", "Chlor-alkali chemicals", "PVC"],
        "major_trading_partners": ["Global (jute for EU eco-packaging)", "Domestic industrial buyers (chemicals)"],
        "business_size_approx": "₹10,000 Crores combined. Largest jute mill area globally.",
        "major_players": ["Birla Jute", "Champdany Industries", "GNFC downstream plants"],
        "cluster_synergies": "Hooghly river with stable tidal flow historically enabled softening of jute fibre. Calcutta Port Dock proximity for export.",
        "year_of_existence_origin": "1855 (First jute mill opened by George Acland)"
    },
    {
        "id": "cluster_103", "name": "Gaya & Bodh Gaya Tourism Economy Cluster",
        "location": {"city": "Gaya", "state": "Bihar", "approx_lat": 24.7955, "approx_lng": 84.9994},
        "category": "Tourism & Handicrafts", "products": ["Spiritual tourism", "Stone carvings", "Terracotta crafts"],
        "major_trading_partners": ["Japan", "Thailand", "Sri Lanka", "South Korea (Buddhist tourism)"],
        "business_size_approx": "₹5,000+ Crores tourism economy (religious center)",
        "major_players": ["Buddha International Welfare Mission", "MTDC", "Various hospitality MSMEs"],
        "cluster_synergies": "Buddhist pilgrim circuits driving hotel, transport and craft sales. International Buddhist government grants fund infrastructure.",
        "year_of_existence_origin": "3rd Century BC (Ashoka era). Tourism formalized post-1956."
    },
    {
        "id": "cluster_104", "name": "Muzaffarpur Litchi & Food Cluster",
        "location": {"city": "Muzaffarpur", "state": "Bihar", "approx_lat": 26.1209, "approx_lng": 85.3647},
        "category": "Agri-Processing", "products": ["Litchi (Shahi variety)", "Litchi juice", "Makhana (Fox nuts)"],
        "major_trading_partners": ["China", "Bangladesh", "Domestic"],
        "business_size_approx": "₹2,000+ Crores. Bihar produces 40% of India's litchi.",
        "major_players": ["APEDA-registered exporters", "Bihar State Cooperative"],
        "cluster_synergies": "Unique agro-climatic intersection of Himalayan foothills and Gangetic plains ideal for Shahi litchi. GI tag protection.",
        "year_of_existence_origin": "Pre-independence (formalized in 1970s)"
    },
    {
        "id": "cluster_105", "name": "Warangal Handloom Cluster (Pochampally)",
        "location": {"city": "Warangal", "state": "Telangana", "approx_lat": 17.9689, "approx_lng": 79.5941},
        "category": "Handlooms", "products": ["Pochampally Ikat silk sarees", "Cotton Ikats"],
        "major_trading_partners": ["Domestic", "NRI markets (USA, Australia)"],
        "business_size_approx": "₹1,000 Crores. GI-tagged Pochampally Ikat is globally recognised.",
        "major_players": ["Pochampally Handloom Cooperative", "Individual master weavers"],
        "cluster_synergies": "Geometric tie-and-dye resist weaving technique (Ikat) passed across generations. Entire cluster geography is mapped into specialised skill zones.",
        "year_of_existence_origin": "17th century (Nizam era courts). Commercialized post-1960s."
    },
    {
        "id": "cluster_106", "name": "Navi Mumbai JNPT Logistics Cluster",
        "location": {"city": "Navi Mumbai", "state": "Maharashtra", "approx_lat": 19.0368, "approx_lng": 73.0158},
        "category": "Logistics & Trade Facilitation", "products": ["Container handling", "Cold chain logistics", "Customs clearing"],
        "major_trading_partners": ["Global (via JNPT - largest container port in India)"],
        "business_size_approx": "Handles ~50% of India's container traffic. Multi-trillion rupee cargo throughput.",
        "major_players": ["JNPT Authority", "PSA Mumbai", "DP World", "APM Terminals"],
        "cluster_synergies": "Entire Maharashtra/Pan-India export-import ecosystem gravitates to JNPT. SEZs, CFS wards, bonded warehouses all optimized around this node.",
        "year_of_existence_origin": "1989"
    },
    {
        "id": "cluster_107", "name": "Mundra Port & SEZ Cluster",
        "location": {"city": "Mundra", "state": "Gujarat", "approx_lat": 22.8396, "approx_lng": 69.7239},
        "category": "Port & Energy", "products": ["Container logistics", "Power generation", "LNG", "Special Economic Zone"],
        "major_trading_partners": ["China", "Middle East", "Africa", "Europe"],
        "business_size_approx": "India's largest private port. Multi-billion USD throughput.",
        "major_players": ["Adani Ports", "Adani Power", "Kutch Copper smelter"],
        "cluster_synergies": "Integrated port-industrial city model. LNG terminal, power plants, copper smelter, logistics SEZ all co-located on a single planned campus.",
        "year_of_existence_origin": "1998"
    },
    {
        "id": "cluster_108", "name": "Barabanki Rose Oil & Medicinal Plants Cluster",
        "location": {"city": "Barabanki", "state": "Uttar Pradesh", "approx_lat": 26.9258, "approx_lng": 81.1897},
        "category": "Agri & Aroma Chemicals", "products": ["Rose (Gulab) attar", "Menthol", "Khus essential oil"],
        "major_trading_partners": ["Middle East (Rosewater & Attar)", "Europe (Fragrance industry)"],
        "business_size_approx": "₹2,000+ Crores. UP is largest menthol producer globally.",
        "major_players": ["A. Rahman & Sons", "Kannauj Attar Cooperatives"],
        "cluster_synergies": "Kannauj–Barabanki corridor is India's 'Grasse' (French perfume center equivalent). Traditional deg-bhapka distillation methods still preserving premium quailty.",
        "year_of_existence_origin": "Mughal era (17th Century)"
    },
    {
        "id": "cluster_109", "name": "Ludhiana Rubber Goods Cluster",
        "location": {"city": "Ludhiana", "state": "Punjab", "approx_lat": 30.9010, "approx_lng": 75.8523},
        "category": "Rubber Goods", "products": ["Bicycle tyres", "O-rings", "Industrial rubber parts"],
        "major_trading_partners": ["Domestic market (auto & bicycle industry)"],
        "business_size_approx": "₹2,000+ Crores. Parasitic to Ludhiana bicycle/auto ecosystem.",
        "major_players": ["Ralson India", "Speedways Rubber"],
        "cluster_synergies": "Natural by-product of being India's bicycle capital — rubber tyres and tubes needed in massive volumes locally.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_110", "name": "Rajpipla Forging & Tribal Craft Cluster",
        "location": {"city": "Rajpipla", "state": "Gujarat", "approx_lat": 21.8703, "approx_lng": 73.4929},
        "category": "Forging & Tribal Handicrafts", "products": ["Steel forgings", "Warli/Pithora tribal art"],
        "major_trading_partners": ["Domestic auto OEMs", "Domestic tribal craft market"],
        "business_size_approx": "Small but growing. SFURTI supported for crafts.",
        "major_players": ["Gujarat Tribal Development Corporation (GTDC)"],
        "cluster_synergies": "Steel forgings leverage proximity to Ankleshwar chemical & steel ecosystems. Tribal crafts getting e-commerce boost via government portals.",
        "year_of_existence_origin": "Forgings: 1990s; Tribal crafts: ancient"
    },
    {
        "id": "cluster_111", "name": "Dharamsala Handicrafts & Tibetan Arts Cluster",
        "location": {"city": "Dharamsala", "state": "Himachal Pradesh", "approx_lat": 32.2190, "approx_lng": 76.3234},
        "category": "Handicrafts & Tourism", "products": ["Tibetan carpets", "Thangka paintings", "Wooden artefacts"],
        "major_trading_partners": ["USA", "Europe", "Australia (Diaspora buyers)"],
        "business_size_approx": "₹500 Crores including tourism. Niche global market.",
        "major_players": ["Tibetan Handicraft Cooperative", "TIHCP-supported artisans"],
        "cluster_synergies": "Exile Tibetan government (CTA) based here has institutionalized craft training and export promotion for keeping culture alive.",
        "year_of_existence_origin": "1960 (Post Tibetan exodus)"
    },
    {
        "id": "cluster_112", "name": "Nashik Grape & Onion Agri Cluster",
        "location": {"city": "Nashik", "state": "Maharashtra", "approx_lat": 19.9975, "approx_lng": 73.7898},
        "category": "Agri-Processing", "products": ["Grapes (table & raisin)", "Onion (dehydrated)", "Pomegranates"],
        "major_trading_partners": ["Europe (grapes)", "Bangladesh/SE Asia (Onion)", "Middle East"],
        "business_size_approx": "₹8,000 Crores. Largest grape/onion production district.",
        "major_players": ["Sahyadri Farms (FPO)", "Mahagrapes", "Local cold chain operators"],
        "cluster_synergies": "APEDA GI-promoted 'Nashik Grapes'. The Sahyadri FPO model is cited as India's most successful farmer-producer organization.",
        "year_of_existence_origin": "1970s (Post-Green Revolution diversification)"
    },
    {
        "id": "cluster_113", "name": "Jodhpur Mustard Oil & Spice Cluster",
        "location": {"city": "Jodhpur", "state": "Rajasthan", "approx_lat": 26.2389, "approx_lng": 73.0243},
        "category": "Agri-Processing", "products": ["Mustard oil", "Spice powders", "Haldi", "Coriander"],
        "major_trading_partners": ["Domestic (Central Indian states)", "Middle East"],
        "business_size_approx": "₹1,500 Crores. Rajasthan is largest coriander & mustard producer.",
        "major_players": ["Rajasthan Oil Industries", "Local kacchi ghani mills"],
        "cluster_synergies": "Direct proximity to mustard and coriander fields of Barmer/Jodhpur. Traditional kacchi ghani (cold press) extraction premium growing with organic trend.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_114", "name": "Kathua Textile & Light Engineering Cluster",
        "location": {"city": "Kathua", "state": "Jammu & Kashmir", "approx_lat": 32.3784, "approx_lng": 75.5156},
        "category": "Textiles & Engineering", "products": ["Acrylic yarn", "Steel pipes", "Light engineering"],
        "major_trading_partners": ["Domestic (North India)"],
        "business_size_approx": "₹3,000+ Crores",
        "major_players": ["Vardhman Yarns & Threads (large plant here)", "Several light engineering MSMEs"],
        "cluster_synergies": "J&K industrial incentive packages (pre-2019 Article 370) drew massive investments. State SIDCO estates provide infrastructure.",
        "year_of_existence_origin": "1990s (Incentive-driven)"
    },
    {
        "id": "cluster_115", "name": "Ballabgarh Chemical Cluster",
        "location": {"city": "Ballabgarh", "state": "Haryana", "approx_lat": 28.3423, "approx_lng": 77.3203},
        "category": "Chemicals", "products": ["Paint pigments", "Specialty chemicals", "Polymer compounds"],
        "major_trading_partners": ["Domestic industry", "Middle East"],
        "business_size_approx": "₹5,000 Crores. Part of the Faridabad-Ballabgarh industrial belt.",
        "major_players": ["Asian Paints plant", "Berger Paints plant", "Pidilite downstream"],
        "cluster_synergies": "Direct NH-44 connectivity to Delhi for just-in-time delivery to construction market. Dense chemical raw material supplier network.",
        "year_of_existence_origin": "1980s"
    },
    {
        "id": "cluster_116", "name": "Pune Forging Cluster",
        "location": {"city": "Pune", "state": "Maharashtra", "approx_lat": 18.5204, "approx_lng": 73.8567},
        "category": "Engineering", "products": ["Crankshafts", "Connecting rods", "Gear blanks", "Axle beams"],
        "major_trading_partners": ["Germany", "USA", "Japan (auto OEMs)"],
        "business_size_approx": "₹20,000 Crores. Pune is India's largest forging hub.",
        "major_players": ["Bharat Forge", "Kalyani Steels", "Mahindra Forgings"],
        "cluster_synergies": "Bharat Forge acts as anchor for dozens of MSME forging sub-suppliers. Major forge dies, heat treatment and machining ecosystem co-located.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_117", "name": "Hapur Pillowcase & Home Textile Cluster",
        "location": {"city": "Hapur", "state": "Uttar Pradesh", "approx_lat": 28.7304, "approx_lng": 77.7756},
        "category": "Textiles", "products": ["Pillowcases", "Bed sheets", "Cotton home textiles"],
        "major_trading_partners": ["Domestic (pan-India wholesale)"],
        "business_size_approx": "₹3,000+ Crores. Large volume cheap home textile producer.",
        "major_players": ["Various wholesale-oriented MSME powerlooms"],
        "cluster_synergies": "Hapur's proximity to Delhi NCR markets allows same-day delivery to Sadar Bazar (Asia's largest wholesale market). Low-cost labor advantage.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_118", "name": "Rampur Flavors & Knife Cluster",
        "location": {"city": "Rampur", "state": "Uttar Pradesh", "approx_lat": 28.8184, "approx_lng": 79.0289},
        "category": "Cutlery & Food Processing", "products": ["Rampur knives (Rampuri chaaku)", "Attar (fragrances)"],
        "major_trading_partners": ["Domestic", "Middle East (fragrance)"],
        "business_size_approx": "Niche. ₹200 Crores. Strongly GI-associated.",
        "major_players": ["Local artisan smiths", "Perfumery families"],
        "cluster_synergies": "Nawab of Rampur's historical patronage of crafts built a micro-ecosystem of specialized smiths, cutlers and perfumers.",
        "year_of_existence_origin": "18th Century"
    },
    {
        "id": "cluster_119", "name": "Kachchh Salt Cluster",
        "location": {"city": "Rann of Kutch", "state": "Gujarat", "approx_lat": 23.7331, "approx_lng": 69.8597},
        "category": "Minerals", "products": ["Sea salt", "Industrial salt", "Chemical-grade salt"],
        "major_trading_partners": ["Chlor-alkali industry (Domestic)", "Japan", "Southeast Asia"],
        "business_size_approx": "India produces 29 million MT of salt, 80% from Gujarat Rann. Multi-billion Crore sector.",
        "major_players": ["Tata Chemicals (Mithapur)", "RSIL (Rajasthan Salts)", "Agarkhar Chemicals"],
        "cluster_synergies": "Seasonal Agaria salt-farming community. Unique seasonal flooding-drying cycle of Rann surfaces creating natural salt pans.",
        "year_of_existence_origin": "Ancient (Harappan civilization traded salt here)"
    },
    {
        "id": "cluster_120", "name": "Coimbatore Wet Grinder Cluster",
        "location": {"city": "Coimbatore", "state": "Tamil Nadu", "approx_lat": 11.0168, "approx_lng": 76.9558},
        "category": "Consumer Durables Engineering", "products": ["Wet grinders", "Table top grinders", "Mixers"],
        "major_trading_partners": ["Domestic", "Sri Lanka", "Malaysia (Tamil diaspora)", "Middle East"],
        "business_size_approx": "₹3,000 Crores. Controls ~70% of India's wet grinder production.",
        "major_players": ["Ultra (Premier Industries)", "Sowbaghya", "Butterfly", "Elgi Ultra"],
        "cluster_synergies": "Stone-grinding knowledge from Coimbatore's tool & casting base fused with its electrical motor expertise to create this niche product category.",
        "year_of_existence_origin": "1955"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
