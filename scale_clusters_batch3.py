import json
import os

new_clusters = [
    {
        "id": "cluster_046", "name": "Ludhiana Hosiery & Garments Cluster",
        "location": {"city": "Ludhiana", "state": "Punjab", "approx_lat": 30.9010, "approx_lng": 75.8523},
        "category": "Textiles & Garments", "products": ["Woolen knitwear", "Thermal innerwear", "Socks", "Acrylic yarn"],
        "major_trading_partners": ["Middle East", "Russia", "Europe", "Domestic"],
        "business_size_approx": "₹10,000+ Crores, largest woolen cluster in India.",
        "major_players": ["Monte Carlo", "Oswal Woollen Mills", "Dharampal Satyapal (DS)"],
        "cluster_synergies": "Shared yarn dyeing infrastructure. Dense concentration of flat-knitting machine vendors and finishing units within same mohalla (locality).",
        "year_of_existence_origin": "1920s"
    },
    {
        "id": "cluster_047", "name": "Rajnandgaon Steel & Iron Cluster",
        "location": {"city": "Rajnandgaon", "state": "Chhattisgarh", "approx_lat": 21.0972, "approx_lng": 81.0291},
        "category": "Steel & Metals", "products": ["Sponge iron", "Steel billets", "TMT bars"],
        "major_trading_partners": ["Domestic construction market"],
        "business_size_approx": "₹5,000 Crores, 50+ sponge iron plants",
        "major_players": ["Shree Shakthi Ispat", "Monnet Ispat", "Local sponge iron units"],
        "cluster_synergies": "Proximity to high-grade iron ore of Bailadila mines and cheap Chhattisgarh coal. Dense captive power plant networks.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_048", "name": "Nagpur Orange & Agri-processing Cluster",
        "location": {"city": "Nagpur", "state": "Maharashtra", "approx_lat": 21.1458, "approx_lng": 79.0882},
        "category": "Food Processing", "products": ["Orange juice concentrates", "Pulp", "Essential oils", "Agri-commodities"],
        "major_trading_partners": ["Middle East", "Europe", "Domestic"],
        "business_size_approx": "₹2,000+ Crores. Nagpur orange is GI-tagged globally.",
        "major_players": ["Mahanand Dairies", "Local processing co-ops", "National Citrus Mission plants"],
        "cluster_synergies": "Sitting in the 'Orange Bowl' of Vidarbha with optimal soil. Railway junction city enabling pan-India cold chain distribution.",
        "year_of_existence_origin": "1950s (Modernized in 1990s)"
    },
    {
        "id": "cluster_049", "name": "Aurangabad Auto & Pharma Cluster",
        "location": {"city": "Aurangabad", "state": "Maharashtra", "approx_lat": 19.8762, "approx_lng": 75.3433},
        "category": "Automotive & Pharma", "products": ["Two-wheelers", "Auto components", "Formulation drugs"],
        "major_trading_partners": ["Global (via Bajaj/Skoda/Wabco)", "Africa (Auto)"],
        "business_size_approx": "₹30,000+ Crore corridor. Multi-sector mega cluster.",
        "major_players": ["Bajaj Auto", "Skoda (VW India)", "Wabco India", "Lupin", "Cipla"],
        "cluster_synergies": "Proximity to Chennai-Mumbai Industrial Corridor (DMIC). Strong MIDC estates providing plug-and-play infrastructure. Aurangabad Industrial Cities (AURIC).",
        "year_of_existence_origin": "1970s (Bajaj moved Bajaj Auto here)"
    },
    {
        "id": "cluster_050", "name": "Chennai Automotive Cluster",
        "location": {"city": "Chennai", "state": "Tamil Nadu", "approx_lat": 13.0827, "approx_lng": 80.2707},
        "category": "Automotive", "products": ["Cars", "Commercial vehicles", "Auto components", "Tyres"],
        "major_trading_partners": ["Europe", "USA", "Middle East", "Southeast Asia"],
        "business_size_approx": "Called 'Detroit of Asia'. >30% of India's vehicle exports. ₹1.5+ Lakh Crores.",
        "major_players": ["Hyundai India", "Ford (historically)", "Nissan-Renault", "Royal Enfield", "MRF", "Apollo Tyres"],
        "cluster_synergies": "Ennore deep-water port for CKD imports and automobile exports. Dense Tier 1/2/3 supplier park along NH66/NH48 corridors.",
        "year_of_existence_origin": "1950s-60s (Hyundai cemented global status in 1998)"
    },
    {
        "id": "cluster_051", "name": "Sriperumbudur Electronics Cluster",
        "location": {"city": "Sriperumbudur", "state": "Tamil Nadu", "approx_lat": 12.9716, "approx_lng": 79.9476},
        "category": "Electronics & Technology", "products": ["Smartphones", "Laptops", "Electronics components"],
        "major_trading_partners": ["Global (through Nokia, Foxconn, Samsung supply chains)"],
        "business_size_approx": "Multi-billion dollar SEZ. Apple's largest India production location.",
        "major_players": ["Foxconn", "Pegatron", "Samsung", "Nokia", "Flextronics", "Tata Electronics"],
        "cluster_synergies": "Plug-and-play SIPCOT sheds. Air cargo proximity to Chennai airport for just-in-time manufacturing. PLI scheme beneficiary.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_052", "name": "Jodhpur Handicrafts & Furniture Cluster",
        "location": {"city": "Jodhpur", "state": "Rajasthan", "approx_lat": 26.2389, "approx_lng": 73.0243},
        "category": "Handicrafts & Furniture", "products": ["Wrought iron furniture", "Antique reproduction furniture", "Block-print textiles"],
        "major_trading_partners": ["USA", "UK", "Europe", "Australia"],
        "business_size_approx": "₹2,500 Crores. India's largest wrought iron furniture hub.",
        "major_players": ["Various large exporter firms supplying to West Elm, Pottery Barn, IKEA"],
        "cluster_synergies": "Local artisans combining metal-work and wood-work traditions. Huge container-load FCL exports directly from Jodhpur ICD (dry port).",
        "year_of_existence_origin": "1970s (Spurred by foreign home furnishing demand)"
    },
    {
        "id": "cluster_053", "name": "Pondicherry Apparel Cluster",
        "location": {"city": "Puducherry", "state": "Puducherry", "approx_lat": 11.9416, "approx_lng": 79.8083},
        "category": "Garments & Apparel", "products": ["Woven garments", "Shirts", "Trousers"],
        "major_trading_partners": ["Europe", "USA", "Japan"],
        "business_size_approx": "₹2,000+ Crores, strong 100% EOU cluster.",
        "major_players": ["DPS Clothing (for Perry Ellis)", "Rajlakshmi Cotton Mills"],
        "cluster_synergies": "Tax advantages as Union Territory. Skilled Tamil weaving/stitching workforce. Close proximity to Chennai raw material suppliers.",
        "year_of_existence_origin": "1980s"
    },
    {
        "id": "cluster_054", "name": "Bidar Bidriware Cluster",
        "location": {"city": "Bidar", "state": "Karnataka", "approx_lat": 17.9104, "approx_lng": 77.5199},
        "category": "Handicrafts", "products": ["Bidriware (Zinc-copper alloy with silver inlay)", "Decorative items"],
        "major_trading_partners": ["Global (Premium craft buyers)", "Domestic (Niche gifting)"],
        "business_size_approx": "Niche GI-tagged craft (~₹100+ Crores), ~8,000 artisan families",
        "major_players": ["Bidri Craft Societies", "CAPART-supported cooperatives"],
        "cluster_synergies": "Unique to Bidar's specific soil chemistry which is required for the oxidation darkening process. Cannot be replicated elsewhere.",
        "year_of_existence_origin": "14th Century (Introduced by Persian craftsmen under Bahami Sultans)"
    },
    {
        "id": "cluster_055", "name": "Jalgaon Gold & Banana Cluster",
        "location": {"city": "Jalgaon", "state": "Maharashtra", "approx_lat": 21.0077, "approx_lng": 75.5626},
        "category": "Gems & Agri-Processing", "products": ["Gold jewellery", "Banana trading", "Banana-derived products"],
        "major_trading_partners": ["Middle East (Bananas)", "Domestic (Gold Jewellery)"],
        "business_size_approx": "Largest banana production district in India; prominent local gold market.",
        "major_players": ["Local Khandesh gold traders", "Agricultural cooperatives"],
        "cluster_synergies": "Jalgaon gold jewellery is a hallmark product known across Maharashtra. Banana growing prosperity fueled capital into gold market.",
        "year_of_existence_origin": "Gold: 1950s; Banana: centuries old"
    },
    {
        "id": "cluster_056", "name": "Vellore Tannery Cluster",
        "location": {"city": "Vellore", "state": "Tamil Nadu", "approx_lat": 12.9165, "approx_lng": 79.1325},
        "category": "Leather", "products": ["Finished & semi-finished leather", "Upper leather for shoes"],
        "major_trading_partners": ["Italy", "Germany", "UK", "China"],
        "business_size_approx": "₹2,000+ Crores. Dense cluster of modern chrome tanneries.",
        "major_players": ["Alvia Leathers", "Vellore Leather Units", "CLRI-supported MSMEs"],
        "cluster_synergies": "Proximity to CLRI (Central Leather Research Institute, Chennai) for technical upgrades. Palar river historically aided leather washing.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_057", "name": "Navsari & Valsad Textile Cluster",
        "location": {"city": "Navsari", "state": "Gujarat", "approx_lat": 20.9467, "approx_lng": 72.9520},
        "category": "Textiles", "products": ["Embroidery fabrics", "Zari work", "Sarees"],
        "major_trading_partners": ["Middle East", "Africa", "NRI Market"],
        "business_size_approx": "₹3,000+ Crores",
        "major_players": ["Family-run Parsi-owned units (historically)"],
        "cluster_synergies": "Parsi community historically drove precise embroidery & weaving quality. Close geographic proximity to Surat's powerloom and dyeing infrastructure.",
        "year_of_existence_origin": "19th Century"
    },
    {
        "id": "cluster_058", "name": "Bilaspur Steel Tubes Cluster",
        "location": {"city": "Bilaspur", "state": "Chhattisgarh", "approx_lat": 22.0797, "approx_lng": 82.1391},
        "category": "Steel", "products": ["Steel tubes", "ERW pipes", "Sponge iron"],
        "major_trading_partners": ["Domestic infrastructure market", "Middle East"],
        "business_size_approx": "₹3,000 Crores",
        "major_players": ["Jindal Steel", "Maharashtra Seamless (downstream)", "Local MSMEs"],
        "cluster_synergies": "Feed from Chhattisgarh's iron ore backbone. Rail connectivity to domestic steel consumers is the main advantage.",
        "year_of_existence_origin": "1990s"
    },
    {
        "id": "cluster_059", "name": "Thrissur Gold Jewellery Cluster",
        "location": {"city": "Thrissur", "state": "Kerala", "approx_lat": 10.5276, "approx_lng": 76.2144},
        "category": "Gems & Jewellery", "products": ["22K Gold jewellery", "Temple jewellery"],
        "major_trading_partners": ["Middle East (NRI remittance-driven domestic)", "Global NRI"],
        "business_size_approx": "Kerala accounts for ~20% of India's gold demand. Thrissur is the epicenter.",
        "major_players": ["Kalyan Jewellers", "Malabar Gold", "Josco", "Joy Alukkas"],
        "cluster_synergies": "Gulf remittance wealth driving strong domestic gold demand. Largest concentration of BIS hallmarking labs in South India.",
        "year_of_existence_origin": "Pre-independence (Major boost in 1970s-90s)"
    },
    {
        "id": "cluster_060", "name": "Kozhikode Timber & Furniture Cluster",
        "location": {"city": "Kozhikode", "state": "Kerala", "approx_lat": 11.2588, "approx_lng": 75.7804},
        "category": "Timber & Furniture", "products": ["Teak furniture", "Plywood", "Timber products"],
        "major_trading_partners": ["Middle East", "Domestic (Kerala Gulf-returnee housing market)"],
        "business_size_approx": "₹2,000+ Crores. Largest timber market in South India.",
        "major_players": ["Various local timber merchants and furniture units"],
        "cluster_synergies": "Historical center of teak trade from Western Ghats. Gulf remittance money funds luxury home construction demand.",
        "year_of_existence_origin": "Pre-independence (Colonial timber trade era)"
    },
    {
        "id": "cluster_061", "name": "Raipur Iron & Steel Cluster",
        "location": {"city": "Raipur", "state": "Chhattisgarh", "approx_lat": 21.2514, "approx_lng": 81.6296},
        "category": "Steel & Iron", "products": ["Sponge iron", "Steel billets", "TMT bars", "Ferro alloys"],
        "major_trading_partners": ["Domestic", "Asia"],
        "business_size_approx": "₹40,000+ Crores. Chhattisgarh produces 15%+ of India's steel.",
        "major_players": ["SAIL (Bhilai Steel Plant nearby)", "Jindal Steel", "Lloyds Metals", "Godawari Power and Ispat"],
        "cluster_synergies": "Proximity to Bailadila ore mines and Korba coal mines makes this one of India's lowest-cost steel production zones.",
        "year_of_existence_origin": "1960s (Bhilai Steel Plant established 1959)"
    },
    {
        "id": "cluster_062", "name": "Kolkata Leather & Jute Cluster",
        "location": {"city": "Kolkata", "state": "West Bengal", "approx_lat": 22.5726, "approx_lng": 88.3639},
        "category": "Leather & Natural Fibres", "products": ["Leather goods (bags, belts)", "Jute sacking & shopping bags"],
        "major_trading_partners": ["UK", "USA", "Europe (Bags)", "Global (Jute)"],
        "business_size_approx": "India's largest jute producer. ₹10,000+ Crores combined.",
        "major_players": ["JMDC (Jute Corporation)", "Bata (tannery roots)", "Sreeleathers", "Rupa & Co."],
        "cluster_synergies": "Hooghly riverbank historically ideal for softening jute. 90% of India's jute processing concentrated in West Bengal.",
        "year_of_existence_origin": "19th Century (British colonial jute era)"
    },
    {
        "id": "cluster_063", "name": "Nashik Wine & Engineering Cluster",
        "location": {"city": "Nashik", "state": "Maharashtra", "approx_lat": 19.9975, "approx_lng": 73.7898},
        "category": "Agri-Processing & Engineering", "products": ["Wine/Grapes", "Defence/Aerospace components", "Currency notes"],
        "major_trading_partners": ["Domestic (Wine)", "Defence PSUs", "Global aerospace OEMs"],
        "business_size_approx": "₹6,000+ Crores across sectors. Wine capital of India.",
        "major_players": ["Sula Vineyards", "York Winery", "BDL (Bharat Dynamics)", "HAL (Security Printing Press)"],
        "cluster_synergies": "Equidistant from Mumbai port and Pune engineering hub. Security Printing Press and Currency Note Press create high-security industrial anchor.",
        "year_of_existence_origin": "Engineering: 1960s; Wine: 1990s"
    },
    {
        "id": "cluster_064", "name": "Gurgaon IT & Auto Cluster",
        "location": {"city": "Gurugram", "state": "Haryana", "approx_lat": 28.4595, "approx_lng": 77.0266},
        "category": "IT/BPO & Automotive", "products": ["IT/BPO services", "Passenger cars", "Auto components"],
        "major_trading_partners": ["Global (IT)", "Domestic (Auto)"],
        "business_size_approx": "Mega cluster. Maruti alone makes 1.5M+ cars/year here. IT turnover in billions USD.",
        "major_players": ["Maruti Suzuki", "Hero MotoCorp", "Microsoft", "Google", "IBM", "Accenture"],
        "cluster_synergies": "IMT Manesar SEZ for auto. Cyber City/DLF Tech Park for IT. Central proximity to Delhi NCR workforce and IGI Airport.",
        "year_of_existence_origin": "1980s (Maruti came 1983; IT boom 1990s)"
    },
    {
        "id": "cluster_065", "name": "Varanasi Diesel Engines & Engineering",
        "location": {"city": "Varanasi", "state": "Uttar Pradesh", "approx_lat": 25.3176, "approx_lng": 82.9739},
        "category": "Engineering", "products": ["Diesel engines", "Agricultural pump sets", "Agro-tools"],
        "major_trading_partners": ["Domestic agricultural market"],
        "business_size_approx": "₹3,000 Crores. Strong agro-engineering MSME belt.",
        "major_players": ["Kirloskar Pumps (downstream clients)", "DLW (Diesel Locomotive Works)"],
        "cluster_synergies": "BHU (Banaras Hindu University) provides applied engineering and talent. DLW acts as anchor driving sub-component demand.",
        "year_of_existence_origin": "1960s (DLW established 1956)"
    },
    {
        "id": "cluster_066", "name": "Pune IT & Engineering Cluster",
        "location": {"city": "Pune", "state": "Maharashtra", "approx_lat": 18.5204, "approx_lng": 73.8567},
        "category": "IT & Engineering", "products": ["Software services", "Engineering R&D", "Defence systems"],
        "major_trading_partners": ["USA (IT)", "Global (Engineering R&D for OEMs)"],
        "business_size_approx": "₹1+ Lakh Crore IT sector. Dozens of embedded R&D centers.",
        "major_players": ["TCS", "Infosys", "Cognizant", "KPIT", "Cummins", "Thermax"],
        "cluster_synergies": "Strong academic engine (Pune University, COEP, IISER). Proximity to Mumbai capital + Bangalore talent spillover.",
        "year_of_existence_origin": "1990s (IT boom)"
    },
    {
        "id": "cluster_067", "name": "Ludhiana Fasteners Cluster",
        "location": {"city": "Ludhiana", "state": "Punjab", "approx_lat": 30.9010, "approx_lng": 75.8523},
        "category": "Engineering", "products": ["Bolts", "Nuts", "Screws", "Washers", "Auto fasteners"],
        "major_trading_partners": ["Domestic auto industry", "Middle East", "Africa"],
        "business_size_approx": "₹5,000 Crores. Ludhiana is a top-5 global fastener hub.",
        "major_players": ["Deepak Fasteners", "Mahavir Industries", "Aggarwal Fasteners"],
        "cluster_synergies": "Grew directly alongside the bicycle and auto-parts industry. Shared cold-heading machine rentals and tool vendors.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_068", "name": "Kota Coaching Cluster",
        "location": {"city": "Kota", "state": "Rajasthan", "approx_lat": 25.2138, "approx_lng": 75.8648},
        "category": "Education Services", "products": ["JEE/NEET Coaching", "Study materials", "Hostel & ancillary services"],
        "major_trading_partners": ["Pan-India student intake"],
        "business_size_approx": "₹5,000+ Crores coaching industry. ~2 lakh students enrolled annually.",
        "major_players": ["Allen Career Institute", "Resonance", "Vibrant Academy", "Motion Education"],
        "cluster_synergies": "First-mover advantage of Vinod Kumar Bansal (founder of modern Kota coaching). Extreme specialization of tutors; unique 'batching' model; hostel city built around coaching.",
        "year_of_existence_origin": "1985"
    },
    {
        "id": "cluster_069", "name": "Noida Garments & Electronics Cluster",
        "location": {"city": "Noida", "state": "Uttar Pradesh", "approx_lat": 28.5355, "approx_lng": 77.3910},
        "category": "Garments & Electronics", "products": ["Readymade garments", "Mobile phones", "FMCG goods"],
        "major_trading_partners": ["USA", "Europe (Garments)", "Global (Electronics via PLI)"],
        "business_size_approx": "Multi-billion export platform. Phase 2 EPZ is active.",
        "major_players": ["Oppo", "Vivo", "Dixon Technologies", "Stylam", "Pearl Global (Apparel)"],
        "cluster_synergies": "NSEZ (Noida Special Economic Zone) provides one-window clearance. NCR proximity to Delhi airport for fast air-cargo exports.",
        "year_of_existence_origin": "1990s"
    },
    {
        "id": "cluster_070", "name": "Hosur Auto & Electronics Cluster",
        "location": {"city": "Hosur", "state": "Tamil Nadu", "approx_lat": 12.7409, "approx_lng": 77.8253},
        "category": "Automotive & Electronics", "products": ["Two-wheelers (EVs)", "Cells & batteries", "Auto components", "PCBs"],
        "major_trading_partners": ["Global (EV supply chain)"],
        "business_size_approx": "Hosur is emerging as India's EV Capital. Multi-billion dollar investments (2020s).",
        "major_players": ["Ola Electric", "TVS Motor", "Foxconn", "Hyundai WIA", "Vedanta-Foxconn"],
        "cluster_synergies": "Proximity to Bengaluru tech ecosystem for embedded software. Lower land cost than Bengaluru. SIPCOT industrial estates.",
        "year_of_existence_origin": "1970s (Traditional auto); 2020s (EV transformation)"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
