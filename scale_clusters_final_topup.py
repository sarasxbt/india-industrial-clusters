import json

# Final top-up batch: 40 clusters to reach ~465 (buffer over 450 to account for any dedup)
new_clusters = [
    # --- Bihar (underrepresented) ---
    {
        "id": "topup_001", "name": "Bhagalpur Silk Cluster",
        "location": {"city": "Bhagalpur", "state": "Bihar", "approx_lat": 25.2425, "approx_lng": 86.9842},
        "category": "Handloom Silk", "products": ["Tussar silk sarees", "Silk stoles", "Bhagalpuri silk fabrics"],
        "major_trading_partners": ["Domestic", "USA/NRI diaspora", "China"],
        "business_size_approx": "₹1,500+ Crores. Bhagalpur 'Silk City' is globally renowned for Tussar.",
        "major_players": ["Bihar State Silk Development Corporation", "Individual master weavers (Ansari community)"],
        "cluster_synergies": "Unique wild Tussar (Vanya) silk sourced from forests of Jharkhand. GI-tagged Bhagalpuri silk cannot be replicated elsewhere.",
        "year_of_existence_origin": "3rd Century BC (Mentioned in ancient texts). Commercial scale since 18th century."
    },
    {
        "id": "topup_002", "name": "Darbhanga Maithili Painting & Madhubani Art Cluster",
        "location": {"city": "Darbhanga", "state": "Bihar", "approx_lat": 26.1542, "approx_lng": 85.8918},
        "category": "Handicrafts & Visual Arts", "products": ["Madhubani paintings", "Mithila art on paper/fabric", "Handmade paper products"],
        "major_trading_partners": ["USA", "Europe", "Japan"],
        "business_size_approx": "₹500 Crores. UNESCO-recognized GI-tagged art form.",
        "major_players": ["Mithila Art Institute", "Bihar State Handicrafts Corporation"],
        "cluster_synergies": "Entire village economy around Madhubani town organized into art cooperatives. Women-led cottage industry.",
        "year_of_existence_origin": "Ancient (Ramayana era, revived commercially 1960s)"
    },
    {
        "id": "topup_003", "name": "Hajipur FMCG & Food Processing Cluster",
        "location": {"city": "Hajipur", "state": "Bihar", "approx_lat": 25.6860, "approx_lng": 85.2096},
        "category": "FMCG & Food Processing", "products": ["Biscuits", "Confectionery", "Soft drinks", "Ready-to-eat foods"],
        "major_trading_partners": ["Domestic (Bihar, Jharkhand, UP markets)"],
        "business_size_approx": "₹3,000 Crores. Part of Vaishali APMC zone.",
        "major_players": ["Parle Products (plant)", "Britannia (warehouse hub)", "Amul (distribution)"],
        "cluster_synergies": "Strategic positioning near Gandhi Setu over Ganga; connects both banks of Bihar. National Highway 19 and 22 junction advantage.",
        "year_of_existence_origin": "1980s (EPIP Zone development)"
    },
    # --- Rajasthan (additional) ---
    {
        "id": "topup_004", "name": "Ajmer Dargah Economy & Textiles Cluster",
        "location": {"city": "Ajmer", "state": "Rajasthan", "approx_lat": 26.4499, "approx_lng": 74.6399},
        "category": "Religious Economy & Textiles", "products": ["Chaddar (offering cloth)", "Religious artifacts", "Ajrak block prints", "Gems"],
        "major_trading_partners": ["Domestic pilgrim economy", "Middle East"],
        "business_size_approx": "₹2,500 Crores pilgrimage economy. 3 million+ pilgrims annually.",
        "major_players": ["Dargah Committee Ajmer", "Local bazaar merchants", "Block-print fabric cooperatives"],
        "cluster_synergies": "Religious pilgrimage creates captive year-round demand for gifting, offerings, and hospitality goods. Pushkar fair connected.",
        "year_of_existence_origin": "12th Century (Data Ganj Baksh Dargah established)"
    },
    {
        "id": "topup_005", "name": "Barmer Block Print & Camel Leather Cluster",
        "location": {"city": "Barmer", "state": "Rajasthan", "approx_lat": 25.7463, "approx_lng": 71.3939},
        "category": "Handicrafts & Textiles", "products": ["Ajrakh block-print fabrics", "Camel leather goods", "Embroidered textiles"],
        "major_trading_partners": ["USA", "Europe", "Japan (craft buyers)"],
        "business_size_approx": "₹800 Crores. GI-protected Ajrakh craft.",
        "major_players": ["Ajrakh Print Cooperatives", "Sufiyan Khatri family (Master Craftsmen)"],
        "cluster_synergies": "Desert eco-system provides unique mineral water for specific resist-dyeing chemistry (cannot replicate). Khatri community's 500-year tradition.",
        "year_of_existence_origin": "16th Century"
    },
    # --- Chhattisgarh (additional) ---
    {
        "id": "topup_006", "name": "Bastar Tribal Crafts & Iron Cluster",
        "location": {"city": "Jagdalpur", "state": "Chhattisgarh", "approx_lat": 19.0753, "approx_lng": 82.0295},
        "category": "Tribal Handicrafts & Iron", "products": ["Dhokra metal casting", "Godna art tribal crafts", "Terracotta"],
        "major_trading_partners": ["Domestic (craft fairs)", "USA/Europe (tribal art niche)"],
        "business_size_approx": "₹300 Crores. SFURTI-supported tribal cluster.",
        "major_players": ["Bastar Tribal Art cooperatives", "TRIFED (Tribal cooperative network)"],
        "cluster_synergies": "Rich iron ore of Bastar feeds into traditional Dhokra (lost-wax casting). Unique tribal design vocabulary globally sought.",
        "year_of_existence_origin": "Ancient (Harappan period techniques). Revived commercially 1980s."
    },
    # --- Jharkhand (additional) ---
    {
        "id": "topup_007", "name": "Jamshedpur Steel & Auto Components Cluster",
        "location": {"city": "Jamshedpur", "state": "Jharkhand", "approx_lat": 22.8046, "approx_lng": 86.2029},
        "category": "Steel & Automotive", "products": ["Flat steel", "Auto sheets", "Tubes", "Wires"],
        "major_trading_partners": ["Global (via Tata Steel exports)", "Domestic auto OEMs"],
        "business_size_approx": "₹80,000+ Crores. India's steel capital.",
        "major_players": ["Tata Steel", "Tata Motors (CV Plant)", "Bosch", "Timken", "Usha Martin"],
        "cluster_synergies": "Planned 'company town' model by Tata. 100+ downstream and ancillary units grew organically around Tata Steel's captive demand for precision parts.",
        "year_of_existence_origin": "1907 (Tata Steel established by Jamsetji Tata)"
    },
    {
        "id": "topup_008", "name": "Dhanbad Coal & Mining Equipment Cluster",
        "location": {"city": "Dhanbad", "state": "Jharkhand", "approx_lat": 23.7957, "approx_lng": 86.4304},
        "category": "Mining & Heavy Engineering", "products": ["Coal mining equipment", "Explosives", "Safety gear", "Mining instrumentation"],
        "major_trading_partners": ["Domestic coal sector", "Southeast Asian miners"],
        "business_size_approx": "₹10,000+ Crores coal output zone, massive equipment MSME cluster.",
        "major_players": ["BCCL (Bharat Coking Coal Ltd)", "ECL", "ISM Dhanbad (now IIT)"],
        "cluster_synergies": "ISM/IIT (Dhanbad) as a world-class mining technology institute creates a research-industry nexus unique in Asia.",
        "year_of_existence_origin": "1860s (Coal mining under British East India Company)"
    },
    # --- Himachal Pradesh (additional) ---
    {
        "id": "topup_009", "name": "Kullu-Manali Woollen Shawl Cluster",
        "location": {"city": "Kullu", "state": "Himachal Pradesh", "approx_lat": 31.9592, "approx_lng": 77.1089},
        "category": "Textiles & Tourism", "products": ["Kullu shawls (Pattu)", "Woollen caps", "Woollen jackets"],
        "major_trading_partners": ["Domestic (Tourist purchases)", "Middle East", "Europe (fair-trade niche)"],
        "business_size_approx": "₹800 Crores. GI-tagged Kullu Shawl.",
        "major_players": ["Kullu Shawl Weavers Cooperative", "Independent Pahadi looms"],
        "cluster_synergies": "High-altitude wool from local Changthangi sheep. Tourism acts as direct retail channel — eliminating intermediaries.",
        "year_of_existence_origin": "17th Century (Patronized by Raja of Kullu)"
    },
    {
        "id": "topup_010", "name": "Solan Mushroom & Horticulture Cluster",
        "location": {"city": "Solan", "state": "Himachal Pradesh", "approx_lat": 30.9045, "approx_lng": 77.0967},
        "category": "Agri-Processing & Horticulture", "products": ["Mushrooms (button, oyster)", "Tomatoes", "Apple derivates"],
        "major_trading_partners": ["Domestic (Delhi NCR)", "Middle East (apple products)"],
        "business_size_approx": "₹2,000 Crores. Solan is the 'Mushroom City of India'.",
        "major_players": ["HPMC (HP Horticultural Produce Marketing)", "Spawn Labs of HPKV"],
        "cluster_synergies": "CSKHPKV (Agricultural University) provides spawn and technical support. Cool climate enables year-round cultivation unlike plains.",
        "year_of_existence_origin": "1960s"
    },
    # --- Uttarakhand (additional) ---
    {
        "id": "topup_011", "name": "Haridwar Pharma & FMCG Cluster",
        "location": {"city": "Haridwar", "state": "Uttarakhand", "approx_lat": 29.9457, "approx_lng": 78.1642},
        "category": "Pharmaceuticals & FMCG", "products": ["Ayurvedic medicines", "Health supplements", "FMCG consumer goods"],
        "major_trading_partners": ["Domestic", "Middle East", "Europe (Ayurvedic exports)"],
        "business_size_approx": "₹20,000+ Crores. Patanjali alone ₹10,000+ Cr.",
        "major_players": ["Patanjali Ayurved", "Haridwar IDA units (Dabur, GSK Consumer)"],
        "cluster_synergies": "Religious sanctity of Haridwar creates brand value for Ayurvedic/natural products. Uttarakhand state incentives drew pharma FDI post-2003.",
        "year_of_existence_origin": "2003 (Industrial policy incentive era)"
    },
    {
        "id": "topup_012", "name": "Roorkee Engineering & Research Cluster",
        "location": {"city": "Roorkee", "state": "Uttarakhand", "approx_lat": 29.8543, "approx_lng": 77.8880},
        "category": "Engineering & Research", "products": ["Scientific instruments", "Civil engineering services", "Research outputs"],
        "major_trading_partners": ["Domestic PSUs & Infrastructure"],
        "business_size_approx": "₹3,000 Crores local economy. IIT Roorkee is anchor institution.",
        "major_players": ["IIT Roorkee (technology transfer)", "CBRI (Building Materials Research)", "RITES Ltd"],
        "cluster_synergies": "Asia's oldest engineering institution (1847) creates a rare institutional knowledge cluster driving infrastructure, water engineering and seismic research.",
        "year_of_existence_origin": "1847"
    },
    # --- Punjab (additional) ---
    {
        "id": "topup_013", "name": "Kapurthala Rail Coach Factory Cluster",
        "location": {"city": "Kapurthala", "state": "Punjab", "approx_lat": 31.3836, "approx_lng": 75.3781},
        "category": "Railway Equipment", "products": ["Rail coaches", "Metro rail cars", "Tilting trains"],
        "major_trading_partners": ["Indian Railways (domestic)", "Export to Southeast Asian Railways"],
        "business_size_approx": "₹5,000 Crores annual output. Rail Coach Factory (RCF) exports coaches globally.",
        "major_players": ["Rail Coach Factory (RCF) Kapurthala (Ministry of Railways)"],
        "cluster_synergies": "Self-contained rail production ecosystem: fabrication, interiors, electrical fittings, testing all within one sprawling 1300-acre campus.",
        "year_of_existence_origin": "1986"
    },
    # --- Haryana (additional) ---
    {
        "id": "topup_014", "name": "Rohtak Textile & Auto Cluster",
        "location": {"city": "Rohtak", "state": "Haryana", "approx_lat": 28.8955, "approx_lng": 76.6066},
        "category": "Textiles & Automotive", "products": ["Denim fabric", "Grey cotton fabric", "Two-wheeler components"],
        "major_trading_partners": ["Domestic (garment manufacturers)", "Middle East"],
        "business_size_approx": "₹4,000 Crores. Major denim/cotton weaving cluster.",
        "major_players": ["Nandan Denim (supply base)", "Various powerloom MSMEs"],
        "cluster_synergies": "Strategic location between Bhiwandi (textile) and Ludhiana (auto) gives it dual-sector supply advantages.",
        "year_of_existence_origin": "1980s"
    },
    {
        "id": "topup_015", "name": "Karnal Dairy & Agri-Research Cluster",
        "location": {"city": "Karnal", "state": "Haryana", "approx_lat": 29.6857, "approx_lng": 76.9905},
        "category": "Dairy & Agri-Research", "products": ["Milk", "Cheese", "Butter", "Dairy research outputs"],
        "major_trading_partners": ["Domestic", "Middle East (processed dairy)"],
        "business_size_approx": "₹5,000 Crores. NDRI (National Dairy Research Institute) headquartered here.",
        "major_players": ["NDRI", "NESTLE India (large plant)", "Mother Dairy"],
        "cluster_synergies": "NDRI acts as perpetual R&D engine for India's dairy sector. Heavy private investment owing to Haryana's milk output and NDRI's credibility.",
        "year_of_existence_origin": "1955 (NDRI establishment)"
    },
    # --- Uttar Pradesh (additional) ---
    {
        "id": "topup_016", "name": "Meerut Sports Goods Cluster",
        "location": {"city": "Meerut", "state": "Uttar Pradesh", "approx_lat": 28.9845, "approx_lng": 77.7064},
        "category": "Sports Goods", "products": ["Cricket bats", "Protective gear (pads, gloves)", "Boxing bags", "Carrom boards"],
        "major_trading_partners": ["UK", "Australia", "Caribbean", "UAE"],
        "business_size_approx": "₹2,000 Crores. Along with Jalandhar, India's top 2 sports goods hubs.",
        "major_players": ["SS (Sareen Sports)", "GM (Gunn & Moore India)", "SG (Sanspareils Greenlands)"],
        "cluster_synergies": "Kashmir willow and English willow bat crafting. Dense cluster of bat makers, glove stitchers, and pad makers in the same bazaars.",
        "year_of_existence_origin": "1920s"
    },
    {
        "id": "topup_017", "name": "Lucknow Chikankari Cluster",
        "location": {"city": "Lucknow", "state": "Uttar Pradesh", "approx_lat": 26.8467, "approx_lng": 80.9462},
        "category": "Handicrafts & Textiles", "products": ["Chikankari embroidered garments", "Zardozi work", "Kurtas, sarees, dupattas"],
        "major_trading_partners": ["Domestic (upscale fashion market)", "NRI diaspora", "Middle East"],
        "business_size_approx": "₹2,500 Crores. GI-tagged. 2.5 lakh+ artisans.",
        "major_players": ["Lucknow Chikan Association", "House of Chikan", "Meena Bazaar"],
        "cluster_synergies": "Nawabi patronage created intricate multi-stitch white-on-white embroidery. Now adapted to modern silhouettes while retaining artisan heritage.",
        "year_of_existence_origin": "17th Century (Nawab era)"
    },
    {
        "id": "topup_018", "name": "Bareilly Furniture & Zari Cluster",
        "location": {"city": "Bareilly", "state": "Uttar Pradesh", "approx_lat": 28.3670, "approx_lng": 79.4304},
        "category": "Furniture & Textiles", "products": ["Bamboo/cane furniture", "Zari thread work", "Surmai kajal"],
        "major_trading_partners": ["Domestic", "Middle East"],
        "business_size_approx": "₹1,500 Crores combined sectors.",
        "major_players": ["Local MSME furniture makers", "Zari cooperatives"],
        "cluster_synergies": "Bareilly is the 'Zari Capital' — golden thread embroidery town. Bamboo from Terai belt enables cheap furniture making.",
        "year_of_existence_origin": "Mughal era (18th Century)"
    },
    # --- Madhya Pradesh (additional) ---
    {
        "id": "topup_019", "name": "Bhopal IT & Pharma Cluster",
        "location": {"city": "Bhopal", "state": "Madhya Pradesh", "approx_lat": 23.2599, "approx_lng": 77.4126},
        "category": "IT & Pharmaceuticals", "products": ["Software services", "Generic drugs", "Medical devices"],
        "major_trading_partners": ["USA (IT)", "Africa/Southeast Asia (Pharma)"],
        "business_size_approx": "₹5,000+ Crores. State capital's industrial zone.",
        "major_players": ["TCS (plant)", "Cipla (Mandideep unit)", "BHEL Bhopal"],
        "cluster_synergies": "MANIT (NIT Bhopal) talent pipeline. Mandideep industrial area 20km from Bhopal absorbing pharma expansions from Indore cluster overflow.",
        "year_of_existence_origin": "1990s"
    },
    {
        "id": "topup_020", "name": "Gwalior Chambal Agri Cluster",
        "location": {"city": "Gwalior", "state": "Madhya Pradesh", "approx_lat": 26.2183, "approx_lng": 78.1828},
        "category": "Agri-Processing & Engineering", "products": ["Daal (pulses)", "Mustard oil", "Engineering goods"],
        "major_trading_partners": ["Domestic (Central India)"],
        "business_size_approx": "₹4,000 Crores. MP is largest producer of pulses.",
        "major_players": ["Local commodity traders", "Gwalior Fort industrial estate MSMEs"],
        "cluster_synergies": "Chambal river irrigated belt creates India's largest pulse production zone. Gwalior rail junction enables commodity distribution.",
        "year_of_existence_origin": "Pre-independence"
    },
    # --- Tamil Nadu (additional) ---
    {
        "id": "topup_021", "name": "Dindigul Locks & Tanning Cluster",
        "location": {"city": "Dindigul", "state": "Tamil Nadu", "approx_lat": 10.3673, "approx_lng": 77.9803},
        "category": "Hardware & Leather", "products": ["Dindigul locks", "Finished leather", "Biriyani (food brand)"],
        "major_trading_partners": ["Domestic", "Middle East (Leather)"],
        "business_size_approx": "₹1,000 Crores. Dindigul locks GI-tagged.",
        "major_players": ["Prize Lock company", "Local tanneries"],
        "cluster_synergies": "Unique granite rock in the region is used for the steel-hardening process. The locks are made with a specific drill-resistant steel alloy local blacksmiths mastered.",
        "year_of_existence_origin": "200+ years ago"
    },
    {
        "id": "topup_022", "name": "Madurai Jasmine & Silk Cluster",
        "location": {"city": "Madurai", "state": "Tamil Nadu", "approx_lat": 9.9252, "approx_lng": 78.1198},
        "category": "Agri-Processing & Handlooms", "products": ["Madurai Malli (Jasmine)", "Silk sarees (Madurai Sungudi)"],
        "major_trading_partners": ["Singapore/Malaysia (Tamil diaspora)", "Domestic temples"],
        "business_size_approx": "₹1,500 Crores. GI-tagged Madurai Malli and Sungudi.",
        "major_players": ["Local farmers cooperative", "Meenakshi Amman temple economy"],
        "cluster_synergies": "Temple economy (Meenakshi temple) creates huge captive demand for flowers and garments. Ancient pilgrimage routes keep craft demand alive.",
        "year_of_existence_origin": "Ancient (Sangam era)"
    },
    # --- Kerala (additional) ---
    {
        "id": "topup_023", "name": "Alappuzha (Alleppey) Coir Cluster",
        "location": {"city": "Alappuzha", "state": "Kerala", "approx_lat": 9.4981, "approx_lng": 76.3388},
        "category": "Natural Fibres", "products": ["Coir yarn", "Coir mats", "Coir geotextiles", "Rubberized coir mattresses"],
        "major_trading_partners": ["USA", "Europe", "Japan", "Australia"],
        "business_size_approx": "₹4,000 Crores. India exports 75%+ of world's coir products — almost all from Kerala.",
        "major_players": ["Coconut Development Board", "CCRI (Central Coir Research Institute)", "Rubberized Coir Co-ops"],
        "cluster_synergies": "Coconut husk from Kerala's dense palm belt. Backwaters used for retting (softening husk in water). Mature cooperative structure for processing.",
        "year_of_existence_origin": "1950s (commercialized under Govt India)"
    },
    {
        "id": "topup_024", "name": "Thiruvananthapuram IT & Space Cluster",
        "location": {"city": "Thiruvananthapuram", "state": "Kerala", "approx_lat": 8.5241, "approx_lng": 76.9366},
        "category": "IT & Space Technology", "products": ["Space vehicles (ISRO satellites/rockets)", "IT/BPO services", "Defense electronics"],
        "major_trading_partners": ["Global (Space clients)", "USA/Europe (IT)"],
        "business_size_approx": "ISRO alone ~₹15,000 Crores budget. IT sector ₹6,000+ Crores.",
        "major_players": ["ISRO (VSSC, LPSC, IISU)", "Infosys", "TCS", "UST Global"],
        "cluster_synergies": "ISRO's Vikram Sarabhai Space Center anchors a highly skilled engineering and research talent pool. Technopark (cyber park) added IT layer on top.",
        "year_of_existence_origin": "1962 (ISRO founded). IT: 1990s."
    },
    # --- Andhra Pradesh (additional) ---
    {
        "id": "topup_025", "name": "Tirupati Religious Economy & Electronics Cluster",
        "location": {"city": "Tirupati", "state": "Andhra Pradesh", "approx_lat": 13.6288, "approx_lng": 79.4192},
        "category": "Religious Economy & Electronics", "products": ["Religious merchandise", "Electronics manufacturing", "Agri clusters (mango, banana)"],
        "major_trading_partners": ["Global pilgrims (45,000+ daily)", "Domestic electronics market"],
        "business_size_approx": "₹30,000+ Crores TTD trust economy. SriCity near Tirupati: massive SEZ.",
        "major_players": ["Tirumala Tirupati Devasthanam (TTD)", "SriCity (SEZ)", "Kellogg's, Pepsi, PepsiCo plants in SriCity"],
        "cluster_synergies": "World's richest religious trust (TTD) creates massive captive economy. SriCity SEZ strategically placed on Chennai-Kolkata highway.",
        "year_of_existence_origin": "Ancient (9th century shrine). Modern SEZ: 2008."
    },
    {
        "id": "topup_026", "name": "Eluru Weaving & Aquaculture Cluster",
        "location": {"city": "Eluru", "state": "Andhra Pradesh", "approx_lat": 16.7107, "approx_lng": 81.0952},
        "category": "Handlooms & Aquaculture", "products": ["Pochampally/Bhoodan handloom sarees", "Bangles", "Fish/Prawn farming"],
        "major_trading_partners": ["Domestic", "Middle East (Seafood)", "USA"],
        "business_size_approx": "₹3,000 Crores, West Godavari district aquaculture is massive.",
        "major_players": ["Eluru Weavers Cooperative", "Local aquaculture entrepreneurs"],
        "cluster_synergies": "Krishna-Godavari delta's massive water bodies uniquely suited to shrimp culture. Handloom traditions from adjacent Khammam-Warangal belt.",
        "year_of_existence_origin": "Handlooms: centuries; Aquaculture: 1980s boom"
    },
    # --- West Bengal (additional) ---
    {
        "id": "topup_027", "name": "Durgapur Steel & Chemicals Cluster",
        "location": {"city": "Durgapur", "state": "West Bengal", "approx_lat": 23.5204, "approx_lng": 87.3119},
        "category": "Steel & Heavy Chemicals", "products": ["Alloy steel", "Coke chemicals", "Cement", "Engineering goods"],
        "major_trading_partners": ["Domestic", "Southeast Asia"],
        "business_size_approx": "₹20,000 Crores. 'Ruhr Valley of India'.",
        "major_players": ["SAIL (DSP)", "Durgapur Chemicals (DCL)", "Alloy Steels Plant", "CESC Power"],
        "cluster_synergies": "Planned Nehru-era public sector complex. Damodar Valley Corporation (DVC) power canal feeds water and power to all these plants.",
        "year_of_existence_origin": "1956 (Durgapur Steel Plant)"
    },
    {
        "id": "topup_028", "name": "Nadia Handloom & Muslin Cluster",
        "location": {"city": "Krishnanagar", "state": "West Bengal", "approx_lat": 23.3997, "approx_lng": 88.4987},
        "category": "Handlooms & Crafts", "products": ["Muslin (Jamdani)", "Clay dolls (Krishnanagar)", "Silk cotton blends"],
        "major_trading_partners": ["Domestic", "Bangladesh (cultural trade)"],
        "business_size_approx": "₹500 Crores. UNESCO-recognized Jamdani weaving.",
        "major_players": ["West Bengal Handloom Development Corporation"],
        "cluster_synergies": "Geographic cluster next to Dhaka's Jamdani belt (now Bangladesh). UNESCO intangible heritage recognition.",
        "year_of_existence_origin": "Mughal era"
    },
    # --- Assam (additional) ---
    {
        "id": "topup_029", "name": "Kamrup Handloom & Eri Silk Cluster",
        "location": {"city": "Guwahati", "state": "Assam", "approx_lat": 26.1445, "approx_lng": 91.7362},
        "category": "Handlooms & Silk", "products": ["Eri silk (Ahimsa silk)", "Mekhela-Chador (traditional Assamese garment)", "Gamosa (ritual towel)"],
        "major_trading_partners": ["Domestic", "Japan (Eri silk niche)"],
        "business_size_approx": "₹2,000 Crores. Assam Silk GI is growing internationally.",
        "major_players": ["Assam Handloom & Textile Development Corporation", "Individual tribal weavers"],
        "cluster_synergies": "Eri silk is unique — produced by domesticated silkworm without killing the moth (vegan-friendly). Growing global demand from ethical fashion brands.",
        "year_of_existence_origin": "Ancient"
    },
    # --- Telangana (additional) ---
    {
        "id": "topup_030", "name": "Nizamabad Turmeric & Steel Cluster",
        "location": {"city": "Nizamabad", "state": "Telangana", "approx_lat": 18.6726, "approx_lng": 78.1000},
        "category": "Agri-Processing & Steel", "products": ["Turmeric", "Steel billets", "Fertilizers"],
        "major_trading_partners": ["USA", "Europe (Turmeric)", "Domestic (Steel)"],
        "business_size_approx": "₹3,000 Crores combined. Nizamabad turmeric GI pending.",
        "major_players": ["APMC Nizamabad yard", "Local steel rollers"],
        "cluster_synergies": "Telangana's black cotton soil belt optimized for high-curcumin turmeric. E-NAM electronic trading platform gave farmers price transparency.",
        "year_of_existence_origin": "Pre-independence (Nizam era)"
    },
    # --- Karnataka (additional) ---
    {
        "id": "topup_031", "name": "Raichur Pharma & Cotton Cluster",
        "location": {"city": "Raichur", "state": "Karnataka", "approx_lat": 16.2120, "approx_lng": 77.3439},
        "category": "Pharma & Agri-Processing", "products": ["Generic drugs", "Cotton (raw)", "Paddy/Rice"],
        "major_trading_partners": ["Africa (Pharma)", "Domestic (Cotton & Rice)"],
        "business_size_approx": "₹2,000 Crores. Pharma growing with Karnataka incentives.",
        "major_players": ["Aurobindo Pharma (plant)", "Local Cotton MSME ginning units"],
        "cluster_synergies": "Tungabhadra dam irrigation enables double-crop paddy. Pharma being attracted by lower land costs vs Hyderabad.",
        "year_of_existence_origin": "Agri: ancient; Pharma: 2000s"
    },
    {
        "id": "topup_032", "name": "Tumkur Silk & Engineering Cluster",
        "location": {"city": "Tumakuru", "state": "Karnataka", "approx_lat": 13.3379, "approx_lng": 77.1173},
        "category": "Silk & Engineering", "products": ["Raw silk cocoons", "Rechargeable batteries", "Electronic components"],
        "major_trading_partners": ["China (silk)", "Domestic electronics market"],
        "business_size_approx": "₹3,000 Crores. Mulberry silk growing zone.",
        "major_players": ["Karnataka Silk Industries Corporation (KSIC)", "Exide (battery plant)"],
        "cluster_synergies": "Karnataka produces 70%+ of India's silk. Tumkur's cool climate ideal for mulberry. Engineering zone grew alongside NH4 industrial corridor to Bengaluru.",
        "year_of_existence_origin": "Silk: centuries; Engineering: 1980s"
    },
    # --- Gujarat (additional) ---
    {
        "id": "topup_033", "name": "Anand Dairy & Agri Cooperative Cluster",
        "location": {"city": "Anand", "state": "Gujarat", "approx_lat": 22.5645, "approx_lng": 72.9289},
        "category": "Dairy & Agri Cooperatives", "products": ["Milk", "Butter", "Ice cream", "Cheese"],
        "major_trading_partners": ["Domestic (Pan-India)", "Middle East", "USA"],
        "business_size_approx": "₹72,000+ Crores (GCMMF/Amul turnover). The world's largest dairy cooperative.",
        "major_players": ["Amul (GCMMF)", "Institute of Rural Management (IRMA)"],
        "cluster_synergies": "Verghese Kurien's 'White Revolution'. Self-sustaining cooperative model where 36 lakh farmers own the brand. Inspiration for Operation Flood nationwide.",
        "year_of_existence_origin": "1946"
    },
    {
        "id": "topup_034", "name": "Vadodara Petrochemicals & Chemicals Cluster",
        "location": {"city": "Vadodara", "state": "Gujarat", "approx_lat": 22.3072, "approx_lng": 73.1812},
        "category": "Petrochemicals & Engineering", "products": ["Fertilizers", "PVC", "Caustic soda", "Soda ash", "Heavy chemicals"],
        "major_trading_partners": ["Domestic industry (plastics, construction)", "Southeast Asia"],
        "business_size_approx": "₹30,000+ Crores. Vadodara is Gujarat's chemical & engineering engineering capital.",
        "major_players": ["GSFC", "GAIL (LNG terminal Dahej)", "IPCL (now Reliance)", "Alembic Pharma"],
        "cluster_synergies": "Alembic-Padra-Nandesari GIDC chemical belt forms an unbroken 30km industrial corridor. Shared effluent pipeline to river.",
        "year_of_existence_origin": "1967 (GSFC established)"
    },
    # --- Maharashtra (additional) ---
    {
        "id": "topup_035", "name": "Nagpur Orange & Logistics Cluster",
        "location": {"city": "Nagpur", "state": "Maharashtra", "approx_lat": 21.1458, "approx_lng": 79.0882},
        "category": "Logistics & Agri-Processing", "products": ["Multimodal logistics", "Cold chain", "Oranges", "Cotton"],
        "major_trading_partners": ["Domestic Pan-India (logistics node)"],
        "business_size_approx": "₹15,000 Crores. Zero Mile City of India - geometric center.",
        "major_players": ["MIHAN (Multi-modal International Hub Airport Nagpur)", "DHL", "Flipkart Fulfillment Center"],
        "cluster_synergies": "India's geographic centroid makes Nagpur the lowest LTL freight cost point for national distribution. MIHAN SEZ + airport enabling air cargo exports.",
        "year_of_existence_origin": "Modern logistics: 2006 (MIHAN)"
    },
    # --- Odisha (additional) ---
    {
        "id": "topup_036", "name": "Rourkela Steel & Aluminium Cluster",
        "location": {"city": "Rourkela", "state": "Odisha", "approx_lat": 22.2270, "approx_lng": 84.8643},
        "category": "Steel & Aluminium", "products": ["Flat steel plates", "Aluminium ingots", "Silicon steel", "Fertilizers"],
        "major_trading_partners": ["Domestic OEMs", "Middle East (exports)"],
        "business_size_approx": "₹30,000 Crores. Rourkela is Odisha's industrial heartland.",
        "major_players": ["SAIL (Rourkela Steel Plant)", "NALCO", "Tata Metaliks"],
        "cluster_synergies": "Proximity to Kendujhar iron ore, Talcher coal, and Hirakud dam power supply creates a complete raw material + energy ecosystem.",
        "year_of_existence_origin": "1955 (RSP with West Germany collaboration)"
    },
    {
        "id": "topup_037", "name": "Sambalpur Handloom & Mining Cluster",
        "location": {"city": "Sambalpur", "state": "Odisha", "approx_lat": 21.4669, "approx_lng": 83.9756},
        "category": "Handlooms & Mining", "products": ["Sambalpuri Ikat sarees", "Coal", "Iron ore"],
        "major_trading_partners": ["Domestic", "Japan (Ikat niche)", "Domestic (Coal)"],
        "business_size_approx": "₹3,000 Crores combined sectors.",
        "major_players": ["Sambalpuri Bastralaya", "MCL (Mahanadi Coalfields)", "TISCO supply chain"],
        "cluster_synergies": "GI-tagged Sambalpuri Ikat weaving runs alongside coal/mining economy. Hirakud dam-enabled irrigation drives rice paddy co-production.",
        "year_of_existence_origin": "Handloom: ancient; Mining: 1960s"
    },
    # --- Northeastern States ---
    {
        "id": "topup_038", "name": "Shillong IT & Organic Farming Cluster",
        "location": {"city": "Shillong", "state": "Meghalaya", "approx_lat": 25.5788, "approx_lng": 91.8933},
        "category": "IT & Organic Agri", "products": ["IT/BPO services", "Organic ginger", "Organic turmeric", "Strawberries"],
        "major_trading_partners": ["USA/UK (IT)", "Domestic organic market"],
        "business_size_approx": "₹1,000 Crores (IT); ₹500 Crores (Organic Agri).",
        "major_players": ["NEIGRIHMS (medical hub)", "Ri Kynmaw organic cooperative"],
        "cluster_synergies": "Scotland of the East's climate enables unique horticulture. Meghalaya Organic Mission drives international certified organic exports.",
        "year_of_existence_origin": "IT: 2000s; Organic farming: 2010s"
    },
    {
        "id": "topup_039", "name": "Agartala Bamboo & Rubber Cluster",
        "location": {"city": "Agartala", "state": "Tripura", "approx_lat": 23.8315, "approx_lng": 91.2868},
        "category": "Natural Products", "products": ["Bamboo furniture & products", "Natural rubber", "Pineapple processing"],
        "major_trading_partners": ["Bangladesh (border trade)", "Domestic"],
        "business_size_approx": "₹1,000 Crores. Bangladesh gateway makes Tripura strategic.",
        "major_players": ["TRFED (Tribal cooperative)", "Tripura Rubber Mission"],
        "cluster_synergies": "Tripura shares 856km border with Bangladesh — making it an integral Bangladesh trade gateway. Rubber plantation area growing under MNREGS.",
        "year_of_existence_origin": "1990s (rubber expansion); Bamboo: ancient"
    },
    {
        "id": "topup_040", "name": "Kohima Naga Craft & Spice Cluster",
        "location": {"city": "Kohima", "state": "Nagaland", "approx_lat": 25.6751, "approx_lng": 94.1086},
        "category": "Tribal Handicrafts & Spices", "products": ["Naga shawls (Lotha/Angami)", "Wild honey", "Naga King Chilli (Bhut Jolokia)", "Handwoven bags"],
        "major_trading_partners": ["Domestic (gourmet markets)", "USA (Bhut Jolokia)", "Japan (cultural crafts)"],
        "business_size_approx": "₹500 Crores. Bhut Jolokia GI-tagged.",
        "major_players": ["Nagaland State Cooperative", "Individual tribal weavers"],
        "cluster_synergies": "Bhut Jolokia (world's hottest chilli till 2011) and Naga handwoven textiles carry powerful GI identities. Hornbill Festival drives craft tourism.",
        "year_of_existence_origin": "Ancient"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)

existing_data.extend(new_clusters)

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)

print(f"Added {len(new_clusters)} top-up clusters. Total before final dedup: {len(existing_data)}.")
