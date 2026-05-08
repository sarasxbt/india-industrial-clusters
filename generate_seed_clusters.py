import json
import os

clusters = [
    {
        "id": "cluster_001",
        "name": "Surat Diamond Cluster",
        "location": {"city": "Surat", "state": "Gujarat", "approx_lat": 21.1702, "approx_lng": 72.8311},
        "category": "Gems & Jewellery",
        "products": ["Cut and polished diamonds", "Synthetic diamonds", "Diamond jewellery"],
        "major_trading_partners": ["USA", "Hong Kong", "UAE", "Belgium", "Israel"],
        "business_size_approx": "₹1.5+ Lakh Crores annual turnover, ~5000 units, 500k+ workers",
        "major_players": ["Kiran Gems", "Shree Ramkrishna Exports", "Hari Krishna Exports", "Venus Jewel"],
        "cluster_synergies": "Dense network of angadias (couriers), shared high-tech polishing infrastructure, multi-generational skilled Kathiawari workforce.",
        "year_of_existence_origin": "1950s (Surged globally in late 1970s)"
    },
    {
        "id": "cluster_002",
        "name": "Tirupur Knitwear Cluster",
        "location": {"city": "Tirupur", "state": "Tamil Nadu", "approx_lat": 11.1085, "approx_lng": 77.3411},
        "category": "Textiles & Garments",
        "products": ["Cotton knitwear", "T-shirts", "Hosiery", "Sportswear"],
        "major_trading_partners": ["USA", "UK", "Germany", "France", "EU Network"],
        "business_size_approx": "₹35,000 Crores annual exports, 10,000+ core units & ancillaries",
        "major_players": ["Eastman Exports", "KPR Mill", "Poppys Knitwear", "Dollar/Rupa Hub"],
        "cluster_synergies": "Complete ecosystem from spinning to dyeing to finishing within a 15km radius. Highly specialized job-work units (e.g. only button-stitching).",
        "year_of_existence_origin": "1970s (Evolved from agriculture town)"
    },
    {
        "id": "cluster_003",
        "name": "Moradabad Brass & Metalcraft Cluster",
        "location": {"city": "Moradabad", "state": "Uttar Pradesh", "approx_lat": 28.8386, "approx_lng": 78.7733},
        "category": "Handicrafts & Metalware",
        "products": ["Brass artifacts", "EPNS wares", "Art metalware", "Home decor"],
        "major_trading_partners": ["USA", "UK", "Middle East", "Germany"],
        "business_size_approx": "₹10,000 Crores annual turnover, ~8000 exporting units",
        "major_players": ["C.L. Gupta Exports", "Designco", "Paramount Home Collections"],
        "cluster_synergies": "Generational artisan families (Karkhanedars), vast network of small foundry sub-contractors, specialized polishing and electro-plating ecosystem.",
        "year_of_existence_origin": "19th Century (Roots in Mughal era, modernized in 1980s)"
    },
    {
        "id": "cluster_004",
        "name": "Ludhiana Bicycle & Knitwear Cluster",
        "location": {"city": "Ludhiana", "state": "Punjab", "approx_lat": 30.9010, "approx_lng": 75.8523},
        "category": "Engineering & Textiles",
        "products": ["Bicycles & components", "Woolen garments", "Auto parts"],
        "major_trading_partners": ["Africa (Bicycles)", "Middle East", "USA", "Europe (Garments)"],
        "business_size_approx": "Produces 50%+ of India's bicycles. Multi-billion turnover across categories.",
        "major_players": ["Hero Cycles", "Avon Cycles", "Oswal Woollen Mills", "Vardhman Textiles"],
        "cluster_synergies": "Massive captive local component sourcing. Strong MSME engineering vendor base. Skilled migrant labor force integration.",
        "year_of_existence_origin": "1940s-1950s (Post-partition industrialization wave)"
    },
    {
        "id": "cluster_005",
        "name": "Agra Leather Footwear Cluster",
        "location": {"city": "Agra", "state": "Uttar Pradesh", "approx_lat": 27.1767, "approx_lng": 78.0081},
        "category": "Leather Goods",
        "products": ["Leather shoes", "Shoe uppers", "Saddlery"],
        "major_trading_partners": ["EU", "USA", "UK", "Middle East"],
        "business_size_approx": "₹6,000+ Crores, ~5000 small and medium units, ~3 lakh workers",
        "major_players": ["Tej Shoe", "Dawars", "Roger Industries"],
        "cluster_synergies": "Traditional cobbler communities, dense local availability of tanneries in nearby Kanpur, raw material suppliers, and specialized machine operators.",
        "year_of_existence_origin": "16th Century (Mughal times), heavily commercialized post-1960s"
    },
    {
        "id": "cluster_006",
        "name": "Sivakasi Safety Matches & Fireworks Cluster",
        "location": {"city": "Sivakasi", "state": "Tamil Nadu", "approx_lat": 9.4533, "approx_lng": 77.8024},
        "category": "Chemicals & Printing",
        "products": ["Safety matches", "Fireworks/Pyrotechnics", "Offset printing/Packaging"],
        "major_trading_partners": ["Domestic dominant", "Africa", "South Asia", "Middle East"],
        "business_size_approx": "₹6,000 Crores+, accounts for 80% of India's fireworks & safety matches",
        "major_players": ["Standard Fireworks", "Sri Kaliswari Fireworks (Cock Brand)", "Coronation Litho"],
        "cluster_synergies": "Dry climate ideal for chemicals, deep socio-economic integration (labor), cross-pollination of chemicals into adjacent printing/packaging industry.",
        "year_of_existence_origin": "1920s (Founded by Ayya Nadar and Shanmuga Nadar)"
    },
    {
        "id": "cluster_007",
        "name": "Aligarh Lock Cluster",
        "location": {"city": "Aligarh", "state": "Uttar Pradesh", "approx_lat": 27.8974, "approx_lng": 78.0880},
        "category": "Hardware & Metal",
        "products": ["Padlocks", "Builders hardware", "Brass fittings", "Die castings"],
        "major_trading_partners": ["Africa", "Middle East", "South East Asia"],
        "business_size_approx": "₹4,000 Crores, thousands of micro/household units",
        "major_players": ["Link Locks", "Harrison", "Local MSME micro-brands"],
        "cluster_synergies": "Cottage industry model: casting, filing, and assembly happen in separate household courtyards. Tooling/Die skills passed down generations.",
        "year_of_existence_origin": "1890s (Started with postal locks for British India)"
    },
    {
        "id": "cluster_008",
        "name": "Panipat Handloom & Carpet Cluster",
        "location": {"city": "Panipat", "state": "Haryana", "approx_lat": 29.3909, "approx_lng": 76.9708},
        "category": "Textiles & Home Furnishing",
        "products": ["Carpets", "Blankets", "Curtains", "Recycled yarn/shoddy"],
        "major_trading_partners": ["USA", "Australia", "Europe", "Japan"],
        "business_size_approx": "₹15,000+ Crores, Known as the 'Cast-off capital' of the world",
        "major_players": ["Paliwal Exports", "Rivaldi", "Panipat Handloom"],
        "cluster_synergies": "Global hub for recycling used clothing into thread (shoddy yarn). Deep integration of spinners, weavers, and dyers. Proximity to Delhi NCR.",
        "year_of_existence_origin": "Post-1947 (Refugee weavers from Multan/Jhang settling in Panipat)"
    },
    {
        "id": "cluster_009",
        "name": "Jalandhar Sports Goods Cluster",
        "location": {"city": "Jalandhar", "state": "Punjab", "approx_lat": 31.3260, "approx_lng": 75.5762},
        "category": "Sports Goods",
        "products": ["Inflatable balls (Soccer, Rugby)", "Cricket bats", "Hockey sticks", "Boxing gear"],
        "major_trading_partners": ["UK", "Australia", "USA", "Europe"],
        "business_size_approx": "₹1,800 Crores exports, ~2,000 units",
        "major_players": ["Vixen", "Freewill Sports (Nivia)", "Spartan", "FC Sondhi"],
        "cluster_synergies": "Highly specialized hand-stitching skills for professional match balls. Ancestral knowledge of wood carving for bats/sticks.",
        "year_of_existence_origin": "Post-1947 (Sialkot sports goods makers migrated to Jalandhar post-partition)"
    },
    {
        "id": "cluster_010",
        "name": "Firozabad Glassware Cluster",
        "location": {"city": "Firozabad", "state": "Uttar Pradesh", "approx_lat": 27.1500, "approx_lng": 78.3967},
        "category": "Glass & Ceramics",
        "products": ["Glass bangles", "Chandelier parts", "Glass artifacts", "Automobile glass"],
        "major_trading_partners": ["Middle East", "Africa", "Domestic"],
        "business_size_approx": "₹2,500 Crores, ~400 major glass factories",
        "major_players": ["Advance Glass", "Various Local Karkhanas"],
        "cluster_synergies": "City-wide supply chain built entirely around glass furnaces. Transitioning to shared natural gas pipelines to mitigate emissions. Multi-tier job work system.",
        "year_of_existence_origin": "Antiquity (Mughal-era patronized), industrialized early 20th century"
    },
    {
        "id": "cluster_011",
        "name": "Peenya Machine Tools Cluster",
        "location": {"city": "Bangalore", "state": "Karnataka", "approx_lat": 13.0334, "approx_lng": 77.5135},
        "category": "Engineering & Precision",
        "products": ["CNC machines", "Aerospace components", "Heavy engineering goods", "Tools"],
        "major_trading_partners": ["Europe", "USA", "Japan"],
        "business_size_approx": "One of Asia's largest industrial estates, 10,000+ units, ~₹15,000 Crores",
        "major_players": ["Ace Micromatic", "BFW (Bharat Fritz Werner)", "Kennametal", "Widder"],
        "cluster_synergies": "Spilled over from central PSU hubs (HMT, HAL, ISRO). Ecosystem of high-tech SMEs doing contract manufacturing for defense and aerospace.",
        "year_of_existence_origin": "1970s (Established by KSSIDC)"
    },
    {
        "id": "cluster_012",
        "name": "Morbi Ceramic Tiles Cluster",
        "location": {"city": "Morbi", "state": "Gujarat", "approx_lat": 22.8228, "approx_lng": 70.8329},
        "category": "Ceramics",
        "products": ["Vitrified tiles", "Wall/Floor tiles", "Sanitaryware"],
        "major_trading_partners": ["USA", "Middle East", "Europe", "Africa"],
        "business_size_approx": "₹50,000+ Crores turnover, 800+ ceramic tile factories",
        "major_players": ["Somany", "Asian Granito", "Varmora", "Simpolo"],
        "cluster_synergies": "Availability of local clay, abundant local pipeline gas, extremely high entrepreneurship, massive shared infrastructure for imported Italian machinery.",
        "year_of_existence_origin": "1980s (Started with roofing 'Mangalore' tiles, boomed in 2000s)"
    },
    {
        "id": "cluster_013",
        "name": "Ankleshwar Chemical & Pharma Cluster",
        "location": {"city": "Ankleshwar", "state": "Gujarat", "approx_lat": 21.6264, "approx_lng": 73.0152},
        "category": "Chemicals & Pharmaceuticals",
        "products": ["Bulk drugs (APIs)", "Agrochemicals", "Dyes & Intermediates"],
        "major_trading_partners": ["USA", "Europe", "Latin America", "Southeast Asia"],
        "business_size_approx": "Over 1500 MSME and Large units, multi-billion dollar export hub",
        "major_players": ["Sun Pharma", "UPL (United Phosphorus)", "Wockhardt", "Aventis"],
        "cluster_synergies": "Shared enormous Common Effluent Treatment Plants (CETPs). Supply chain dense networks for basic chemical raw materials. Connectivity to Hazira port.",
        "year_of_existence_origin": "Late 1970s (Developed by GIDC)"
    },
    {
        "id": "cluster_014",
        "name": "Kanchipuram Silk Cluster",
        "location": {"city": "Kanchipuram", "state": "Tamil Nadu", "approx_lat": 12.8185, "approx_lng": 79.6947},
        "category": "Handloom & Textiles",
        "products": ["Pure Zari Silk Sarees"],
        "major_trading_partners": ["Domestic", "NRI Diaspora (USA, UK, Singapore, Malaysia)"],
        "business_size_approx": "₹1,500 Crores, ~60,000 silk weavers",
        "major_players": ["Nalli", "Pothys", "Kanchipuram Silk Cooperative Societies"],
        "cluster_synergies": "Supported by heavily structured Cooperative societies. Deep inter-generational weaving families. Master weaver operational models. Local GI tag protection.",
        "year_of_existence_origin": "400+ years ago (Patronized by Pallava and Chola dynasties)"
    },
    {
        "id": "cluster_015",
        "name": "Baddi-Barotiwala-Nalagarh (BBN) Pharma Cluster",
        "location": {"city": "Baddi", "state": "Himachal Pradesh", "approx_lat": 30.9578, "approx_lng": 76.7914},
        "category": "Pharmaceuticals",
        "products": ["Active Pharmaceutical Ingredients (APIs)", "Formulations (Tablets/Syrups)"],
        "major_trading_partners": ["Global exports (USA, Africa, CIS)"],
        "business_size_approx": "Produces 35-40% of India's domestic medicine requirement. ₹40,000+ Cr turnover.",
        "major_players": ["Cipla", "Dr Reddy's", "Cadila", "Torrent Pharma", "Abbott"],
        "cluster_synergies": "Result of a specific industrial tax holiday (2003 package). Clustered ancillary industries like packaging, PVC, foils, and shared analytical/test labs.",
        "year_of_existence_origin": "2003 (Post 'Industrial Package' announcement by GoI)"
    },
    {
        "id": "cluster_016",
        "name": "Pimpri-Chinchwad Auto Cluster",
        "location": {"city": "Pune", "state": "Maharashtra", "approx_lat": 18.6279, "approx_lng": 73.8009},
        "category": "Automotive Engineering",
        "products": ["Two-wheelers", "Commercial vehicles", "Auto components"],
        "major_trading_partners": ["Global footprints via OEMs (Europe, Africa, South America)"],
        "business_size_approx": "Mega Cluster, ~4000+ MSME suppliers, ~$10 Billion+ OEM hub",
        "major_players": ["Tata Motors", "Bajaj Auto", "Mahindra", "Force Motors"],
        "cluster_synergies": "Hub-and-spoke model around anchor OEMs like Tata & Bajaj. Strong network of tool rooms, die makers, and national testing agencies (like ARAI).",
        "year_of_existence_origin": "1950s-1970s (MIDC establishment)"
    },
    {
        "id": "cluster_017",
        "name": "Kolhapur Foundry & Engineering Cluster",
        "location": {"city": "Kolhapur", "state": "Maharashtra", "approx_lat": 16.7050, "approx_lng": 74.2433},
        "category": "Engineering & Leather",
        "products": ["Castings", "Machined components", "Kolhapuri Chappals (Leather)"],
        "major_trading_partners": ["EU (Auto components)", "USA", "Domestic market"],
        "business_size_approx": "₹4,000 Crores foundry output, ~300 foundries",
        "major_players": ["Caspro Metal", "Ghatge Patil", "Marvelous Metals"],
        "cluster_synergies": "Abundant local scraping systems, specialized 'Kolhapur Pattern' making, strong skilled migrant and local labor, shared testing sandbox through MSME associations.",
        "year_of_existence_origin": "1940s (Originated around agricultural repairing & tools)"
    },
    {
        "id": "cluster_018",
        "name": "Rajkot Machine Tools & Auto-parts Cluster",
        "location": {"city": "Rajkot", "state": "Gujarat", "approx_lat": 22.3039, "approx_lng": 70.8022},
        "category": "Engineering",
        "products": ["Lathe machines", "Submersible pumps", "Bearings", "Diesel engines"],
        "major_trading_partners": ["Africa", "Middle East", "South Asia", "Domestic"],
        "business_size_approx": "₹15,000 Crores, 500+ machine tool units, 1500+ foundry units",
        "major_players": ["Jyoti CNC", "Pelican", "Roochax", "Fieldmarshal"],
        "cluster_synergies": "Culture of reverse-engineering and frugal innovation. Strong intra-cluster subcontracting where no single unit does all machining operations.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_019",
        "name": "Vapi Paper & Chemical Cluster",
        "location": {"city": "Vapi", "state": "Gujarat", "approx_lat": 20.3893, "approx_lng": 72.9106},
        "category": "Chemicals & Paper",
        "products": ["Paints", "Dyes", "Kraft Paper", "Plastic films", "Pesticides"],
        "major_trading_partners": ["Global exports & Pan-India distribution"],
        "business_size_approx": "One of Asia's largest small-scale estates, thousands of MSMEs, ₹25,000+ Cr",
        "major_players": ["United Phosphorus", "Raymond", "Aarti Industries", "Huber"],
        "cluster_synergies": "Proximity to Mumbai port, robust chemical zoning laws from GIDC, massive CETP (Effluent Treatment) infrastructure that handles intense industrial waste.",
        "year_of_existence_origin": "1967 (GIDC Setup)"
    },
    {
        "id": "cluster_020",
        "name": "Trichy Boiler & Fabrication Cluster",
        "location": {"city": "Tiruchirappalli", "state": "Tamil Nadu", "approx_lat": 10.7905, "approx_lng": 78.7047},
        "category": "Heavy Engineering",
        "products": ["High-pressure boilers", "Windmill towers", "Heavy fabrication"],
        "major_trading_partners": ["Middle East", "Europe", "Pan-India PSUs"],
        "business_size_approx": "₹3,000+ Crores, ~450 dense fabrication units",
        "major_players": ["BHEL (Anchor)", "BHELSIA associated vendors"],
        "cluster_synergies": "Grew purely as ancillary vendors to BHEL. Unmatched local skills in high-pressure TIG/MIG welding and heavy steel-plate rolling. NDT (Non-Destructive Testing) shared ecosystem.",
        "year_of_existence_origin": "1960s (Built around BHEL's establishment)"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
os.makedirs(os.path.dirname(file_path), exist_ok=True)

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(clusters, f, indent=4, ensure_ascii=False)

print(f"Successfully generated {len(clusters)} clusters in {file_path}")
