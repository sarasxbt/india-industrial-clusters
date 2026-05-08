import json

new_clusters = [
    {
        "id": "cluster_271", "name": "Mirzapur Carpet & Brassware Cluster",
        "location": {"city": "Mirzapur", "state": "Uttar Pradesh", "approx_lat": 25.1458, "approx_lng": 82.5698},
        "category": "Textiles & Metalware", "products": ["Hand-knotted carpets", "Machine-made rugs", "Brass artifacts"],
        "major_trading_partners": ["USA", "Germany", "UK", "Canada"],
        "business_size_approx": "₹4,000 Crores. Bhadohi-Mirzapur belt produces most Indian carpets.",
        "major_players": ["Hansa Carpets", "Obeetee (premium)", "Local MSME loom operators"],
        "cluster_synergies": "Adjacent to Bhadohi carpet cluster — together they control 80%+ of India's carpet exports. Vindhyachal power plant provides cheap electricity. Ganges river transport historically.",
        "year_of_existence_origin": "Mughal era. Industrialized: 1960s."
    },
    {
        "id": "cluster_272", "name": "Deoria Sugar & Textile Cluster (Eastern UP)",
        "location": {"city": "Deoria", "state": "Uttar Pradesh", "approx_lat": 26.5083, "approx_lng": 83.7803},
        "category": "Agri-Processing & Textiles", "products": ["Sugar", "Ethanol", "Silk fabric (Tussah/muga)"],
        "major_trading_partners": ["Domestic sugar market"],
        "business_size_approx": "₹5,000 Crores. Major eastern UP sugarcane zone.",
        "major_players": ["Balrampur Chini Mills", "Dhampur Group (units)", "UP Sugar Corporation"],
        "cluster_synergies": "Ghaghra-Rapti doab (interfluve) with rich alluvial soil for cane. Sugar mills generate bagasse → paper mills. Eastern UP's labor surplus means lowest production cost in India.",
        "year_of_existence_origin": "1930s"
    },
    {
        "id": "cluster_273", "name": "Modinagar-Muradnagar Industrial Cluster",
        "location": {"city": "Modinagar", "state": "Uttar Pradesh", "approx_lat": 28.8296, "approx_lng": 77.5533},
        "category": "Multi-Product", "products": ["Cigarettes (Modi)", "Paints", "Steel re-rolling", "Chemicals"],
        "major_trading_partners": ["Domestic (Pan-India)"],
        "business_size_approx": "₹10,000+ Crores combined.",
        "major_players": ["Modi Industries (legacy)", "Asian Paints (units)", "Local steel re-rollers"],
        "cluster_synergies": "Modi family's planned industrial township from 1930s. Dense mixed-use industrial estate. NH-58 (Delhi-Haridwar) proximity. Ganga Canal irrigation for nearby agriculture.",
        "year_of_existence_origin": "1930s (ModiNagar foundation by GD Modi)"
    },
    {
        "id": "cluster_274", "name": "Etawah Leather & Agri Cluster",
        "location": {"city": "Etawah", "state": "Uttar Pradesh", "approx_lat": 26.7858, "approx_lng": 79.0184},
        "category": "Leather & Agriculture", "products": ["Leather shoes", "Agricultural produce", "Dairy products"],
        "major_trading_partners": ["Domestic market"],
        "business_size_approx": "₹2,000 Crores.",
        "major_players": ["Local MSME leather units", "UP Dairy Federation"],
        "cluster_synergies": "Yamuna Chambal doab with fertile agriculture. Traditional cobbler communities. Proximity to Agra leather ecosystem (upstream processing) and Kanpur tanneries.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_275", "name": "Jaunpur Tobacco & Incense Cluster",
        "location": {"city": "Jaunpur", "state": "Uttar Pradesh", "approx_lat": 25.7461, "approx_lng": 82.6836},
        "category": "Tobacco & Fragrances", "products": ["Bidi (hand-rolled cigarettes)", "Khaini tobacco", "Camphor products"],
        "major_trading_partners": ["Domestic (rural mass market)"],
        "business_size_approx": "₹2,000 Crores. Major bidi manufacturing district.",
        "major_players": ["Ganesh Bidi Works", "Local bidi rollers (cottage industry)"],
        "cluster_synergies": "Bidi rolling is a cottage industry employing thousands of women at home. Jaunpur-Varanasi corridor's tobacco raw material from Andhra Pradesh. Low labor cost vs Kolkata bidi concentration.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_276", "name": "Mainpuri Edible Oil & Agri Cluster",
        "location": {"city": "Mainpuri", "state": "Uttar Pradesh", "approx_lat": 27.2352, "approx_lng": 79.0133},
        "category": "Agri-Processing", "products": ["Mustard oil", "Soybean oil", "Wheat & rice"],
        "major_trading_partners": ["Domestic market"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Agro Tech Foods (local sourcing)", "Local oil expellers"],
        "cluster_synergies": "Yamuna-Chambal interfluve agricultural zone. Mainpuri is known as 'Kachori City' — food processing tradition. Mustard grown extensively in Rabi season.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_277", "name": "Pali Textile Dyeing Extended Cluster",
        "location": {"city": "Pali", "state": "Rajasthan", "approx_lat": 25.7711, "approx_lng": 73.3234},
        "category": "Textiles (Dyeing & Finishing)", "products": ["Dyed cotton fabrics", "Dress materials", "Sarees"],
        "major_trading_partners": ["Africa", "Southeast Asia", "Domestic women's wear"],
        "business_size_approx": "₹6,000+ Crores.",
        "major_players": ["Maharaja Shree Umaid Mills", "PARC (Pali area textile MSMEs)", "Balotra dyeing units"],
        "cluster_synergies": "Pali-Balotra belt: Luni river historically provided mineral-rich dyeing water. Semi-arid climate accelerates fabric drying. 500+ dyeing/processing units.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_278", "name": "Ajmer Marble & Dargah Economy Cluster",
        "location": {"city": "Ajmer", "state": "Rajasthan", "approx_lat": 26.4499, "approx_lng": 74.6399},
        "category": "Religious Economy & Minerals", "products": ["Marble crafts", "Religious textiles (chadars)", "Leather goods", "Qawwali"],
        "major_trading_partners": ["Middle East (Islamic tourism)", "Pakistan (border pilgrims)", "Domestic"],
        "business_size_approx": "₹5,000+ Crores religious economy.",
        "major_players": ["Dargah Committee", "Ajmer Tourism Hotels", "Marble artisan cooperatives"],
        "cluster_synergies": "Khwaja Moinuddin Chishti Dargah — India's holiest Muslim shrine — draws 1-4 million pilgrims annually. Massive flower, perfume, 'chadar', food, and hospitality ecosystem around dargah.",
        "year_of_existence_origin": "13th Century (Shrine). Organized economy: 19th century."
    },
    {
        "id": "cluster_279", "name": "Alwar Milk Products & Auto Engineering",
        "location": {"city": "Alwar", "state": "Rajasthan", "approx_lat": 27.5530, "approx_lng": 76.6346},
        "category": "Dairy & Automotive", "products": ["Alwar ka Mawa (milk cake)", "Auto components"],
        "major_trading_partners": ["Domestic premium dairy market", "Delhi NCR (auto parts)"],
        "business_size_approx": "₹5,000 Crores combined.",
        "major_players": ["Hero MotoCorp (Dharuhera – 10km away)", "Local dairy units", "Neemrana Japanese Zone (nearby)"],
        "cluster_synergies": "Neemrana Japanese Industrial Zone (30km) — Japan's largest industrial zone outside Japan — creates massive Tier 2 supplier demand in Alwar.",
        "year_of_existence_origin": "2000s (Neemrana). Dairy: Pre-independence."
    },
    {
        "id": "cluster_280", "name": "Nagaur Gypsum & Agricultural Cluster",
        "location": {"city": "Nagaur", "state": "Rajasthan", "approx_lat": 27.2024, "approx_lng": 73.7334},
        "category": "Minerals & Agriculture", "products": ["Gypsum (industrial grade)", "Coriander seeds", "Fenugreek", "Henna"],
        "major_trading_partners": ["Domestic cement industry (gypsum)", "Middle East (spices)"],
        "business_size_approx": "₹3,000 Crores. Rajasthan holds 75% of India's gypsum reserves.",
        "major_players": ["RSMML (Rajasthan State Mines)", "Local spice mandis"],
        "cluster_synergies": "Gypsum deposits unique to Barmer-Nagaur belt (world's 4th largest). Used as cement retarder. Arid climate perfect for coriander and fenugreek. GI-tagged 'Nagauri Methi'.",
        "year_of_existence_origin": "1960s (gypsum mining). Agri: Pre-independence."
    },
    {
        "id": "cluster_281", "name": "Bundi Tourism & Stepwell Architecture Cluster",
        "location": {"city": "Bundi", "state": "Rajasthan", "approx_lat": 25.4457, "approx_lng": 75.6418},
        "category": "Heritage Tourism & Handicrafts", "products": ["Heritage tourism", "Miniature paintings (Bundi school)", "Blue pottery (Kota-Bundi)"],
        "major_trading_partners": ["Europe (art collectors)", "USA", "Domestic heritage tourists"],
        "business_size_approx": "₹500 Crores. Niche high-value heritage economy.",
        "major_players": ["Rajasthan Tourism Board", "Local artisan painters"],
        "cluster_synergies": "Bundi's 60+ stepwells (baoris) are global architectural heritage. Bundi's 'miniature painting school' (distinct from Jaipur style) commands premium collector prices globally.",
        "year_of_existence_origin": "14th Century (Hada Rajput kingdom)"
    },
    {
        "id": "cluster_282", "name": "Bharatpur Agriculture & Wetlands Cluster",
        "location": {"city": "Bharatpur", "state": "Rajasthan", "approx_lat": 27.2152, "approx_lng": 77.4941},
        "category": "Agri-Processing & Tourism", "products": ["Wheat", "Mustard", "Eco-tourism (Keoladeo NP)", "Sandstone crafts"],
        "major_trading_partners": ["Domestic (grains)", "Global tourists (Keoladeo)", "Middle East"],
        "business_size_approx": "₹3,000 Crores combined.",
        "major_players": ["Keoladeo National Park (UNESCO site)", "Rajasthan Tourism", "Sandstone quarry operators"],
        "cluster_synergies": "Bharatpur red sandstone (used in Mughal monuments including Taj Mahal's red structures) from Dholpur-Bharatpur belt. Keoladeo Bird Sanctuary (UNESCO) attracts global tourists.",
        "year_of_existence_origin": "Pre-independence (agri). Tourism formalized: 1985 (UNESCO)."
    },
    {
        "id": "cluster_283", "name": "Tonk Textile & Non-woven Cluster",
        "location": {"city": "Tonk", "state": "Rajasthan", "approx_lat": 26.1686, "approx_lng": 75.7880},
        "category": "Textiles & Non-woven Fabrics", "products": ["Duris (woven mats)", "Non-woven polypropylene fabric", "Dress materials"],
        "major_trading_partners": ["Domestic construction (non-woven)", "Middle East (textiles)"],
        "business_size_approx": "₹2,000 Crores.",
        "major_players": ["Local MSME non-woven producers", "Mafatlal (units)"],
        "cluster_synergies": "Proximity to Jaipur (50km) provides market access. Nawab-era heritage creates artisan weaving tradition. Non-woven fabric growth driven by India's infrastructure and construction boom.",
        "year_of_existence_origin": "Nawab era. Non-woven: 1990s."
    },
    {
        "id": "cluster_284", "name": "Jhunjhunu Brassware & Solar Cluster",
        "location": {"city": "Jhunjhunu", "state": "Rajasthan", "approx_lat": 28.1289, "approx_lng": 75.3900},
        "category": "Metals & Renewable Energy", "products": ["Brass household items", "Solar pumps", "Agricultural equipment"],
        "major_trading_partners": ["Middle East (brass)", "Domestic agriculture (solar pumps)"],
        "business_size_approx": "₹2,500 Crores.",
        "major_players": ["Shekhawati industrialist community businesses", "Local MSME units"],
        "cluster_synergies": "Shekhawati region historically produced India's greatest trading class (Birlas, Singhanias, Poddars). Diaspora NRI investments in solar energy (Rajasthan solar boom) funneled through Jhunjhunu entrepreneurs.",
        "year_of_existence_origin": "18th Century (Shekhawati trade)."
    },
    {
        "id": "cluster_285", "name": "Sawai Madhopur Stone Crafts & Tiger Tourism",
        "location": {"city": "Sawai Madhopur", "state": "Rajasthan", "approx_lat": 25.9935, "approx_lng": 76.5532},
        "category": "Heritage Tourism & Crafts", "products": ["Stonework", "Tiger safari tourism", "Tribal crafts"],
        "major_trading_partners": ["Global eco-tourists", "USA", "UK", "Germany"],
        "business_size_approx": "₹1,000 Crores tourism economy.",
        "major_players": ["Ranthambore National Park", "RTDC", "Local craft cooperatives"],
        "cluster_synergies": "Ranthambore is world's most photographed tiger reserve. Dense luxury resort ecosystem. Stone carvings from local sandstone quarries exported as garden ornaments.",
        "year_of_existence_origin": "1980 (Project Tiger). Tourism boom: 2000s."
    },
    {
        "id": "cluster_286", "name": "Churu Blanket & Textiles Cluster",
        "location": {"city": "Churu", "state": "Rajasthan", "approx_lat": 28.2979, "approx_lng": 74.9656},
        "category": "Textiles", "products": ["Woolen blankets", "Khes (cotton weave)", "Rajasthani quilts (Razai)"],
        "major_trading_partners": ["Domestic (North India winter market)"],
        "business_size_approx": "₹2,000 Crores.",
        "major_players": ["Local weaver cooperatives", "Rajasthan State Handloom Boards"],
        "cluster_synergies": "Churu's extreme cold winters (–2 to –5°C) make it the ideal test market for blankets. Proximity to Pakistan border historically. Shekhawati painted haveli artisans overlap.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_287", "name": "Kadapa Cement & Baryte Cluster",
        "location": {"city": "Kadapa (YSR District)", "state": "Andhra Pradesh", "approx_lat": 14.4674, "approx_lng": 78.8242},
        "category": "Minerals & Cement", "products": ["Baryte (barium sulphate)", "Cement", "Granite"],
        "major_trading_partners": ["USA (oil drilling — baryte)", "Domestic (cement/granite)"],
        "business_size_approx": "₹5,000 Crores. India holds 94% of world's baryte reserves — mostly in Kadapa.",
        "major_players": ["BMML (Barytes Mines)", "Deccan Cements", "Macherla Cements"],
        "cluster_synergies": "Unique baryte geology used globally as drilling mud in oil exploration. India exports 1.5 MT/year of baryte mostly from Kadapa-Prakasam. Cement limestone in Eastern Ghats.",
        "year_of_existence_origin": "1950s"
    },
    {
        "id": "cluster_288", "name": "Rajahmundry Paper & Tobacco Cluster (AP)",
        "location": {"city": "Rajahmundry", "state": "Andhra Pradesh", "approx_lat": 17.0005, "approx_lng": 81.8040},
        "category": "Paper & Tobacco", "products": ["Newsprint paper", "Flue-cured tobacco", "Edible oils"],
        "major_trading_partners": ["Domestic (paper)", "Global (tobacco)"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["ITC Paper Boards", "TNPL (Andhra units)", "Local tobacco mandis"],
        "cluster_synergies": "Godavari River provides paper mill process water. East Godavari's tobacco belt. ITC's world-class paperboards plant. Rajahmundry is Andhra's cultural and trade capital.",
        "year_of_existence_origin": "1940s"
    },
    {
        "id": "cluster_289", "name": "Kurnool Cotton & Cement Cluster",
        "location": {"city": "Kurnool", "state": "Andhra Pradesh", "approx_lat": 15.8281, "approx_lng": 78.0373},
        "category": "Cotton & Cement", "products": ["Cotton lint", "Cement", "Granite"],
        "major_trading_partners": ["China (cotton)", "Domestic construction (cement)"],
        "business_size_approx": "₹8,000 Crores combined.",
        "major_players": ["Muthoot Finance (origin district)", "Ultra Tech (plant)", "Rayalaseema Hi-Strength Hypo"],
        "cluster_synergies": "Rayalaseema's red-soil belt produces fine cotton. Nallamala forest's limestone deposits fuel cement. AP's irrigation schemes (HNSS canal) boosted cotton yields.",
        "year_of_existence_origin": "Pre-independence (cotton). Cement: 1960s."
    },
    {
        "id": "cluster_290", "name": "Ongole Cattle-Breed & Agriculture Cluster",
        "location": {"city": "Ongole", "state": "Andhra Pradesh", "approx_lat": 15.5057, "approx_lng": 80.0499},
        "category": "Animal Husbandry & Agriculture", "products": ["Ongole (Nellore) cattle breed", "Chillies", "Cotton"],
        "major_trading_partners": ["Brazil (Ongole bulls for livestock)", "Domestic"],
        "business_size_approx": "₹3,000 Crores combined.",
        "major_players": ["AP Livestock Development Agency", "Ongole Cattle Breeders Association"],
        "cluster_synergies": "Ongole is the origin district of the world-famous Nellore cattle breed, now 80%+ of Brazilian beef herd. GI tag for Ongole cattle embryo export to Brazil/Argentina worth millions.",
        "year_of_existence_origin": "Ancient (cattle breeding). Modern: 1900s."
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
