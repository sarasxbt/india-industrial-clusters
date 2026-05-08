import json

new_clusters = [
    {
        "id": "cluster_121", "name": "Alleppey Coir Cluster",
        "location": {"city": "Alappuzha (Alleppey)", "state": "Kerala", "approx_lat": 9.4981, "approx_lng": 76.3388},
        "category": "Natural Fibres", "products": ["Coir yarn", "Coir mats & mattings", "Coir pith compost"],
        "major_trading_partners": ["USA", "UK", "Germany", "Australia"],
        "business_size_approx": "₹3,000+ Crores. Kerala produces ~60% of world's coir products.",
        "major_players": ["Coir Board India", "Purenatural Coir Products", "Kerala State Coir Corporation"],
        "cluster_synergies": "Dense backwater coconut belt provides raw husk. Traditional retting in brackish water channels. GI-tagged Kerala coir mats command premium globally.",
        "year_of_existence_origin": "19th century (Industrialized 1850s by British traders)"
    },
    {
        "id": "cluster_122", "name": "Kollam Cashew Processing Cluster",
        "location": {"city": "Kollam", "state": "Kerala", "approx_lat": 8.8932, "approx_lng": 76.6141},
        "category": "Agri-Processing", "products": ["Cashew kernels (W180, W210, W240)", "Cashew shell liquid (CNSL)"],
        "major_trading_partners": ["USA", "Netherlands", "UAE", "Japan"],
        "business_size_approx": "₹8,000+ Crores exports. India is world's largest cashew processor.",
        "major_players": ["Olam International (local plants)", "K.Bhaskaran Cashews", "Rayagada Cashews"],
        "cluster_synergies": "Raw nut imports from Africa/Southeast Asia processed by thousands of family units. Dominantly female workforce in shelling/peeling stages. Kollam port proximity.",
        "year_of_existence_origin": "1920s"
    },
    {
        "id": "cluster_123", "name": "Thrissur Gold & Jewellery Cluster",
        "location": {"city": "Thrissur", "state": "Kerala", "approx_lat": 10.5276, "approx_lng": 76.2144},
        "category": "Gems & Jewellery", "products": ["22K gold jewellery", "Traditional Kerala designs (temple jewellery)", "Diamond jewellery"],
        "major_trading_partners": ["Middle East (NRI demand)", "USA", "Singapore"],
        "business_size_approx": "Kerala gold retail market ~₹60,000+ Crores. Thrissur is the wholesale hub.",
        "major_players": ["Kalyan Jewellers", "Malabar Gold", "Josco", "Bhima Jewellers"],
        "cluster_synergies": "Highest per-capita gold consumption state. Massive NRI remittance-driven demand. GCC-based Kerala diaspora buying patterns drive production volumes.",
        "year_of_existence_origin": "Antiquity. Commercialized heavily post-1970s Gulf boom."
    },
    {
        "id": "cluster_124", "name": "Kannur Handloom Cluster",
        "location": {"city": "Kannur", "state": "Kerala", "approx_lat": 11.8745, "approx_lng": 75.3704},
        "category": "Handlooms & Textiles", "products": ["Kannur woven fabrics", "Bed spreads", "Home furnishing textiles"],
        "major_trading_partners": ["USA", "Europe", "Middle East"],
        "business_size_approx": "₹2,500 Crores. Employs ~50,000 weavers.",
        "major_players": ["Kannur Handloom Weavers Cooperative", "Cannanore Spinning & Weaving Mills"],
        "cluster_synergies": "Co-operative society model ensures fair wages and design IP. Close proximity to northern Kerala cotton growing belt. Strong state government marketing support.",
        "year_of_existence_origin": "15th Century (Patronized by Kolathiri Rajas)"
    },
    {
        "id": "cluster_125", "name": "Wayanad Coffee & Spice Cluster",
        "location": {"city": "Kalpetta/Wayanad", "state": "Kerala", "approx_lat": 11.6096, "approx_lng": 76.0834},
        "category": "Agri-Processing", "products": ["Arabica/Robusta coffee", "Black pepper", "Cardamom", "Ginger"],
        "major_trading_partners": ["Italy", "Germany", "USA", "Middle East"],
        "business_size_approx": "₹4,000+ Crores. Wayanad is India's largest Robusta coffee district.",
        "major_players": ["Coffee Board of India", "Tata Coffee", "Various tribal cooperative FPOs"],
        "cluster_synergies": "Unique highland ecology combining coffee, spices and tea on same farm. Tribal communities integral to harvesting. GI protection for Wayanad Robusta.",
        "year_of_existence_origin": "Late 19th Century (British plantation era)"
    },
    {
        "id": "cluster_126", "name": "Mysuru Silk & Sandalwood Cluster",
        "location": {"city": "Mysuru", "state": "Karnataka", "approx_lat": 12.2958, "approx_lng": 76.6394},
        "category": "Silk & Luxury Goods", "products": ["Mysore silk sarees", "Sandalwood oil", "Sandalwood crafts", "Rosewood furniture"],
        "major_trading_partners": ["USA", "Middle East", "Europe", "Japan"],
        "business_size_approx": "₹3,000 Crores combined (silk + sandalwood).",
        "major_players": ["Karnataka Silk Industries Corporation (KSIC)", "Karnataka Soaps & Detergents (Sandal soap)", "Local master weavers"],
        "cluster_synergies": "Royal Wadiyar patronage created deep institutional silk infrastructure. State monopoly on sandalwood maintains quality. KSIC's Mysore Silk brand globally recognized.",
        "year_of_existence_origin": "1912 (KSIC established by Mysore Maharaja)"
    },
    {
        "id": "cluster_127", "name": "Bengaluru IT & Aerospace Cluster",
        "location": {"city": "Bengaluru", "state": "Karnataka", "approx_lat": 12.9716, "approx_lng": 77.5946},
        "category": "IT/ITES & Aerospace", "products": ["Software services", "Aerospace components", "Defense electronics", "BPO/KPO"],
        "major_trading_partners": ["USA", "Europe", "Japan", "Global MNCs"],
        "business_size_approx": "IT alone ~$45 Billion+ export contribution. India's largest tech city.",
        "major_players": ["Infosys", "Wipro", "HAL", "ISRO", "DRDO", "Airbus India", "Boeing India"],
        "cluster_synergies": "PSU anchor institutions (HAL, ISRO, BEL, DRDO) seeded private tech & aerospace. IISc/IIM presence. Whitefield-Electronic City-Outer Ring Road tech corridor.",
        "year_of_existence_origin": "1950s (PSU anchors), 1990s IT boom"
    },
    {
        "id": "cluster_128", "name": "Hubli-Dharwad Cotton & Pharma Cluster",
        "location": {"city": "Hubli", "state": "Karnataka", "approx_lat": 15.3647, "approx_lng": 75.1240},
        "category": "Textiles & Pharmaceuticals", "products": ["Cotton yarn", "Cotton fabric", "Generic pharma formulations"],
        "major_trading_partners": ["Middle East (textiles)", "Africa (pharma)", "Domestic"],
        "business_size_approx": "₹5,000 Crores combined.",
        "major_players": ["Dharwad Spinning Mills", "Various Karnataka pharma MSMEs", "Finolex Cables (manufacturing unit)"],
        "cluster_synergies": "North Karnataka cotton belt feeds spinners. KIADB industrial estates host pharma units. Rail junction makes it a natural distribution hub for North Karnataka.",
        "year_of_existence_origin": "1960s (KIADB estates)"
    },
    {
        "id": "cluster_129", "name": "Bellary Iron Ore & Steel Cluster",
        "location": {"city": "Bellary (Ballari)", "state": "Karnataka", "approx_lat": 15.1394, "approx_lng": 76.9214},
        "category": "Mining & Metals", "products": ["Iron ore", "Sponge iron", "Steel billets", "Pig iron"],
        "major_trading_partners": ["China (iron ore)", "Domestic steel plants"],
        "business_size_approx": "₹20,000 Crores+ at peak. Major iron ore reserve district.",
        "major_players": ["JSW Steel (Toranagallu)", "NMDC", "Sandur Manganese"],
        "cluster_synergies": "Bellary-Hospet-Sandur triangle has one of Asia's richest iron ore deposits. JSW Toranagallu integrated plant (one of world's largest single location steel plants).",
        "year_of_existence_origin": "1970s (NMDC), 1990s (private mining boom)"
    },
    {
        "id": "cluster_130", "name": "Bidar Bidriware Craft Cluster",
        "location": {"city": "Bidar", "state": "Karnataka", "approx_lat": 17.9104, "approx_lng": 77.5199},
        "category": "Handicrafts & Metalware", "products": ["Bidriware (zinc-copper alloy with silver inlay)", "Decorative boxes", "Hookah bases", "Jewellery"],
        "major_trading_partners": ["USA", "Europe", "Middle East", "Domestic collectors"],
        "business_size_approx": "₹300 Crores. Niche GI-protected craft.",
        "major_players": ["Bidar Bidriware Craft Cooperative", "Individual master craftsmen"],
        "cluster_synergies": "Unique dark mud of Bidar's fort used to oxidize the zinc alloy. Persian-origin craft (Bidar Sultanate era) exclusively practiced by this community.",
        "year_of_existence_origin": "14th-15th Century (Bahmani Sultanate)"
    },
    {
        "id": "cluster_131", "name": "Nagpur Orange, Coal & Power Cluster",
        "location": {"city": "Nagpur", "state": "Maharashtra", "approx_lat": 21.1458, "approx_lng": 79.0882},
        "category": "Agri-Processing & Energy", "products": ["Nagpur orange (Santra)", "Orange juice/pulp", "Coal derivatives", "Power generation"],
        "major_trading_partners": ["Domestic (fruit)", "Germany/Middle East (citrus oil)", "Domestic (power/coal)"],
        "business_size_approx": "₹5,000+ Crores. Major infrastructure & services hub of Central India.",
        "major_players": ["Vidarbha Orange Growers Assoc.", "WCL (Western Coalfields)", "NTPC Koradi/Khaparkheda"],
        "cluster_synergies": "Geographic center of India. MIHAN SEZ/Airport hub drives logistics. GI-tagged Nagpur orange. Coal belt of Vidarbha powers adjacent sponge iron & power plants.",
        "year_of_existence_origin": "Pre-independence (oranges), 1960s (coal/power)"
    },
    {
        "id": "cluster_132", "name": "Aurangabad Automotive & Pharma Cluster",
        "location": {"city": "Aurangabad (Chhatrapati Sambhajinagar)", "state": "Maharashtra", "approx_lat": 19.8762, "approx_lng": 75.3433},
        "category": "Automotive & Pharmaceuticals", "products": ["Two-wheelers", "Auto components", "Pharma formulations", "Beer (breweries)"],
        "major_trading_partners": ["Global OEM supply chains", "Africa (pharma)", "Middle East"],
        "business_size_approx": "₹30,000+ Crores. Called 'Detroit of Maharashtra'.",
        "major_players": ["Bajaj Auto (HQ)", "Skoda-Volkswagen (Chakan)", "Wockhardt", "Glenmark", "Colgate-Palmolive"],
        "cluster_synergies": "MIDC industrial estates historically attracted auto/pharma. Bajaj Auto's massive HQ anchors an entire Tier 1/2 supplier ecosystem. Strong engineering college talent pool.",
        "year_of_existence_origin": "1960s (MIDC)"
    },
    {
        "id": "cluster_133", "name": "Sangli Turmeric & Grape Cluster",
        "location": {"city": "Sangli", "state": "Maharashtra", "approx_lat": 16.8524, "approx_lng": 74.5815},
        "category": "Agri-Processing", "products": ["Turmeric (dried & powder)", "Table grapes", "Raisins"],
        "major_trading_partners": ["Middle East", "USA", "Bangladesh", "Europe"],
        "business_size_approx": "₹4,000+ Crores. Asia's largest turmeric trading market.",
        "major_players": ["Sangli APMC (Asia's largest turmeric yard)", "Mahagrapes cooperative"],
        "cluster_synergies": "Sangli's APMC hosts Asia's single-largest turmeric spot market. Irrigated grape cultivation in Tasgaon belt feeds raisin factories. Proximity to Kolhapur foundry for farm equipment.",
        "year_of_existence_origin": "1950s (organized APMC trading)"
    },
    {
        "id": "cluster_134", "name": "Jalgaon Banana & Plastic Pipes Cluster",
        "location": {"city": "Jalgaon", "state": "Maharashtra", "approx_lat": 21.0077, "approx_lng": 75.5626},
        "category": "Agri-Processing & Plastics", "products": ["Banana (Kela)", "PVC/HDPE agricultural pipes", "Banana chips"],
        "major_trading_partners": ["Middle East (banana)", "Domestic agriculture (pipes)"],
        "business_size_approx": "₹6,000 Crores. Jalgaon produces 30% of India's bananas.",
        "major_players": ["Jalgaon Banana Producers Cooperative", "Prince Pipes (plant here)", "Nilkamal Plastics"],
        "cluster_synergies": "Banana farming drove massive demand for drip irrigation pipes. Local plastics industry grew organically to supply this need. 'Banana City of India' branding.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_135", "name": "Sindhudurg Cashew & Kokum Cluster",
        "location": {"city": "Kudal/Sindhudurg", "state": "Maharashtra", "approx_lat": 16.0493, "approx_lng": 73.6631},
        "category": "Agri-Processing & Tourism", "products": ["Cashew kernels", "Kokum syrup/butter", "Feni (cashew spirit)", "Coastal tourism"],
        "major_trading_partners": ["Domestic (Kokum)", "USA/EU (cashew kernels)", "GCC (Feni)"],
        "business_size_approx": "₹2,000 Crores combined.",
        "major_players": ["Konkan Agro Products Cooperative", "Local distilleries (Feni)", "Resort chains"],
        "cluster_synergies": "GI-tagged Konkan Alphonso mango and cashew leverage 'natural origin' branding. Feni (cashew-distilled spirit) is GI-protected Goa/Konkan product.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_136", "name": "Hosur Auto & Electronics Cluster",
        "location": {"city": "Hosur", "state": "Tamil Nadu", "approx_lat": 12.7409, "approx_lng": 77.8253},
        "category": "Automotive & Electronics", "products": ["Two-wheelers", "Electric vehicles", "PCBs", "Auto components"],
        "major_trading_partners": ["Global OEM chains", "USA", "Europe"],
        "business_size_approx": "₹40,000+ Crores. Rapid EV industry influx.",
        "major_players": ["TVS Motor Company", "Ola Electric", "Foxconn (Bharat FIH)", "Titan Company"],
        "cluster_synergies": "Located 40km from Bengaluru, captures talent without city costs. SIPCOT Hosur estate. TVS as anchor OEM created entire ancillary ecosystem. Ola Electric's mega EV factory.",
        "year_of_existence_origin": "1980s (SIPCOT)"
    },
    {
        "id": "cluster_137", "name": "Madurai Handloom & Brass Cluster",
        "location": {"city": "Madurai", "state": "Tamil Nadu", "approx_lat": 9.9252, "approx_lng": 78.1198},
        "category": "Handlooms & Metalware", "products": ["Madurai Sungudi sarees", "Brass idols", "Stone temple carvings"],
        "major_trading_partners": ["Domestic temples & NRI diaspora", "USA", "Singapore"],
        "business_size_approx": "₹2,000 Crores. Deep religious economy anchoring traditional crafts.",
        "major_players": ["Tamil Nadu Handloom Cooperative", "Local Sthapathi (sculptor) guilds"],
        "cluster_synergies": "Meenakshi Amman Temple creates year-round pilgrim demand for brass idols, silk, and stone work. Skilled Sthapathi sculptors trained in Shilpa Shastra (ancient manual).",
        "year_of_existence_origin": "Antiquity. Commercialized in modern form post-1950s."
    },
    {
        "id": "cluster_138", "name": "Salem Steel Rolling & Textiles Cluster",
        "location": {"city": "Salem", "state": "Tamil Nadu", "approx_lat": 11.6643, "approx_lng": 78.1460},
        "category": "Steel & Textiles", "products": ["Steel bars & rods", "Cotton/polyester yarn", "Silk sarees"],
        "major_trading_partners": ["Domestic construction (steel)", "Middle East (textiles)"],
        "business_size_approx": "₹15,000+ Crores combined.",
        "major_players": ["Salem Steel Plant (SAIL)", "Jayashree Textiles", "Venus Wire Industries"],
        "cluster_synergies": "SAIL's Salem Steel Plant produces specialty stainless steel flats. Textile mills leveraging Tamil Nadu power tariff advantages. Salem's crossroads location — NH connectivity to Bengaluru/Chennai.",
        "year_of_existence_origin": "1982 (SAIL plant), 1970s (textiles)"
    },
    {
        "id": "cluster_139", "name": "Erode Turmeric & Textiles Cluster",
        "location": {"city": "Erode", "state": "Tamil Nadu", "approx_lat": 11.3410, "approx_lng": 77.7172},
        "category": "Agri-Processing & Textiles", "products": ["Turmeric (Salem/Erode variety)", "Ready-made garments", "Cotton fabrics"],
        "major_trading_partners": ["Middle East", "USA", "Domestic"],
        "business_size_approx": "₹8,000 Crores combined. Erode called 'Textile City' & 'Turmeric City'.",
        "major_players": ["Erode Cloth Merchants Association", "KG Denim", "Local turmeric APMCs"],
        "cluster_synergies": "Textile city model: cloth merchants act as financiers-cum-buyers for powerloom weavers. Kumarapalayam (nearby) is major powerloom cluster.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_140", "name": "Thanjavur Bronze Casting & Veena Cluster",
        "location": {"city": "Thanjavur", "state": "Tamil Nadu", "approx_lat": 10.7870, "approx_lng": 79.1378},
        "category": "Handicrafts & Musical Instruments", "products": ["Bronze Panchaloha idols", "Veena (string instrument)", "Thanjavur art plates", "Tanjore paintings"],
        "major_trading_partners": ["Domestic temple trusts", "USA", "Singapore", "Malaysia"],
        "business_size_approx": "₹1,500 Crores. GI-protected crafts.",
        "major_players": ["Swamimalai Stapathis", "Thanjavur Veena Makers Association"],
        "cluster_synergies": "Ancient Chola bronze casting (lost-wax cire-perdue method) handed down in Sthapathi families. Nearby Swamimalai is the dedicated Panchaloha foundry village.",
        "year_of_existence_origin": "9th-11th Century Chola period"
    },
    {
        "id": "cluster_141", "name": "Cuddalore SIPCOT Chemical Cluster",
        "location": {"city": "Cuddalore", "state": "Tamil Nadu", "approx_lat": 11.7480, "approx_lng": 79.7714},
        "category": "Chemicals & Petrochemicals", "products": ["Industrial chemicals", "Leather chemicals", "Dyes", "Specialty polymers"],
        "major_trading_partners": ["Global industrial buyers", "Domestic"],
        "business_size_approx": "₹12,000+ Crores. SIPCOT Cuddalore one of South India's largest chemical estates.",
        "major_players": ["Syngenta India", "Manali Petrochemicals", "CPCL downstream", "Kothari Sugars"],
        "cluster_synergies": "SIPCOT-managed estate with Common Effluent Treatment Plants. Proximity to Chennai Port. Historically drew leather & textile chemical units serving local Tamil Nadu industries.",
        "year_of_existence_origin": "1970s (SIPCOT estate)"
    },
    {
        "id": "cluster_142", "name": "Vijayawada Tobacco & Pharma Cluster",
        "location": {"city": "Vijayawada", "state": "Andhra Pradesh", "approx_lat": 16.5062, "approx_lng": 80.6480},
        "category": "Tobacco & Pharmaceuticals", "products": ["Flue-cured Virginia (FCV) tobacco", "Cigarettes", "Generic drugs"],
        "major_trading_partners": ["USA (tobacco leaf)", "Germany", "Russia", "Domestic pharma"],
        "business_size_approx": "₹10,000+ Crores (tobacco). AP is India's largest tobacco state.",
        "major_players": ["ITC (cigarettes)", "VST Industries", "Godfrey Phillips", "Hetero Drugs"],
        "cluster_synergies": "Krishna-Guntur belt is world's finest FCV tobacco region. ITC's massive cigarette factory. Pharma units benefit from AP pharma policy incentives.",
        "year_of_existence_origin": "1920s (Tobacco cultivation). Pharma: 1990s."
    },
    {
        "id": "cluster_143", "name": "Guntur Chilli Cluster",
        "location": {"city": "Guntur", "state": "Andhra Pradesh", "approx_lat": 16.3067, "approx_lng": 80.4365},
        "category": "Agri-Processing & Spices", "products": ["Dry red chillies (Guntur Sannam)", "Chilli powder", "Paprika", "Oleoresin"],
        "major_trading_partners": ["China", "Sri Lanka", "Bangladesh", "Malaysia", "USA"],
        "business_size_approx": "₹8,000+ Crores. Guntur alone trades 30% of world's chilli volume.",
        "major_players": ["Guntur APMC (world's largest chilli yard)", "AVT Natural Products", "Synthite Industries"],
        "cluster_synergies": "Asia's single largest chilli wholesale market (Guntur APMC). GI-protected Guntur Sannam variety. World buyers set global chilli prices here.",
        "year_of_existence_origin": "18th Century. Industrialized post-1950s."
    },
    {
        "id": "cluster_144", "name": "Nellore Shrimp & Aquaculture Cluster",
        "location": {"city": "Nellore", "state": "Andhra Pradesh", "approx_lat": 14.4426, "approx_lng": 79.9865},
        "category": "Marine & Aquaculture", "products": ["Vannamei shrimp", "Black tiger prawns", "Fish meal"],
        "major_trading_partners": ["USA", "EU", "Japan", "China"],
        "business_size_approx": "₹15,000+ Crores. AP produces ~70% of India's shrimp exports.",
        "major_players": ["Avanti Feeds (HQ in Vizag)", "Waterbase Ltd", "CP Aquaculture"],
        "business_size_approx": "₹15,000+ Crores. AP produces ~70% of India's shrimp exports.",
        "cluster_synergies": "Entire coastal belt converted to aquaculture ponds. Dense shrimp hatchery, feed manufacturing, and processing plant ecosystem. Direct cold-chain connectivity to Chennai Airport.",
        "year_of_existence_origin": "1990s (Vannamei introduced 2009 — massive boom)"
    },
    {
        "id": "cluster_145", "name": "Tirupati Religious Economy & IT Cluster",
        "location": {"city": "Tirupati", "state": "Andhra Pradesh", "approx_lat": 13.6288, "approx_lng": 79.4192},
        "category": "Religious Economy & IT", "products": ["Religious tourism", "Laddu prasadam", "Stone carvings", "IT services (Tirupati STP)"],
        "major_trading_partners": ["Domestic pilgrims (100K+/day)", "NRI donors globally"],
        "business_size_approx": "TTD alone manages ₹15,000+ Crores per year in donations and commerce.",
        "major_players": ["Tirumala Tirupati Devasthanams (TTD)", "AP STP (Software Technology Park)"],
        "cluster_synergies": "World's richest temple (TTD) drives massive hotel, food, transport, and handicraft economy. IT STP leverages educated local workforce. Renigunta Airport supports pilgrim and cargo.",
        "year_of_existence_origin": "Antiquity. IT cluster: 2000s."
    },
    {
        "id": "cluster_146", "name": "Nizamabad Turmeric & Pharmaceutical Cluster",
        "location": {"city": "Nizamabad", "state": "Telangana", "approx_lat": 18.6725, "approx_lng": 78.0941},
        "category": "Agri-Processing & Pharma", "products": ["Turmeric", "Maize-based products", "Bulk pharma APIs"],
        "major_trading_partners": ["Domestic", "Middle East", "Bangladesh"],
        "business_size_approx": "₹3,000 Crores. Major turmeric market.",
        "major_players": ["Nizamabad APMC", "Local pharma MSMEs (Telangana TSIIC estate)"],
        "cluster_synergies": "Telangana's 'Golden Turmeric' has GI tag application. Irrigation canals support large-scale maize & turmeric farming. Pharma units in TSIIC estate benefit from Hyderabad pharma ecosystem spillover.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_147", "name": "Karimnagar Granite & Furniture Cluster",
        "location": {"city": "Karimnagar", "state": "Telangana", "approx_lat": 18.4386, "approx_lng": 79.1288},
        "category": "Minerals & Furniture", "products": ["Polished granite slabs", "Modular furniture", "Steel furniture"],
        "major_trading_partners": ["USA", "Middle East", "Europe (granite)", "Domestic (furniture)"],
        "business_size_approx": "₹3,500 Crores. Rich 'Tan Brown' and 'Black Galaxy' granite reserves.",
        "major_players": ["Bharath Granites", "SRI Granites", "Local gang-saw operators"],
        "cluster_synergies": "Karimnagar-Jagityal belt holds exclusive 'Black Galaxy' granite (black with gold specs) — a globally premium variety commanding highest prices. Dense quarry-processing-export ecosystem.",
        "year_of_existence_origin": "1980s"
    },
    {
        "id": "cluster_148", "name": "Siddipet Pharmaceutical Cluster",
        "location": {"city": "Siddipet", "state": "Telangana", "approx_lat": 18.1012, "approx_lng": 78.8519},
        "category": "Pharmaceuticals", "products": ["Bulk APIs", "Formulations", "Biotech products"],
        "major_trading_partners": ["USA", "Europe", "Africa"],
        "business_size_approx": "₹5,000+ Crores. TSIIC Siddipet Pharma City is rapidly growing.",
        "major_players": ["MSN Labs", "Laurus Labs (units)", "Aurobindo Pharma (units)"],
        "cluster_synergies": "Part of Telangana Pharma City initiative — world's largest planned pharma industrial park near Hyderabad. Shared CETP, logistics, and testing infrastructure.",
        "year_of_existence_origin": "2015+ (Telangana Pharma City initiative)"
    },
    {
        "id": "cluster_149", "name": "Kakinada Port & Fertilizer Cluster",
        "location": {"city": "Kakinada", "state": "Andhra Pradesh", "approx_lat": 16.9891, "approx_lng": 82.2475},
        "category": "Port, Fertilizers & Petrochemicals", "products": ["Complex fertilizers", "LNG/LPG handling", "Bulk cargo exports"],
        "major_trading_partners": ["Middle East (LNG)", "Southeast Asia", "Domestic fertilizer users"],
        "business_size_approx": "Multi-billion dollar port hub. ONGC Krishna-Godavari basin offshore.",
        "major_players": ["Kakinada Seaports Ltd", "Coromandel Fertilizers", "ONGC (offshore)"],
        "cluster_synergies": "Deep draft port + proximity to KG Basin gas finds create natural LNG/petrochemical cluster. Coromandel Fertilizer benefits from port proximity for phosphate rock import.",
        "year_of_existence_origin": "1999 (new private port)"
    },
    {
        "id": "cluster_150", "name": "Vellore Leather & Medical Tourism Cluster",
        "location": {"city": "Vellore", "state": "Tamil Nadu", "approx_lat": 12.9165, "approx_lng": 79.1325},
        "category": "Leather & Healthcare", "products": ["Finished leather goods", "Shoe uppers", "Medical services (CMC)"],
        "major_trading_partners": ["Europe (leather)", "Global medical tourists (CMC Hospital)"],
        "business_size_approx": "₹6,000+ Crores. CMC Vellore is globally top-ranked hospital.",
        "major_players": ["CMC (Christian Medical College Hospital)", "Super Tannery", "Farida Group units"],
        "cluster_synergies": "CMC Vellore drives massive medical tourism economy. Leather cluster complements Ambur-Ranipet (30km proximity) supply chain.",
        "year_of_existence_origin": "Leather: 1960s; CMC hospital: 1900 (founded by Ida Scudder)"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
