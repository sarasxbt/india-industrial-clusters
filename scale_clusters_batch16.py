import json

new_clusters = [
    {
        "id": "cluster_371", "name": "Pithoragarh Himalayan Herbs & Craft Cluster (Uttarakhand)",
        "location": {"city": "Pithoragarh", "state": "Uttarakhand", "approx_lat": 29.5827, "approx_lng": 80.2180},
        "category": "Herbal Products & Handicrafts", "products": ["Himalayan medicinal herbs", "Ringal bamboo crafts", "Aipan folk art"],
        "major_trading_partners": ["Domestic pharma/FMCG", "Europe (organic herbs)"],
        "business_size_approx": "₹500 Crores. NHPB (National Herbal Plants Board) supported.",
        "major_players": ["Himalayan Herbal Farmers Cooperatives", "Dabur India (sourcing)", "Himalaya Drug Co (sourcing)"],
        "cluster_synergies": "Greater Himalayas: 8,000+ medicinal plant species. High-altitude herbs (Jatamansi, Kutki, Himalayan Yew) are globally rare. Patanjali buys from local farmers. Kumaon Aipan folk art gaining craft market traction.",
        "year_of_existence_origin": "Ancient. Organized: 1990s."
    },
    {
        "id": "cluster_372", "name": "Amreli Groundnut & Wind Energy Cluster (Gujarat)",
        "location": {"city": "Amreli", "state": "Gujarat", "approx_lat": 21.6040, "approx_lng": 71.2224},
        "category": "Agri-Processing & Wind Energy", "products": ["Groundnut", "Groundnut oil", "Wind power"],
        "major_trading_partners": ["China (groundnut cake)", "Europe (groundnut oil)", "Domestic grid (wind)"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["Adani Wilmar (oil)", "Suzlon Energy (wind turbines)", "Local solvent extraction plants"],
        "cluster_synergies": "Saurashtra's wind corridor (Arabian Sea) makes Amreli coast a premium wind energy zone. Groundnut grows in the same sandy coastal soil. Suzlon's manufacturing base in Gujarat.",
        "year_of_existence_origin": "Groundnut: pre-independence. Wind: 2000s."
    },
    {
        "id": "cluster_373", "name": "Banaskantha Castor & Cotton Cluster (Gujarat)",
        "location": {"city": "Deesa/Banaskantha", "state": "Gujarat", "approx_lat": 24.2538, "approx_lng": 72.2013},
        "category": "Agri-Processing & Chemicals", "products": ["Castor oil", "Castor seeds", "Cotton", "Potatoes"],
        "major_trading_partners": ["China (castor oil)", "Europe", "Southeast Asia (castor derivatives)"],
        "business_size_approx": "₹8,000 Crores. India produces 85% of world's castor oil — mostly Gujarat.",
        "major_players": ["Jayant Agro Organics (largest castor oil processor globally)", "Itoh Oil (Japan plant in Banaskantha)"],
        "cluster_synergies": "India's castor dominance is absolute (85% global share). Deesa is Asia's largest potato trading mandi. Castor oil is critical for bio-lubricants, cosmetics, pharma, and aviation jet fuel.",
        "year_of_existence_origin": "Pre-independence (castor). Modern processing: 1960s."
    },
    {
        "id": "cluster_374", "name": "Narmada-Tapi Agro & Tribal Cluster (Gujarat)",
        "location": {"city": "Rajpipla/Bharuch", "state": "Gujarat", "approx_lat": 21.8703, "approx_lng": 73.4929},
        "category": "Agri-Processing & Tribal Crafts", "products": ["Rice", "Maize", "Tribal crafts (Warli paintings)", "Bamboo products"],
        "major_trading_partners": ["Domestic market", "Europe (tribal craft)"],
        "business_size_approx": "₹3,000 Crores. GTDC-supported tribal economy.",
        "major_players": ["GTDC (Gujarat Tribal Development Corporation)", "Tapi Valley Farmers Cooperative"],
        "cluster_synergies": "Narmada river irrigated plains. Tribal populations (Bhils, Gamit) create unique Warli and Pithora art market. Narmada Dam (Sardar Sarovar) water enables expanded irrigation.",
        "year_of_existence_origin": "Pre-independence. Organized: 1980s."
    },
    {
        "id": "cluster_375", "name": "Surat Textile Retail & Fashion Cluster",
        "location": {"city": "Surat", "state": "Gujarat", "approx_lat": 21.1702, "approx_lng": 72.8311},
        "category": "Textile Retail & Fashion", "products": ["Synthetic sarees", "Dress materials", "Embroidered fabrics", "Fashion textiles"],
        "major_trading_partners": ["Pan-India retail (25,000+ fabric shops)", "Middle East (ethnic fashion)"],
        "business_size_approx": "₹1,00,000+ Crores. India's largest textile market by volume.",
        "major_players": ["Surat Textile Market Association", "Thousands of wholesale fabric merchants", "Nalli (multi-city chain sourcing)"],
        "cluster_synergies": "Ring Road fabric market complex has 75,000+ shops — world's single largest fabric retail concentration. Jet looms produce sarees/dress materials for India's entire retail trade. Same-day B2B logistics to Mumbai.",
        "year_of_existence_origin": "1960s (Synthetic textiles revolution)"
    },
    {
        "id": "cluster_376", "name": "Navsari Sugarcane & Sericulture Cluster",
        "location": {"city": "Navsari", "state": "Gujarat", "approx_lat": 20.9516, "approx_lng": 72.9259},
        "category": "Agri-Processing & Silk", "products": ["Sugar", "Ghee", "Silk (Parsi-Navsari tradition)"],
        "major_trading_partners": ["Domestic market"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Navsari Agricultural University", "Parsi Charitable Societies (agro cooperatives)"],
        "cluster_synergies": "South Gujarat sugarcane belt. Navsari is birthplace of Gujarat's agricultural university. Parsi community (Zoroastrian migrants from Iran) historically pioneered orchards and commercial farming here.",
        "year_of_existence_origin": "Pre-independence. University: 1968."
    },
    {
        "id": "cluster_377", "name": "Rajasthan Defense Corridor (Jodhpur-Jaipur)",
        "location": {"city": "Jodhpur/Jaipur", "state": "Rajasthan", "approx_lat": 27.0238, "approx_lng": 74.2179},
        "category": "Defense Manufacturing", "products": ["Ammunition", "Vehicles", "Electronics", "Aerospace components"],
        "major_trading_partners": ["Indian Armed Forces (MoD)", "Friendly countries (export aspirations)"],
        "business_size_approx": "₹20,000+ Crores (planned). Rajasthan Defense Corridor notified.",
        "major_players": ["OFB (Ordnance Factory Board) units", "Mahindra Defense", "Bharat Dynamics (BDL units)"],
        "cluster_synergies": "Rajasthan has India's largest army (Western Command) — massive captive defense procurement. Jodhpur is IAF's most powerful air base. RIICO developing 100+ acre defense estates.",
        "year_of_existence_origin": "2019 (Rajasthan Defense Corridor notified)"
    },
    {
        "id": "cluster_378", "name": "UP Defense Corridor (Lucknow-Aligarh-Agra)",
        "location": {"city": "Lucknow/Kanpur", "state": "Uttar Pradesh", "approx_lat": 26.8467, "approx_lng": 80.9462},
        "category": "Defense Manufacturing", "products": ["Small arms", "Ammunition", "Missiles (BrahMos unit)", "Defense electronics"],
        "major_trading_partners": ["Indian Armed Forces (MoD)", "Export aspirations to friendly nations"],
        "business_size_approx": "₹50,000+ Crores planned. India's largest notified defense corridor.",
        "major_players": ["Bharat Dynamics Ltd (BDL Lucknow)", "BrahMos Aerospace Lucknow unit", "HAL Lucknow", "Defence Expo"],
        "cluster_synergies": "Bundelkhand + Purvanchal UP corridor. Six dedicated defense nodes (Agra, Aligarh, Lucknow, Kanpur, Chitrakoot, Jhansi). Defence Expo 2020/2022 held at Lucknow. Ordnance Factory Kanpur (one of oldest — 1801).",
        "year_of_existence_origin": "2018 (Notified). Historical: 1801 (Kanpur OFB)."
    },
    {
        "id": "cluster_379", "name": "Tamil Nadu Defense Corridor (Chennai-Coimbatore)",
        "location": {"city": "Chennai/Hosur", "state": "Tamil Nadu", "approx_lat": 13.0827, "approx_lng": 80.2707},
        "category": "Defense & Aerospace Manufacturing", "products": ["Aerospace components", "Naval equipment", "Defense electronics"],
        "major_trading_partners": ["Indian Armed Forces", "Global defense OEM supply chains"],
        "business_size_approx": "₹20,000+ Crores planned. Tamil Nadu defense and aerospace ecosystem.",
        "major_players": ["L&T Kattupalli (shipyard)", "DRS Defense (Hosur)", "Bharat Electronics Ltd (Chennai plant)", "Airbus Helicopters (supply chain)"],
        "cluster_synergies": "Tamil Nadu's auto and electronics precision engineering adapts to defense standards. DRDO CVRDE (Combat Vehicles Research — tanks) in Chennai. Arjun Main Battle Tank designed here.",
        "year_of_existence_origin": "1960s (CVRDE). Defense corridor: 2021."
    },
    {
        "id": "cluster_380", "name": "Andhra Pradesh Semiconductor & EV Cluster",
        "location": {"city": "Tirupati/Amaravati", "state": "Andhra Pradesh", "approx_lat": 16.5061, "approx_lng": 80.6480},
        "category": "Semiconductors & Electric Vehicles", "products": ["Semiconductor components", "EV batteries", "Solar cells"],
        "major_trading_partners": ["Global electronics supply chains", "USA", "Japan"],
        "business_size_approx": "₹50,000+ Crores planned. AP aggressively attracting semiconductor investment.",
        "major_players": ["Foxconn (AP plant)", "Tata Electronics (upcoming)", "IndiaStack (digital)"],
        "cluster_synergies": "AP's IT SEZ (Sri City, Visakhapatnam) creates electronics ecosystem base. Proximity to Bengaluru talent. New state capital Amaravati planning Smart City semiconductor park. APSEZ (AP Special Economic Zone) incentives.",
        "year_of_existence_origin": "2020s (New initiative)"
    },
    {
        "id": "cluster_381", "name": "Saurashtra Cotton Ginning Extended Cluster",
        "location": {"city": "Rajkot/Surendranagar", "state": "Gujarat", "approx_lat": 22.7181, "approx_lng": 71.1617},
        "category": "Cotton & Agri", "products": ["Cotton bales", "Cottonseed oil", "Cottonseed cake"],
        "major_trading_partners": ["Bangladesh", "China", "Vietnam (for garment factories)"],
        "business_size_approx": "₹15,000+ Crores. Gujarat is India's largest cotton producer.",
        "major_players": ["CG Foods (cottonseed)", "Gujcomasol (cooperative marketing)", "KWL (Keval Wadhwa Ltd)"],
        "cluster_synergies": "Bt cotton transformed Gujarat into India's #1 cotton state post-2002. Saurashtra's 3,000+ ginning factories process raw cotton into lint. Cotton seed cake is premium cattle feed.",
        "year_of_existence_origin": "Pre-independence. Bt cotton boom: 2002."
    },
    {
        "id": "cluster_382", "name": "Palghar-Boisar Chemical & Engineering Cluster",
        "location": {"city": "Boisar/Palghar", "state": "Maharashtra", "approx_lat": 19.7969, "approx_lng": 72.7647},
        "category": "Chemicals & Engineering", "products": ["Inorganic chemicals", "Formulations", "Nuclear fuel components (BARC nearby)"],
        "major_trading_partners": ["Domestic industrial buyers"],
        "business_size_approx": "₹10,000 Crores.",
        "major_players": ["Nuclear Fuel Complex (BARC Tarapur)", "Aarti Industries (unit)", "Tata Chemicals (unit)"],
        "cluster_synergies": "Tarapur Atomic Power Station (India's first nuclear plant, 1969). Chemical MSMEs clustered for Bhiwandi-Thane supply chains. NH-48 Mumbai-Ahmedabad highway proximity.",
        "year_of_existence_origin": "1969 (TAPS). Chemical: 1970s."
    },
    {
        "id": "cluster_383", "name": "Hyderabad Bulk Drug API Cluster",
        "location": {"city": "Hyderabad (Bollaram/Jeedimetla)", "state": "Telangana", "approx_lat": 17.5050, "approx_lng": 78.4205},
        "category": "Bulk Drugs & APIs", "products": ["Active Pharmaceutical Ingredients (APIs)", "Intermediates", "Bioequivalent formulations"],
        "major_trading_partners": ["USA (largest buyer)", "EU", "Africa"],
        "business_size_approx": "₹1,50,000+ Crores. Hyderabad = world's largest API cluster.",
        "major_players": ["Dr. Reddy's Laboratories", "Aurobindo Pharma", "Divi's Laboratories", "MSN Laboratories", "Laurus Labs"],
        "cluster_synergies": "Hyderabad's pharma cluster produces 33% of global API exports. IDA Bollaram, Jeedimetla, Pashamylaram — three industrial zones. CETP systems managed collectively. NIPER (National Institute of Pharma Education) talent.",
        "year_of_existence_origin": "1980s (Deccan pharma expansion)"
    },
    {
        "id": "cluster_384", "name": "Kochi Smart City & Marine Biotech Cluster",
        "location": {"city": "Kochi", "state": "Kerala", "approx_lat": 9.9312, "approx_lng": 76.2673},
        "category": "Smart City & Marine Biotech", "products": ["Marine biotech products", "Smart City services", "IT/ITES", "Fish oil omega-3"],
        "major_trading_partners": ["Global pharma (omega-3)", "Global IT buyers"],
        "business_size_approx": "₹20,000+ Crores.",
        "major_players": ["Infopark Kochi", "UST Global", "OmniActive Health (fish oil)", "Waterland Technologies"],
        "cluster_synergies": "Kerala's coastal biodiversity supports marine biotech (microalgae, fish processing). CMFRI (Central Marine Fisheries Research Institute) HQ in Kochi. Smart City Kochi metro + Infopark IT ecosystem.",
        "year_of_existence_origin": "1990s (Infopark). Marine biotech: 2010s."
    },
    {
        "id": "cluster_385", "name": "Chandigarh IT & Engineering Cluster",
        "location": {"city": "Chandigarh", "state": "Punjab/Haryana (UT)", "approx_lat": 30.7333, "approx_lng": 76.7794},
        "category": "IT & Light Engineering", "products": ["IT services", "Engineering goods", "Pharma (Baddi proximity)"],
        "major_trading_partners": ["Global (IT)", "Pan-India (pharma)"],
        "business_size_approx": "₹20,000+ Crores.",
        "major_players": ["Infosys BPO", "Dell India (R&D)", "Quark Media", "PEC University of Technology"],
        "cluster_synergies": "Le Corbusier's planned city + IIT Ropar + PEC + NIPER Mohali create North India's strongest knowledge-tech ecosystem. Chandigarh Tech Park. Gateway to Baddi/Panchkula/Mohali pharma-IT triangle.",
        "year_of_existence_origin": "1953 (Chandigarh founded). IT: 1990s."
    },
    {
        "id": "cluster_386", "name": "Varanasi-Mirzapur Stone Quarrying Cluster",
        "location": {"city": "Mirzapur", "state": "Uttar Pradesh", "approx_lat": 25.1458, "approx_lng": 82.5698},
        "category": "Construction Materials", "products": ["Vindhyan sandstone", "Chunar sandstone", "Stone flooring"],
        "major_trading_partners": ["Middle East (premium sandstone)", "Europe", "Domestic construction"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Local quarry operators", "Stone exporters from Varanasi"],
        "cluster_synergies": "Chunar sandstone was used in Ashoka Pillars. Vindhyan formation limestone and sandstone. Unique pink/buff sandstone exported for heritage restoration globally.",
        "year_of_existence_origin": "3rd Century BC (Ashoka era). Modern: 1950s."
    },
    {
        "id": "cluster_387", "name": "Meerut Scissors & Cutlery Cluster",
        "location": {"city": "Meerut", "state": "Uttar Pradesh", "approx_lat": 28.9845, "approx_lng": 77.7064},
        "category": "Cutlery & Hardware", "products": ["Scissors", "Knives", "Surgical scissors", "Tailoring scissors"],
        "major_trading_partners": ["Middle East", "Africa", "Domestic wholesale"],
        "business_size_approx": "₹2,000 Crores. Meerut produces 70% of India's scissors.",
        "major_players": ["Meerut Cutlery Association MSMEs"],
        "cluster_synergies": "Unique steel heat-treating and forging skills for scissors. Adjacent to Meerut sports goods cluster — shared metal-working artisan base. Low-cost labor advantage vs Sialkot (Pakistan).",
        "year_of_existence_origin": "British era (1890s)"
    },
    {
        "id": "cluster_388", "name": "Ramnagar Jaggery (Gur) Cluster",
        "location": {"city": "Muzaffarnagar/Ramnagar", "state": "Uttar Pradesh", "approx_lat": 29.3732, "approx_lng": 77.6973},
        "category": "Agri-Processing", "products": ["Jaggery (Gur)", "Khandsari sugar", "Desi Ghee"],
        "major_trading_partners": ["Domestic (North India)", "Middle East (organic gur export)"],
        "business_size_approx": "₹5,000 Crores. Western UP jaggery cluster.",
        "major_players": ["Local kolhu (bullock-press) and semi-mechanical jaggery units"],
        "cluster_synergies": "Western UP's sugarcane belt feeds thousands of jaggery production units alongside sugar mills. Gur (jaggery) has cultural significance in India — consumed daily. Premium organic Gur is growing export market.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_389", "name": "Puri-Bhubaneswar Medical Tourism Cluster",
        "location": {"city": "Bhubaneswar", "state": "Odisha", "approx_lat": 20.2961, "approx_lng": 85.8245},
        "category": "Healthcare & Medical Tourism", "products": ["Multi-specialty healthcare", "Cancer treatment", "Organ transplants"],
        "major_trading_partners": ["Bangladesh (largest medical tourist sender)", "Northeast India"],
        "business_size_approx": "₹5,000 Crores. Bhubaneswar is Eastern India's medical hub.",
        "major_players": ["AIIMS Bhubaneswar", "Apollo Hospital Bhubaneswar", "Aditya Care Hospitals"],
        "cluster_synergies": "AIIMS Bhubaneswar + Apollo creates Eastern India's most advanced tertiary care concentration. Bangladesh sends 500,000+ medical tourists to India — Odisha captures this via proximity.",
        "year_of_existence_origin": "2012 (AIIMS established). Medical cluster: 2000s."
    },
    {
        "id": "cluster_390", "name": "Bikaner Ceramic & Gypsum Extended Cluster",
        "location": {"city": "Bikaner", "state": "Rajasthan", "approx_lat": 28.0229, "approx_lng": 73.3119},
        "category": "Minerals & Ceramics", "products": ["Gypsum (high purity)", "Quartz", "Feldspar", "Ceramic raw materials"],
        "major_trading_partners": ["Domestic ceramics & cement industry", "Middle East"],
        "business_size_approx": "₹4,000 Crores.",
        "major_players": ["RSMML (Rajasthan State Mines)", "Local mineral processing units"],
        "cluster_synergies": "Bikaner-Barmer mineral belt has world-class gypsum (one of purest grades). Quartz for glass and silicon industry. Feldspar for ceramics and glass industry in Rajasthan/Gujarat.",
        "year_of_existence_origin": "1950s"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
