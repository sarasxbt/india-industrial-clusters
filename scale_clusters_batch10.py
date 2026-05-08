import json

new_clusters = [
    {
        "id": "cluster_241", "name": "Tirunelveli Sugar & Wind Energy Cluster",
        "location": {"city": "Tirunelveli", "state": "Tamil Nadu", "approx_lat": 8.7139, "approx_lng": 77.7567},
        "category": "Agri-Processing & Renewable Energy", "products": ["Sugar", "Ethanol", "Wind power"],
        "major_trading_partners": ["Domestic power grid (wind)", "Domestic sugar market"],
        "business_size_approx": "₹5,000 Crores. Tamil Nadu is India's 2nd largest wind energy state.",
        "major_players": ["NSL Sugars", "Muppandal Wind Farm operators", "Adani Renewables (wind)"],
        "cluster_synergies": "Muppandal (near Nagercoil) has highest wind density in India. Sugar mills leverage river Tamirabarani irrigation. Wind turbine maintenance MSMEs clustered across southern Tamil Nadu.",
        "year_of_existence_origin": "Wind: 1990s. Sugar: 1950s."
    },
    {
        "id": "cluster_242", "name": "Nagercoil Electronics & Motor Cluster",
        "location": {"city": "Nagercoil", "state": "Tamil Nadu", "approx_lat": 8.1780, "approx_lng": 77.4347},
        "category": "Electronics & Engineering", "products": ["Fractional HP motors", "PCB assemblies", "Solar inverters"],
        "major_trading_partners": ["Domestic OEMs", "Middle East"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Syntron India (motors)", "Bosch (units)", "Local electronics MSMEs"],
        "cluster_synergies": "Kanyakumari district's wind power abundance enables low-cost manufacturing energy. Proximity to Kerala's electronics cluster creates cross-border supply chains. Unique cultural bridge between Tamil and Malayalam markets.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_243", "name": "Ariyalur Cement Cluster",
        "location": {"city": "Ariyalur", "state": "Tamil Nadu", "approx_lat": 11.1400, "approx_lng": 79.0800},
        "category": "Cement", "products": ["Portland cement", "Blended cement", "Clinker"],
        "major_trading_partners": ["Domestic South India construction"],
        "business_size_approx": "₹10,000+ Crores. Tamil Nadu's largest cement cluster.",
        "major_players": ["Dalmia Bharat (India cement plant)", "UltraTech (units)", "Chettinad Cement"],
        "cluster_synergies": "Ariyalur limestone formation. Proximity to Trichy for power. Rail connectivity to Chennai Port. Tamil Nadu's massive infrastructure projects driving sustained demand.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_244", "name": "Pollachi Coconut & Agro-Processing Cluster",
        "location": {"city": "Pollachi", "state": "Tamil Nadu", "approx_lat": 10.6590, "approx_lng": 76.9933},
        "category": "Agri-Processing", "products": ["Copra (dried coconut)", "Coconut oil", "Cattle feed", "Banana"],
        "major_trading_partners": ["Domestic (coconut oil)", "Middle East (copra/oil)"],
        "business_size_approx": "₹5,000 Crores. Pollachi is India's largest copra market.",
        "major_players": ["Pollachi APMC", "KLF Nirmal Industries (coconut oil)", "Marico (sourcing)"],
        "cluster_synergies": "Anamalai-Valparai foothills with rich irrigation from Amaravathi river. Dense coconut plantations. Pollachi mandi is the price-discovery center for copra across South India.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_245", "name": "Dindigul Lock & Leather Cluster",
        "location": {"city": "Dindigul", "state": "Tamil Nadu", "approx_lat": 10.3624, "approx_lng": 77.9695},
        "category": "Hardware & Leather", "products": ["Locks (Dindigul Locks)", "Finished leather", "Leather gloves"],
        "major_trading_partners": ["Domestic (locks)", "EU/USA (leather gloves)"],
        "business_size_approx": "₹2,000 Crores.",
        "major_players": ["Ahuja Locks", "GK Locks", "Leather glove export MSMEs (50+ units)"],
        "cluster_synergies": "Dindigul locks are GI-protected for traditional brass lock craftsmanship. Leather gloves cluster grew from Tamil Nadu's overall leather processing strength.",
        "year_of_existence_origin": "Locks: 19th century. Leather: 1970s."
    },
    {
        "id": "cluster_246", "name": "Perambalur SIPCOT Engineering Cluster",
        "location": {"city": "Perambalur", "state": "Tamil Nadu", "approx_lat": 11.2322, "approx_lng": 78.8774},
        "category": "Engineering & Chemicals", "products": ["Steel fabrication", "Chemical processing", "Cement"],
        "major_trading_partners": ["Domestic industrial buyers"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["SIPCOT estate tenants", "Ramco Cement (plant)"],
        "cluster_synergies": "SIPCOT Perambalur established to decentralize Chennai's industrial pressure. Proximity to Trichy engineering cluster creates talent spillover.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_247", "name": "Pondicherry Pharma & Apparel Cluster",
        "location": {"city": "Pondicherry (Puducherry)", "state": "Puducherry", "approx_lat": 11.9416, "approx_lng": 79.8083},
        "category": "Pharmaceuticals & Garments", "products": ["Pharma APIs", "Ready-made garments", "Handicrafts"],
        "major_trading_partners": ["Global pharma (USA, EU)", "France (garments/heritage)"],
        "business_size_approx": "₹5,000+ Crores combined.",
        "major_players": ["Fourrts India Laboratories", "TTK Pharma units", "Auro Design Studio (Auroville)"],
        "cluster_synergies": "Former French territory brings European commercial ties. Auroville's international community drives premium handicraft and design export. SIPCOT Cuddalore (nearby) pharma supply chain.",
        "year_of_existence_origin": "1960s (Post-French transfer)"
    },
    {
        "id": "cluster_248", "name": "Vellore-Ranipet Leather Mega Cluster",
        "location": {"city": "Ranipet", "state": "Tamil Nadu", "approx_lat": 12.9261, "approx_lng": 79.3320},
        "category": "Leather & Tanning", "products": ["Chrome-tanned leather", "Vegetable-tanned leather", "Shoe uppers"],
        "major_trading_partners": ["Italy", "Germany", "USA", "UK (luxury brands)"],
        "business_size_approx": "₹20,000+ Crores. Ranipet-Ambur-Vellore form India's leather export powerhouse.",
        "major_players": ["Tannery industry giants (Farida, KH Exports, Florence Shoe, Super Tannery)"],
        "cluster_synergies": "Palar river valley historically the tanning district. Zero Liquid Discharge (ZLD) mandate compliance makes Indian leather internationally compliant. Dedicated leather technology institute (CLRI Chennai provides testing).",
        "year_of_existence_origin": "Late 19th century"
    },
    {
        "id": "cluster_249", "name": "Tiruvallur Auto Components Cluster (Chennai North)",
        "location": {"city": "Tiruvallur", "state": "Tamil Nadu", "approx_lat": 13.1431, "approx_lng": 79.9101},
        "category": "Automotive Components", "products": ["Engine components", "Transmission parts", "Two-wheeler ancillaries"],
        "major_trading_partners": ["Domestic OEMs (Hyundai, Ford, TVS)", "Germany, Japan"],
        "business_size_approx": "₹25,000 Crores. Chennai is 'Detroit of South India'.",
        "major_players": ["Hyundai Motor India (Sriperumbudur)", "TVS Motor ancillaries", "Saint-Gobain India"],
        "cluster_synergies": "SIPCOT Sriperumbudur hosts Hyundai's largest plant outside Korea. Dense Tier 1/2 Korean and Japanese auto ancillary ecosystem. Chennai Port exports (3rd largest auto export port in India).",
        "year_of_existence_origin": "1996 (Hyundai India established)"
    },
    {
        "id": "cluster_250", "name": "Virudhunagar Fireworks Satellite Cluster",
        "location": {"city": "Virudhunagar", "state": "Tamil Nadu", "approx_lat": 9.5850, "approx_lng": 77.9622},
        "category": "Chemicals & Pyrotechnics", "products": ["Fireworks", "Crackers", "Safety matches"],
        "major_trading_partners": ["Domestic (Diwali demand)", "Middle East", "Southeast Asia"],
        "business_size_approx": "₹3,000 Crores. Satellite cluster of Sivakasi (30km away).",
        "major_players": ["Standard Fireworks", "Sri Kaliswari Fireworks", "NAMO Fireworks"],
        "cluster_synergies": "Overlaps with Sivakasi ecosystem. Dry climate critical for chemical handling. Trained workforce from adjacent cluster. Road connectivity to Madurai port for exports.",
        "year_of_existence_origin": "1950s (Sivakasi ecosystem expansion)"
    },
    {
        "id": "cluster_251", "name": "Kozhikode Timber & Spice Cluster",
        "location": {"city": "Kozhikode (Calicut)", "state": "Kerala", "approx_lat": 11.2588, "approx_lng": 75.7804},
        "category": "Timber & Spice Trade", "products": ["Teak & plywood", "Black pepper", "Ginger", "Cardamom"],
        "major_trading_partners": ["Middle East", "Europe", "USA"],
        "business_size_approx": "₹5,000 Crores. Kozhikode was India's medieval spice capital.",
        "major_players": ["Persis Group (timber)", "Malabar Gold & Diamonds (HQ)", "ITC & Olam spice sourcing"],
        "cluster_synergies": "Vasco da Gama's landing point (1498) established it as global spice trade hub. Still a major black pepper and ginger trading centre. Teak wood from Nilambur Forest Division.",
        "year_of_existence_origin": "Medieval era (Zamorin kingdom)"
    },
    {
        "id": "cluster_252", "name": "Palakkad Rice Milling & Engineering Cluster",
        "location": {"city": "Palakkad", "state": "Kerala", "approx_lat": 10.7867, "approx_lng": 76.6548},
        "category": "Agri-Processing & Engineering", "products": ["Rice (Matta, Rosematta)", "Jaggery", "Agri machinery"],
        "major_trading_partners": ["Domestic Kerala market", "Middle East NRI"],
        "business_size_approx": "₹3,000+ Crores.",
        "major_players": ["Kerala State Civil Supplies Corporation (for rice)", "Local rice mills"],
        "cluster_synergies": "Palakkad Gap — the only natural break in Western Ghats — enables wind-irrigated paddy. 'Palakkad Matta' rice is GI-protected premium variety. KSIDC industrial estate for engineering.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_253", "name": "Ernakulam Trade & Marine Cluster",
        "location": {"city": "Kochi (Ernakulam)", "state": "Kerala", "approx_lat": 9.9312, "approx_lng": 76.2673},
        "category": "Port, Logistics & Marine", "products": ["Container handling", "Spice exports", "Seafood exports", "Ship repair"],
        "major_trading_partners": ["Middle East", "Europe", "Southeast Asia"],
        "business_size_approx": "₹40,000+ Crores port economy. Kochi Port is Kerala's economic gateway.",
        "major_players": ["Cochin Port Trust (Union)", "DP World Kochi", "Cochin Shipyard", "CSEZ (Cochin SEZ)"],
        "cluster_synergies": "Natural harbor. Cochin Shipyard builds naval vessels and LNG carriers. Spice Board India HQ in Kochi. Largest spice export handling port in South Asia.",
        "year_of_existence_origin": "14th Century (Portuguese). Modern port: 1936."
    },
    {
        "id": "cluster_254", "name": "Thiruvananthapuram IT & Aerospace Cluster",
        "location": {"city": "Thiruvananthapuram", "state": "Kerala", "approx_lat": 8.5241, "approx_lng": 76.9366},
        "category": "IT/ITES & Space", "products": ["IT services", "Satellite systems", "Space launch vehicles"],
        "major_trading_partners": ["Global (ISRO satellites)", "USA/Europe (IT)"],
        "business_size_approx": "₹20,000+ Crores IT exports. ISRO's marquee launch facilities.",
        "major_players": ["ISRO/VSSC (Vikram Sarabhai Space Centre)", "Technopark (IT park)", "Infosys BPO", "UST Global"],
        "cluster_synergies": "VSSC designs all ISRO launch vehicles. Technopark (oldest IT park in India) leverages Kerala's high literacy rate. India's first IT park model. ISRO anchor spurred 100+ aerospace startups.",
        "year_of_existence_origin": "1970 (VSSC). 1990 (Technopark)."
    },
    {
        "id": "cluster_255", "name": "Mangalore Port & Chemicals Cluster",
        "location": {"city": "Mangalore (Mangaluru)", "state": "Karnataka", "approx_lat": 12.9141, "approx_lng": 74.8560},
        "category": "Petrochemicals & Port", "products": ["Petroleum products", "Fertilizers", "Chemicals", "Cashew export"],
        "major_trading_partners": ["Middle East (crude)", "Global (chemicals)", "Southeast Asia (cashew)"],
        "business_size_approx": "₹50,000 Crores. MRPL (Mangalore Refinery) is a major facility.",
        "major_players": ["MRPL (Mangalore Refinery)", "ONGC (parent)", "MCF (Mangalore Chemicals & Fertilizers)", "Karnataka Cashew Association"],
        "cluster_synergies": "New Mangalore Port is West India's deepest natural harbor for petroleum tankers. MRPL 15 MTPA refinery. MCF fertilizer uses refinery gas. Karnataka's largest cashew processing zone.",
        "year_of_existence_origin": "1974 (MRPL). Port: 1974."
    },
    {
        "id": "cluster_256", "name": "Davangere Textiles & Oil Mill Cluster",
        "location": {"city": "Davangere", "state": "Karnataka", "approx_lat": 14.4644, "approx_lng": 75.9218},
        "category": "Textiles & Agri-Processing", "products": ["Cotton textiles", "Sunflower oil", "Dairy products"],
        "major_trading_partners": ["Domestic (cotton textiles)", "Domestic (edible oil)"],
        "business_size_approx": "₹4,000 Crores combined.",
        "major_players": ["KS Lal & Company", "Sunflower oil MSMEs", "Karnataka Milk Federation (KMF)"],
        "cluster_synergies": "Geographic center of Karnataka serves as agricultural processing hub. Karnataka's 'Manchester of North Karnataka' for textiles. Benne Dose (butter dosa) — a unique food innovation.",
        "year_of_existence_origin": "1960s (KIADB estates)"
    },
    {
        "id": "cluster_257", "name": "Tumkur Silk & Light Engineering Cluster",
        "location": {"city": "Tumkur", "state": "Karnataka", "approx_lat": 13.3379, "approx_lng": 77.1173},
        "category": "Silk & Engineering", "products": ["Raw silk", "Silk yarn", "Engineering parts", "Coconut products"],
        "major_trading_partners": ["Domestic (silk mills)", "Middle East (coconut)"],
        "business_size_approx": "₹5,000 Crores combined.",
        "major_players": ["Central Silk Board (plant)", "Karnataka Silk Industries Corp", "KIADB estate MSMEs"],
        "cluster_synergies": "Second largest mulberry silk producing district. 'Coconut City' — Tumkur district has 40 million coconut trees. KIADB estates attract engineering component MSMEs from Bengaluru spillover (70km).",
        "year_of_existence_origin": "Pre-independence (silk). Engineering: 1980s."
    },
    {
        "id": "cluster_258", "name": "Hassan Coffee & Sericulture Cluster",
        "location": {"city": "Hassan", "state": "Karnataka", "approx_lat": 13.0068, "approx_lng": 76.1004},
        "category": "Agri-Processing", "products": ["Arabica coffee", "Raw silk", "Areca nuts"],
        "major_trading_partners": ["Italy", "Germany", "Japan (coffee)", "China (raw silk)"],
        "business_size_approx": "₹3,000 Crores. Karnataka produces 70% of India's coffee.",
        "major_players": ["Coffee Board India", "Tata Coffee (Consolidated Coffee)", "Amalgamated Bean Coffee"],
        "cluster_synergies": "Western Ghats altitude and monsoon shadow creates coffee microclimate. Silk industry complements with mulberry cultivation. Chikkamagaluru-Hassan-Kodagu coffee belt.",
        "year_of_existence_origin": "17th Century (Introduced by Baba Budan Giri from Yemen)"
    },
    {
        "id": "cluster_259", "name": "Udupi Hotel & Hospitality Industry Cluster",
        "location": {"city": "Udupi", "state": "Karnataka", "approx_lat": 13.3409, "approx_lng": 74.7421},
        "category": "Food Service & Hospitality", "products": ["Udupi cuisine restaurants", "Hotel services", "Temple economy"],
        "major_trading_partners": ["Domestic (pan-India restaurant empire)", "NRI diaspora"],
        "business_size_approx": "₹10,000+ Crores. Udupi Brahmin hotel owners run 5,000+ restaurants across India and globally.",
        "cluster_synergies": "Krishna Math temple drives religious tourism. Udupi's Brahmin community (Shivalli Brahmins) historically migrated to cities and started hotels — creating India's first 'branded' restaurant chain concept.",
        "year_of_existence_origin": "13th Century (Krishna Math). Restaurant spread: 1930s.",
        "major_players": ["MTR Foods (origin Udupi)", "Woodlands Hotels (chain)", "Various family-owned diaspora chains"]
    },
    {
        "id": "cluster_260", "name": "Belgaum-Belagavi Sugar & Engineering Cluster",
        "location": {"city": "Belagavi (Belgaum)", "state": "Karnataka", "approx_lat": 15.8497, "approx_lng": 74.4977},
        "category": "Sugar & Engineering", "products": ["Sugar", "Ethanol", "Forgings", "Auto parts"],
        "major_trading_partners": ["Domestic (sugar & auto)"],
        "business_size_approx": "₹8,000 Crores combined.",
        "major_players": ["Renuka Sugars (HQ)", "Ugar Sugar Works", "Karnataka Forge"],
        "cluster_synergies": "Maharashtra-Karnataka border zone has highest sugarcane density. Belagavi is gateway to Goa and Maharashtra, strategic logistics location. Renuka Sugar is India's 2nd largest sugar company.",
        "year_of_existence_origin": "1940s (sugar). Engineering: 1970s."
    },
    {
        "id": "cluster_261", "name": "Nagaland Bamboo & Naga Craft Cluster",
        "location": {"city": "Kohima/Dimapur", "state": "Nagaland", "approx_lat": 25.6666, "approx_lng": 94.1667},
        "category": "Bamboo Products & Handicrafts", "products": ["Bamboo furniture", "Naga tribal jewellery", "Handwoven shawls"],
        "major_trading_partners": ["Domestic collectors", "Southeast Asia", "Europe (ethnic art)"],
        "business_size_approx": "₹500 Crores. Growing with ASEAN border trade.",
        "major_players": ["Nagaland Handloom & Handicrafts Development Corporation", "Individual tribal artisans"],
        "cluster_synergies": "Nagaland's Angami, Ao, Lotha tribes have distinct craft identities. Hornbill Festival (annual) creates craft sales surge. Moreh-Myanmar border trade potential growing.",
        "year_of_existence_origin": "Ancient tribal traditions. Commercialized post-2000."
    },
    {
        "id": "cluster_262", "name": "Tripura Bamboo & Rubber Cluster",
        "location": {"city": "Agartala", "state": "Tripura", "approx_lat": 23.8315, "approx_lng": 91.2868},
        "category": "Bamboo & Natural Rubber", "products": ["Bamboo boards", "Bamboo composite products", "Natural rubber", "Agarbatti sticks"],
        "major_trading_partners": ["Bangladesh (border trade)", "Domestic"],
        "business_size_approx": "₹2,000 Crores. 2nd largest natural rubber state in India.",
        "major_players": ["Tripura Tribal Areas Autonomous District Council", "National Bamboo Mission MSMEs"],
        "cluster_synergies": "Dense bamboo forests (Muli & Barak varieties). Bangladesh border (Akhaura-Agartala crossing) opens $15B+ Bangladesh market. India's only pre-border rail-connected industrial estate at Agartala.",
        "year_of_existence_origin": "1970s (rubber plantations). Bamboo: 2010s."
    },
    {
        "id": "cluster_263", "name": "Meghalaya Coal, Lime & Organic Farming Cluster",
        "location": {"city": "Shillong/Jowai", "state": "Meghalaya", "approx_lat": 25.5788, "approx_lng": 91.8933},
        "category": "Mining & Agri", "products": ["Coal (rathole mining — historically)", "Limestone", "Organic vegetables", "Khasi mandarin"],
        "major_trading_partners": ["Bangladesh (coal/lime historically)", "Domestic"],
        "business_size_approx": "₹3,000 Crores. Post-NGT coal ban shifting to organics.",
        "major_players": ["Meghalaya Coal Miners Association (legacy)", "State-supported organic FPOs"],
        "cluster_synergies": "Jaintia Hills limestone = major cement/lime production. Rathole coal (now banned per NGT) historically huge. Shift to organic farming and eco-tourism post-ban.",
        "year_of_existence_origin": "Pre-independence (limestone). Coal industrialized: 1970s."
    },
    {
        "id": "cluster_264", "name": "Arunachal Pradesh Kiwi & Handicraft Cluster",
        "location": {"city": "Itanagar/Ziro", "state": "Arunachal Pradesh", "approx_lat": 27.0844, "approx_lng": 93.6053},
        "category": "Horticulture & Handicrafts", "products": ["Kiwi fruit", "Apples", "Woven cane crafts", "Traditional textiles"],
        "major_trading_partners": ["Domestic (North and East India)"],
        "business_size_approx": "₹500 Crores. Rapidly growing organic horticulture state.",
        "major_players": ["APEDA-registered exporters", "Arunachal Tribal Cooperative"],
        "cluster_synergies": "High altitude Himalayan zone with diverse microclimate supporting premium temperate fruits. Adi, Apatani, Monpa tribal textiles have unique global appeal. Ziro valley (UNESCO world heritage nominee) eco-tourism.",
        "year_of_existence_origin": "Horticulture commercialized: 1990s."
    },
    {
        "id": "cluster_265", "name": "Mizoram Bamboo & Handloom Cluster",
        "location": {"city": "Aizawl", "state": "Mizoram", "approx_lat": 23.7271, "approx_lng": 92.7176},
        "category": "Bamboo & Handlooms", "products": ["Bamboo composites", "Mizo handwoven puanchei fabrics", "Ginger & turmeric"],
        "major_trading_partners": ["Myanmar (border trade)", "Bangladesh", "Domestic"],
        "business_size_approx": "₹1,000 Crores.",
        "major_players": ["Mizoram Bamboo Mission", "Handloom & Handicraft Department Mizoram"],
        "cluster_synergies": "80% forest cover = bamboo abundance. Mizoram government's Bamboo Industrial Park at Serchhip creates furniture/board manufacturing. Ginger and turmeric premium organic exports emerging.",
        "year_of_existence_origin": "2015+ (Bamboo Industrial Park)"
    },
    {
        "id": "cluster_266", "name": "Ooty Tea & Tourism Cluster",
        "location": {"city": "Ooty (Udhagamandalam)", "state": "Tamil Nadu", "approx_lat": 11.4102, "approx_lng": 76.6950},
        "category": "Tea & Tourism", "products": ["Nilgiri orthodox tea", "Blue Mountain tourism", "Eucalyptus oil"],
        "major_trading_partners": ["Russia", "UAE", "UK (tea)", "Global tourists (tourism)"],
        "business_size_approx": "₹3,000 Crores. Nilgiri tea unique for its blue-green frost character.",
        "major_players": ["Tata Tea (units)", "Chamraj Tea Estate", "Glendale Tea", "Tamil Nadu Tourism Board"],
        "cluster_synergies": "UNESCO's Nilgiri Biosphere Reserve. Nilgiri Tea's unique climatic CTC characteristics. Toy Train (UNESCO heritage) drives niche tourism. Annual Flower Show and tea auction attract global buyers.",
        "year_of_existence_origin": "1830s (British hill station & tea)"
    },
    {
        "id": "cluster_267", "name": "Bhilai-Durg Engineering Ancillary Cluster",
        "location": {"city": "Durg", "state": "Chhattisgarh", "approx_lat": 21.1904, "approx_lng": 81.2849},
        "category": "Engineering Ancillaries", "products": ["Steel castings", "Conveyor parts", "Refractory bricks", "Industrial valves"],
        "major_trading_partners": ["BSP (captive)", "Domestic heavy industry"],
        "business_size_approx": "₹8,000+ Crores. India's densest PSU-ancillary industrial township.",
        "major_players": ["Hundreds of BSP-dependent MSMEs (registered vendor base ~800+)"],
        "cluster_synergies": "BHILAI-DURG twin-city industrial ecosystem. BSP created a 'township socialism' model where 800+ local MSMEs exclusively supply BSP. Refractory brick units use local fireclay.",
        "year_of_existence_origin": "1960s (post-BSP establishment)"
    },
    {
        "id": "cluster_268", "name": "Jharsuguda Aluminum & Power Cluster",
        "location": {"city": "Jharsuguda", "state": "Odisha", "approx_lat": 21.8543, "approx_lng": 84.0064},
        "category": "Aluminum & Energy", "products": ["Primary aluminum", "Alumina", "Thermal power"],
        "major_trading_partners": ["Global aluminum markets (Vedanta)"],
        "business_size_approx": "₹30,000+ Crores. Vedanta Jharsuguda = India's largest aluminum smelter.",
        "major_players": ["Vedanta Aluminium (Jharsuguda)", "Hindalco (BALCO nearby)", "NTPC Lara"],
        "cluster_synergies": "Odisha's bauxite belt (Panchpatmali) feeds Lanjigarh refinery. Vedanta's Jharsuguda smelter (1.75 MTPA) uses 4 captive coal-power plants. India's largest private employer in Odisha.",
        "year_of_existence_origin": "2005 (Vedanta Sterlite)"
    },
    {
        "id": "cluster_269", "name": "Dhenkanal Paper & Engineering Cluster",
        "location": {"city": "Dhenkanal", "state": "Odisha", "approx_lat": 20.6497, "approx_lng": 85.5975},
        "category": "Paper & Engineering", "products": ["Paper", "Steel castings", "Agricultural machinery"],
        "major_trading_partners": ["Domestic paper market", "Domestic agriculture"],
        "business_size_approx": "₹2,000 Crores.",
        "major_players": ["Ballarpur Industries (Sundergarh/Dhenkanal region)", "NALCO downstream units"],
        "cluster_synergies": "Himalayan bamboo and local bamboo supply. River Brahmani provides process water. NALCO Damanjodi pipeline creates industrial synergy.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_270", "name": "Puri Tourism & Appliqué Craft Cluster",
        "location": {"city": "Puri", "state": "Odisha", "approx_lat": 19.8135, "approx_lng": 85.8312},
        "category": "Tourism & Handicrafts", "products": ["Jagannath patta paintings", "Appliqué work (chandua)", "Stone carvings"],
        "major_trading_partners": ["Domestic pilgrims", "USA/Europe (art collectors)", "Japan (Buddhist pilgrims)"],
        "business_size_approx": "₹5,000+ Crores tourism economy. Jagannath Rath Yatra brings 1M+ pilgrims.",
        "major_players": ["Odisha Tourism Development Corporation", "Local chitrakars and artisan families"],
        "cluster_synergies": "Jagannath Temple (one of India's richest) anchors an entire pilgrimage economy. Raghurajpur heritage craft village (1km from Puri) produces Pattachitra, Tussar painting, palm-leaf engraving.",
        "year_of_existence_origin": "12th Century (King Anantavarman Chodaganga built temple)"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
