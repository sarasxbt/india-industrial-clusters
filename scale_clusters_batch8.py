import json

new_clusters = [
    {
        "id": "cluster_181", "name": "Meerut Sports Goods Cluster",
        "location": {"city": "Meerut", "state": "Uttar Pradesh", "approx_lat": 28.9845, "approx_lng": 77.7064},
        "category": "Sports Goods", "products": ["Cricket bats & pads", "Hockey balls", "Sports gloves", "Athletic footwear"],
        "major_trading_partners": ["UK", "Australia", "USA", "Europe"],
        "business_size_approx": "₹3,000 Crores. Meerut is India's largest sports goods city.",
        "major_players": ["BDM Sports", "SS Cricket", "MRF Bat (Meerut assembly)", "SG Cricket"],
        "cluster_synergies": "SG and SS brands are used by Indian national cricket team. Willow clefts sourced from Kashmir. Dense network of bat shapers, cane weavers, and leather stitchers in same locality.",
        "year_of_existence_origin": "1930s (British era sports demand)"
    },
    {
        "id": "cluster_182", "name": "Kannauj Perfume & Attar Cluster",
        "location": {"city": "Kannauj", "state": "Uttar Pradesh", "approx_lat": 27.0557, "approx_lng": 79.9109},
        "category": "Fragrances & Aroma Chemicals", "products": ["Attar (traditional perfume)", "Essential oils", "Rose water", "Mitti attar"],
        "major_trading_partners": ["Middle East (largest buyer)", "Europe", "USA"],
        "business_size_approx": "₹3,000+ Crores. Kannauj is India's 'Perfume City', producing 70%+ of India's attar.",
        "major_players": ["Local attar manufacturing families", "Kannauj Perfumers Association"],
        "cluster_synergies": "Traditional hydro-distillation (deg-bhapka) in copper vessels. 'Mitti Attar' (petrichor/rain-on-earth fragrance) is India's unique global export. Unique concentration of rose farms.",
        "year_of_existence_origin": "Antiquity (5,000-year tradition). Industrialized Mughal era."
    },
    {
        "id": "cluster_183", "name": "Muzaffarnagar Sugar & Paper Cluster",
        "location": {"city": "Muzaffarnagar", "state": "Uttar Pradesh", "approx_lat": 29.4727, "approx_lng": 77.6985},
        "category": "Agri-Processing & Paper", "products": ["Sugar", "Molasses", "Ethanol", "Newsprint paper"],
        "major_trading_partners": ["Domestic (sugar & ethanol)", "Middle East (sugar export)"],
        "business_size_approx": "₹15,000 Crores. UP produces 30% of India's sugar.",
        "major_players": ["Triveni Engineering", "Dhampur Sugar Mills", "Shamli Sugar (DCM Shriram)"],
        "cluster_synergies": "Western UP sugarcane belt feeds multiple integrated sugar mills that also produce ethanol (national biofuel program). Sugarcane bagasse feeds captive paper mills.",
        "year_of_existence_origin": "1930s"
    },
    {
        "id": "cluster_184", "name": "Lucknow Chikankari & Zardozi Cluster",
        "location": {"city": "Lucknow", "state": "Uttar Pradesh", "approx_lat": 26.8467, "approx_lng": 80.9462},
        "category": "Textiles & Embroidery", "products": ["Chikankari (white thread embroidery)", "Zardozi (gold metallic embroidery)", "Salwar suits", "Sarees"],
        "major_trading_partners": ["USA", "UK", "Middle East", "Domestic premium market"],
        "business_size_approx": "₹3,500 Crores. 2.5 lakh artisans (predominantly Muslim women at-home workers).",
        "major_players": ["Lucknow Chikan Craft Cooperative", "Telia", "Fabindia sourcing"],
        "cluster_synergies": "Nawab of Awadh's patronage created a specialized feminine embroidery tradition. Entire craft chain happens in home courtyards — fabric printing, bakhiya stitching, shadow work, washing — micro-division of labour.",
        "year_of_existence_origin": "17th Century (Nawab era). GI-tagged."
    },
    {
        "id": "cluster_185", "name": "Bareilly Furniture & Zari Cluster",
        "location": {"city": "Bareilly", "state": "Uttar Pradesh", "approx_lat": 28.3670, "approx_lng": 79.4304},
        "category": "Furniture & Textiles", "products": ["Bamboo/cane furniture", "Zari (gold thread) work", "Surmai antimony"],
        "major_trading_partners": ["Middle East", "Domestic"],
        "business_size_approx": "₹2,500 Crores combined. 'Zari Nagari' and 'Furniture City' of UP.",
        "major_players": ["Local MSME artisan workshops", "Bareilly Furniture Manufacturers Association"],
        "cluster_synergies": "Bareilly lies on trade route between Terai bamboo forests and plains markets, making cane furniture natural. Zari weaving (metallic thread) continues Mughal-era tradition.",
        "year_of_existence_origin": "Mughal era"
    },
    {
        "id": "cluster_186", "name": "Gorakhpur Sugar & Fertilizer Cluster",
        "location": {"city": "Gorakhpur", "state": "Uttar Pradesh", "approx_lat": 26.7606, "approx_lng": 83.3732},
        "category": "Agri-Processing & Chemicals", "products": ["Sugar", "Ethanol", "Urea (HFCL)", "Plastic goods"],
        "major_trading_partners": ["Domestic agricultural sector (urea)", "Pan-India (sugar)"],
        "business_size_approx": "₹10,000+ Crores. HFCL (Hindustan Fertilizer Corp.) urea plant.",
        "major_players": ["Hindustan Fertilizers Corp Ltd", "Triveni Engineering (sugar)"],
        "cluster_synergies": "Eastern UP sugarcane belt. GAIL gas pipeline feeds HFCL fertilizer plant. Terai region proximity to Nepal border creates cross-border agricultural trade.",
        "year_of_existence_origin": "1970s (Fertilizer plant era)"
    },
    {
        "id": "cluster_187", "name": "Mathura-Vrindavan Religious Economy Cluster",
        "location": {"city": "Mathura", "state": "Uttar Pradesh", "approx_lat": 27.4924, "approx_lng": 77.6737},
        "category": "Religious Economy & Petroleum", "products": ["Religious items (deity idols, flowers, incense)", "Mathura Peda (sweet)", "Petroleum products (IOCL refinery)"],
        "major_trading_partners": ["Domestic pilgrims (100,000+ daily)", "IOCL domestic grid"],
        "business_size_approx": "₹15,000+ Crores (IOCL refinery). Religious economy ~₹3,000 Crores.",
        "major_players": ["IOCL Mathura Refinery (country's oldest)", "Local panda pujari guilds"],
        "cluster_synergies": "India's oldest large refinery (IOCL Mathura, 1972) co-exists with the world's most visited religious site. Krishna janmabhoomi pilgrimage drives year-round hospitality and craft demand.",
        "year_of_existence_origin": "3000 BC+ (religious). IOCL Refinery: 1972."
    },
    {
        "id": "cluster_188", "name": "Ghaziabad Engineering & Electronics Cluster",
        "location": {"city": "Ghaziabad", "state": "Uttar Pradesh", "approx_lat": 28.6692, "approx_lng": 77.4538},
        "category": "Engineering & Electronics", "products": ["Industrial valves", "Electronic goods", "Cables & wires", "Auto parts"],
        "major_trading_partners": ["Domestic industrial buyers", "Middle East"],
        "business_size_approx": "₹20,000+ Crores. Part of NCR's industrial corridor.",
        "major_players": ["Havells (HQ)", "Traco Cable", "Bharat Heavy Plate Vessels", "MOSER BAER"],
        "cluster_synergies": "NH-58 corridor (Delhi-Haridwar). DMIC (Delhi-Mumbai Industrial Corridor) projects. Havells HQ creates global brand identity. Proximity to Delhi NCR market enables same-day delivery.",
        "year_of_existence_origin": "1960s-1970s"
    },
    {
        "id": "cluster_189", "name": "Prayagraj Paper & Printing Cluster",
        "location": {"city": "Prayagraj (Allahabad)", "state": "Uttar Pradesh", "approx_lat": 25.4358, "approx_lng": 81.8463},
        "category": "Paper & Printing", "products": ["Newsprint", "Books & educational publishing", "Paper bags"],
        "major_trading_partners": ["Pan-India educational publishers", "Government printing contracts"],
        "business_size_approx": "₹3,000 Crores. Major education & publishing hub given Allahabad's academic legacy.",
        "major_players": ["UP Rajya Vidyut Nigam (paper)", "Local publishing houses"],
        "cluster_synergies": "India's competitive exam coaching industry (Prayagraj is UPSC coaching hub) creates massive educational book printing demand. River Yamuna-Ganga provides paper mill water needs.",
        "year_of_existence_origin": "British era (1890s)"
    },
    {
        "id": "cluster_190", "name": "Jodhpur Handicrafts & Furniture Cluster",
        "location": {"city": "Jodhpur", "state": "Rajasthan", "approx_lat": 26.2389, "approx_lng": 73.0243},
        "category": "Handicrafts & Furniture", "products": ["Antique reproductions (furniture)", "Marble carvings", "Mojari footwear", "Metal art"],
        "major_trading_partners": ["USA", "Europe", "Australia", "Japan"],
        "business_size_approx": "₹4,000+ Crores. Jodhpur is India's largest antique furniture export hub.",
        "major_players": ["Jodhpur Handicrafts Export Promotion Council", "Local master craftsmen clusters"],
        "cluster_synergies": "Teak wood from Gujarat/MP, stone from nearby Nagaur, and iron ore from local deposits. Dense network of carpenters, stone carvers, and metalworkers. Specialty in Victorian/Mughal reproduction furniture.",
        "year_of_existence_origin": "17th Century. Export boom: 1990s."
    },
    {
        "id": "cluster_191", "name": "Udaipur Zinc, Marble & Tourism Cluster",
        "location": {"city": "Udaipur", "state": "Rajasthan", "approx_lat": 24.5854, "approx_lng": 73.7125},
        "category": "Minerals & Tourism", "products": ["Zinc & lead", "Marble", "Slates", "Heritage tourism"],
        "major_trading_partners": ["Global (zinc via Vedanta)", "Middle East (marble)", "Global tourists"],
        "business_size_approx": "₹20,000+ Crores (zinc alone). Major heritage tourism city.",
        "major_players": ["Hindustan Zinc (Vedanta Group)", "RK Marble (nearby Kishangarh)"],
        "cluster_synergies": "Rajpura-Dariba-Zawar mine belt (world's richest zinc deposit). Hindustan Zinc operates world's largest underground zinc mine. Heritage lake-city tourism creates parallel luxury economy.",
        "year_of_existence_origin": "Zinc: 1966 (HZL). Tourism: ancient (Maharana Pratap legacy)."
    },
    {
        "id": "cluster_192", "name": "Kota Textiles & Engineering Cluster",
        "location": {"city": "Kota", "state": "Rajasthan", "approx_lat": 25.2138, "approx_lng": 75.8648},
        "category": "Textiles & Engineering", "products": ["Kota Doria sarees", "Textiles", "Engineering goods (JK Tyre)", "Coaching industry"],
        "major_trading_partners": ["Domestic (Kota Doria)", "Pan-India (engineering)", "NRI/domestic (coaching)"],
        "business_size_approx": "₹15,000 Crores combined. Kota is India's coaching capital.",
        "major_players": ["Allen Career Institute", "Resonance", "JK Tyre (Kota plant)", "Chambal Fertilizers"],
        "cluster_synergies": "Chambal River provides water to Kota's chemical-fertilizer-industrial complex. JK Tyre's largest plant is here. Education cluster (IIT/NEET coaching) generates ₹5,000+ Crores service economy.",
        "year_of_existence_origin": "Kota Doria: 17th century. Industries: 1960s. Coaching: 1990s."
    },
    {
        "id": "cluster_193", "name": "Bikaner Camel Leather & Food Cluster",
        "location": {"city": "Bikaner", "state": "Rajasthan", "approx_lat": 28.0229, "approx_lng": 73.3119},
        "category": "Handicrafts & Food Processing", "products": ["Camel leather goods", "Bikaneri Bhujia & Papad", "Woollen blankets"],
        "major_trading_partners": ["USA", "Europe (camel leather)", "Domestic (Bhujia)", "Middle East"],
        "business_size_approx": "₹4,000 Crores. Bikaneri Bhujia has GI tag; ₹2,000 Crore industry.",
        "major_players": ["Haldiram's Bikaner", "Bikanervala", "Camel International (leather)"],
        "cluster_synergies": "Bikaner is India's largest camel population zone. Camel leather goods cluster unique to Bikaner. Bhujia (gram flour snack) processing is deeply rooted in local food culture and now a global brand.",
        "year_of_existence_origin": "15th Century (Bikaner kingdom era)"
    },
    {
        "id": "cluster_194", "name": "Barmer Petroleum & Textiles Cluster",
        "location": {"city": "Barmer", "state": "Rajasthan", "approx_lat": 25.7463, "approx_lng": 71.3877},
        "category": "Oil & Gas & Textiles", "products": ["Crude oil (Barmer Basin)", "Ajrakh block prints", "Bandhani textiles"],
        "major_trading_partners": ["Domestic (crude)", "USA/Europe (block prints)"],
        "business_size_approx": "Crude: ₹10,000+ Crores. Textiles: ₹500 Crores.",
        "major_players": ["Cairn Energy (now Vedanta Oil)", "ONGC", "Local Khatri artisan community"],
        "cluster_synergies": "Barmer-Sanchore basin is western India's largest oil discovery. Traditional Ajrakh hand block printing (UNESCO-listed technique) co-exists — using natural indigo and iron-alum mordants.",
        "year_of_existence_origin": "Oil: 2004 discovery. Textiles: 400+ years."
    },
    {
        "id": "cluster_195", "name": "Sri Ganganagar Sugar & Cotton Cluster",
        "location": {"city": "Sri Ganganagar", "state": "Rajasthan", "approx_lat": 29.9110, "approx_lng": 73.8786},
        "category": "Agri-Processing & Textiles", "products": ["Sugar", "Cotton lint", "Kinnow citrus", "Wheat flour milling"],
        "major_trading_partners": ["Domestic (sugar & cotton)", "Pakistan border trade (citrus)"],
        "business_size_approx": "₹5,000+ Crores. Only irrigated, multi-crop district in Rajasthan.",
        "major_players": ["Sriganganagar Cooperative Sugar Mills", "Bikaji Foods (origin here)"],
        "cluster_synergies": "Indira Gandhi Canal (formerly Rajasthan Canal) transformed this desert zone into an agricultural powerhouse. Kinnow citrus exports via Attari-Wagah crossing to Pakistan.",
        "year_of_existence_origin": "1920s (founded by Maharaja Ganga Singh, Bikaner)"
    },
    {
        "id": "cluster_196", "name": "Jaisalmer Solar Energy & Tourism Cluster",
        "location": {"city": "Jaisalmer", "state": "Rajasthan", "approx_lat": 26.9157, "approx_lng": 70.9083},
        "category": "Renewable Energy & Tourism", "products": ["Solar power", "Wind energy", "Desert tourism"],
        "major_trading_partners": ["Domestic power grid", "International eco-tourists"],
        "business_size_approx": "₹15,000+ Crores solar investment. Tourism: ₹2,000 Crores.",
        "major_players": ["Adani Green Energy (Khavda near)", "ReNew Power", "NTPC Renewable"],
        "cluster_synergies": "Thar Desert receives India's highest solar irradiation. Rajasthan's flat terrain reduces land acquisition cost. Proximity to national HVDC grid corridors. Jaisalmer fort heritage drives luxury desert tourism.",
        "year_of_existence_origin": "Solar cluster: 2010s. Tourism: 12th Century (fort)."
    },
    {
        "id": "cluster_197", "name": "Gwalior Industrial & Defense Cluster",
        "location": {"city": "Gwalior", "state": "Madhya Pradesh", "approx_lat": 26.2183, "approx_lng": 78.1828},
        "category": "Textiles & Defense", "products": ["Worsted suiting fabrics", "Army textile supplies", "Engineering goods"],
        "major_trading_partners": ["Defense canteen supply (domestic)", "Government procurement"],
        "business_size_approx": "₹5,000 Crores. Major defense supply node.",
        "major_players": ["Grasim Industries (Birla Grawal plant)", "Raymond (plant)", "Indian Army Ordnance Depot"],
        "cluster_synergies": "Historically a major cantonment town. Birla Grawal's Gwalior facility produces premium worsted fabric. Raymond's MP plant. IAF and Army bases create massive defense procurement demand.",
        "year_of_existence_origin": "1935 (Grasim plant)"
    },
    {
        "id": "cluster_198", "name": "Jabalpur Defense & Engineering Cluster",
        "location": {"city": "Jabalpur", "state": "Madhya Pradesh", "approx_lat": 23.1815, "approx_lng": 79.9864},
        "category": "Defense & Heavy Engineering", "products": ["Artillery guns", "Military vehicles", "Explosives", "Paper (Narmada)"],
        "major_trading_partners": ["Indian Defense (domestic)", "MoD procurement"],
        "business_size_approx": "₹15,000+ Crores defense economy.",
        "major_players": ["Ordnance Factory Jabalpur (artillery)", "Gun Carriage Factory", "Narmada Paper Mills"],
        "cluster_synergies": "Jabalpur is India's defense ordnance manufacturing capital — 3 ordnance factories, 2 military hospitals, NDA (National Defence Academy) connection. Narmada River provides industrial water.",
        "year_of_existence_origin": "1817 (British Ordnance Factory)"
    },
    {
        "id": "cluster_199", "name": "Satna Cement Cluster",
        "location": {"city": "Satna", "state": "Madhya Pradesh", "approx_lat": 24.5697, "approx_lng": 80.8322},
        "category": "Cement & Limestone", "products": ["Portland cement", "White cement", "Clinker"],
        "major_trading_partners": ["Domestic construction (Pan-India)"],
        "business_size_approx": "₹12,000+ Crores. Satna-Rewa belt is India's 2nd largest cement cluster.",
        "major_players": ["UltraTech Cement", "ACC Cement", "Prism Cement", "JP (Jaiprakash) Cement"],
        "cluster_synergies": "Vindhya and Satpura limestone formation: one of India's richest deposits. 8+ mega cement plants in 50km radius. Inland port at Govindpura handles clinker export via Son River.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_200", "name": "Singrauli Coal & Power Cluster",
        "location": {"city": "Singrauli", "state": "Madhya Pradesh", "approx_lat": 24.2006, "approx_lng": 82.6677},
        "category": "Energy & Mining", "products": ["Thermal coal", "Electricity (grid supply)", "Aluminum (HINDALCO)"],
        "major_trading_partners": ["Domestic power grid"],
        "business_size_approx": "₹30,000+ Crores. India's 'Power Capital' — 20+ GW generating capacity.",
        "major_players": ["NTPC Vindhyachal (India's largest power station)", "NCL (Northern Coalfields Ltd)", "Hindalco Renukoot"],
        "cluster_synergies": "Korba-Singrauli-Jharkhand coal belt. NTPC Vindhyachal (4,760 MW) is world's 8th largest power station. Proximity of Hindalco Renukoot aluminum plant using ultra-cheap captive coal power.",
        "year_of_existence_origin": "1977 (NTPC Vindhyachal)"
    },
    {
        "id": "cluster_201", "name": "Bhopal IT, Pharma & Education Cluster",
        "location": {"city": "Bhopal", "state": "Madhya Pradesh", "approx_lat": 23.2599, "approx_lng": 77.4126},
        "category": "IT, Pharma & Education", "products": ["IT services", "Pharma formulations", "Higher education"],
        "major_trading_partners": ["Global (IT)", "Domestic pharma market"],
        "business_size_approx": "₹10,000+ Crores. MP's administrative and educational capital.",
        "major_players": ["HCL BPO (units)", "Labhganga Group pharma", "MANIT (NIT Bhopal)", "IIM Indore (satellite)"],
        "cluster_synergies": "State capital advantage draws IT investments. Dense engineering college ecosystem. MP MSME Department active SIDCUL equivalent (AKVN) for pharma/IT parks.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_202", "name": "Rewa Renewable Energy Cluster",
        "location": {"city": "Rewa", "state": "Madhya Pradesh", "approx_lat": 24.5362, "approx_lng": 81.3032},
        "category": "Renewable Energy", "products": ["Solar power", "Limestone", "White cement raw material"],
        "major_trading_partners": ["Domestic power grid (PGCIL)", "Delhi Metro (Rewa solar powers Delhi Metro)"],
        "business_size_approx": "₹10,000+ Crores. Rewa Solar Park (750 MW) was world's largest single-site solar park at launch.",
        "major_players": ["REWA Ultra Mega Solar Ltd", "Mahindra Solar", "Greenko Group"],
        "cluster_synergies": "Rewa Solar Project was global benchmark for lowest tariff solar (₹2.97/kWh in 2017). White Tiger country + high solar irradiation. Limestone quarries support adjacent cement industry.",
        "year_of_existence_origin": "2017 (Solar park inaugurated)"
    },
    {
        "id": "cluster_203", "name": "Kalinganagar Steel Cluster",
        "location": {"city": "Kalinganagar", "state": "Odisha", "approx_lat": 21.0000, "approx_lng": 85.8000},
        "category": "Steel & Heavy Industry", "products": ["Flat steel", "Wire rods", "Pellets"],
        "major_trading_partners": ["Global export + domestic infrastructure"],
        "business_size_approx": "₹80,000+ Crores investment zone. Odisha's largest industrial district.",
        "major_players": ["Tata Steel (Kalinganagar — their largest Indian plant)", "JSW Steel", "Visa Steel"],
        "cluster_synergies": "Odisha's rich iron ore and coal proximity. Tata Steel's 8 MTPA Kalinganagar plant is their most modern greenfield. Massive DMIC-equivalent infrastructure investment by Odisha government.",
        "year_of_existence_origin": "2005+ (Land acquisition). Tata Steel: 2016 (first production)."
    },
    {
        "id": "cluster_204", "name": "Paradeep Port & Fertilizer Cluster",
        "location": {"city": "Paradeep", "state": "Odisha", "approx_lat": 20.3130, "approx_lng": 86.6105},
        "category": "Port, Fertilizers & Petrochemicals", "products": ["Urea", "Complex fertilizers", "Petroleum products", "Bulk cargo"],
        "major_trading_partners": ["Middle East (crude)", "Global (fertilizer raw materials)"],
        "business_size_approx": "₹30,000+ Crores. IFFCO Paradeep is India's largest single-stream urea plant.",
        "major_players": ["IFFCO Paradeep", "IOCL Paradeep Refinery", "PPT (Paradeep Port Trust)"],
        "cluster_synergies": "Deep-draft port for VLCC crude tankers. IOCL's 15 MTPA refinery (largest in East India). IFFCO uses refinery by-products for urea. Dense petrochemical value chain in one complex.",
        "year_of_existence_origin": "1966 (Port). 2013 (IOCL refinery). 2015 (IFFCO plant)."
    },
    {
        "id": "cluster_205", "name": "Delhi Printing & Garment Export Cluster",
        "location": {"city": "Delhi (Okhla/Wazirpur/NOIDA)", "state": "Delhi", "approx_lat": 28.5355, "approx_lng": 77.3910},
        "category": "Garments & Printing", "products": ["Ready-made garments (exports)", "Commercial offset printing", "Publishing"],
        "major_trading_partners": ["USA", "EU", "UK", "Middle East"],
        "business_size_approx": "₹20,000+ Crores. Delhi NCR is India's 2nd largest garment export hub.",
        "major_players": ["Orient Craft", "Shahi Exports", "Pearl Global", "Thomson Press"],
        "cluster_synergies": "Okhla industrial estate is India's largest garment export estate. Dense network of master tailors, embroidery and printing ancillaries. Proximity to IGI Airport for quick air cargo.",
        "year_of_existence_origin": "1970s (Okhla DSIDC estate)"
    },
    {
        "id": "cluster_206", "name": "Wazirpur-Naraina Steel & Auto Parts Cluster",
        "location": {"city": "Delhi (Wazirpur/Naraina)", "state": "Delhi", "approx_lat": 28.6869, "approx_lng": 77.1659},
        "category": "Steel Rerolling & Auto Recycling", "products": ["Re-rolled steel (angles/channels)", "Auto spare parts", "Plastic recycling"],
        "major_trading_partners": ["Domestic construction & auto repair market"],
        "business_size_approx": "₹10,000+ Crores. Wazirpur: India's largest steel re-rolling cluster.",
        "major_players": ["Hundreds of small re-rolling mills", "Auto parts traders (Kashmere Gate/Rani Bagh)"],
        "cluster_synergies": "Scrap sourced from Bhalswa and other NCR yards. Naraina auto parts zone is major spare parts distribution hub for Delhi's 12 million vehicles. India's busiest informal recycling ecosystem.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_207", "name": "Mayapuri Scrap & Auto Recycling Cluster",
        "location": {"city": "Delhi (Mayapuri)", "state": "Delhi", "approx_lat": 28.6287, "approx_lng": 77.1122},
        "category": "Scrap Recycling & Auto Parts", "products": ["Second-hand auto parts", "Ferrous/non-ferrous scrap", "Refurbished machinery"],
        "major_trading_partners": ["Domestic auto repair workshops", "Scrap dealers across North India"],
        "business_size_approx": "₹8,000+ Crores. Asia's largest scrap and auto parts market.",
        "major_players": ["Thousands of small traders (no dominant player)"],
        "cluster_synergies": "Mayapuri is the most complex informal industrial ecosystem in India — everything from aircraft parts to vintage car components can be found. Dense buyer-seller matching density unmatched globally.",
        "year_of_existence_origin": "1960s (post-partition industrial settlement)"
    },
    {
        "id": "cluster_208", "name": "Noida-Greater Noida Electronics & IT Cluster",
        "location": {"city": "Noida", "state": "Uttar Pradesh", "approx_lat": 28.5355, "approx_lng": 77.3910},
        "category": "Electronics & IT", "products": ["Mobile phones", "Consumer electronics", "IT services", "BPO"],
        "major_trading_partners": ["Domestic (largest electronics market)", "Global exports"],
        "business_size_approx": "₹1,50,000+ Crores in electronics production. Largest mobile phone manufacturing hub in India.",
        "major_players": ["Samsung India (Noida)", "Oppo/Vivo (Greater Noida)", "HCL Technologies", "Wipro"],
        "cluster_synergies": "NSEZ (Noida Special Economic Zone) exports. Samsung India has world's largest mobile phone factory. Dense electronics component MSME ecosystem. NCR talent pool + infrastructure.",
        "year_of_existence_origin": "1976 (NOIDA established). Electronics boom: 2000s-2010s."
    },
    {
        "id": "cluster_209", "name": "Rohtak-Bahadurgarh Textile & Auto Cluster",
        "location": {"city": "Rohtak", "state": "Haryana", "approx_lat": 28.8955, "approx_lng": 76.6066},
        "category": "Textiles & Auto Components", "products": ["Woolen blankets", "Hosiery", "Auto parts (Hero MotoCorp supplier)"],
        "major_trading_partners": ["Domestic autos (Hero)", "Middle East (textiles)", "Domestic blankets"],
        "business_size_approx": "₹8,000+ Crores combined.",
        "major_players": ["Hero MotoCorp (Dharuhera plant nearby)", "Haryana Woollen Mills", "Local MSMEs"],
        "cluster_synergies": "Proximity to Delhi and Gurugram auto corridor. Woolen goods leverage Punjab-Haryana winters. Bahadurgarh is India's largest leather belt manufacturing cluster.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_210", "name": "Hisar Steel & Agriculture Cluster",
        "location": {"city": "Hisar", "state": "Haryana", "approx_lat": 29.1492, "approx_lng": 75.7217},
        "category": "Steel & Agri-Engineering", "products": ["Steel pipes & tubes", "Agricultural implements", "Cotton"],
        "major_trading_partners": ["Domestic infrastructure (steel pipes)", "Agricultural market"],
        "business_size_approx": "₹15,000 Crores. Steel pipe manufacturing hub.",
        "major_players": ["APL Apollo Tubes (largest steel tube manufacturer)", "JCT Limited", "National Fertilizers"],
        "cluster_synergies": "APL Apollo's Hisar plant is India's largest steel tube facility. Dense local scrap-to-tube value chain. HSIDC industrial estate. Haryana's cotton belt nearby for textile/agri-engineering overlap.",
        "year_of_existence_origin": "1980s (HSIDC)"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
