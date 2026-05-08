import json

new_clusters = [
    {
        "id": "cluster_151", "name": "Raipur Sponge Iron & Steel Cluster",
        "location": {"city": "Raipur", "state": "Chhattisgarh", "approx_lat": 21.2514, "approx_lng": 81.6296},
        "category": "Steel & Metals", "products": ["Sponge iron (DRI)", "Steel billets", "TMT bars", "Ferro alloys"],
        "major_trading_partners": ["Domestic construction & infrastructure"],
        "business_size_approx": "₹30,000+ Crores. Chhattisgarh has ~120 sponge iron plants.",
        "major_players": ["Monnet Ispat", "Shyam Steel", "Prakash Industries", "SAIL (BSP Bhilai nearby)"],
        "cluster_synergies": "Abundant Chhattisgarh coal and iron ore (Dantewada/Bailadila) within 300km. Dense interconnected DRI-to-billet-to-rolling pipeline. Low power cost from state's surplus coal power.",
        "year_of_existence_origin": "1990s (DRI boom)"
    },
    {
        "id": "cluster_152", "name": "Bhilai Steel Corridor",
        "location": {"city": "Bhilai", "state": "Chhattisgarh", "approx_lat": 21.2090, "approx_lng": 81.3786},
        "category": "Heavy Industry & Steel", "products": ["Rails", "Heavy structurals", "Plates", "Wire rods"],
        "major_trading_partners": ["Domestic railways & infrastructure"],
        "business_size_approx": "BSP alone ~₹25,000 Crores output. India's premier rail & structural steel producer.",
        "major_players": ["Bhilai Steel Plant (SAIL)", "HSCL", "Hundreds of ancillary SMEs"],
        "cluster_synergies": "BSP produces 100% of India's rail requirement (joint-less long-rail). Soviet-designed township model created dense township-economy. Hundreds of BSP vendor ancillaries.",
        "year_of_existence_origin": "1959 (Indo-Soviet collaboration)"
    },
    {
        "id": "cluster_153", "name": "Korba Coal & Aluminum Power Cluster",
        "location": {"city": "Korba", "state": "Chhattisgarh", "approx_lat": 22.3595, "approx_lng": 82.7501},
        "category": "Energy & Metals", "products": ["Thermal power", "Coal", "Aluminum (BALCO)"],
        "major_trading_partners": ["Domestic grid (power)", "Export (aluminum)"],
        "business_size_approx": "₹20,000+ Crores. One of India's largest power generation zones.",
        "major_players": ["NTPC Korba", "BALCO (Vedanta)", "CSPGCL"],
        "cluster_synergies": "Korba coalfield feeds captive power plants. BALCO's aluminum smelter (2nd largest in India) leverages ultra-cheap captive coal power. Hasdev Bango dam provides process water.",
        "year_of_existence_origin": "1965 (NTPC), 1975 (BALCO original)"
    },
    {
        "id": "cluster_154", "name": "Jagdalpur Bastar Tribal Craft & Iron Cluster",
        "location": {"city": "Jagdalpur", "state": "Chhattisgarh", "approx_lat": 19.0748, "approx_lng": 82.0326},
        "category": "Tribal Handicrafts & Mining", "products": ["Dhokra (lost-wax) metal casting", "Bamboo crafts", "Iron ore mining"],
        "major_trading_partners": ["Domestic collectors/museums", "Europe (ethnic art)", "NMDC (iron ore)"],
        "business_size_approx": "NMDC Bailadila iron ore: ₹10,000+ Crores. Crafts: niche ₹200 Crores.",
        "major_players": ["NMDC (Bailadila iron ore mine)", "Bastar tribal cooperative societies"],
        "cluster_synergies": "Bailadila has one of world's richest iron ore deposits (65%+ Fe purity). Tribal Dhokra metal casting (4,000-year-old technique) now exported to global ethnic art markets.",
        "year_of_existence_origin": "Ancient (crafts); 1960s (NMDC mining)"
    },
    {
        "id": "cluster_155", "name": "Jamshedpur Steel & Engineering Cluster",
        "location": {"city": "Jamshedpur", "state": "Jharkhand", "approx_lat": 22.8046, "approx_lng": 86.2029},
        "category": "Steel & Heavy Engineering", "products": ["Flat steel", "Long products", "Commercial vehicles", "Heavy engineering"],
        "major_trading_partners": ["Global (Tata Steel)", "Domestic (TELCO/Tata Motors)"],
        "business_size_approx": "Tata Steel Jamshedpur alone ~₹50,000 Crores output.",
        "major_players": ["Tata Steel", "Tata Motors (TELCO)", "Timken India", "Tata Cummins"],
        "cluster_synergies": "India's first planned industrial city (1907). Tata township model with captive power/water/housing created a self-sufficient mega-cluster. Multiple Tata group anchors create deepest industrial density in India.",
        "year_of_existence_origin": "1907 (Jamsetji Tata)"
    },
    {
        "id": "cluster_156", "name": "Dhanbad Coal Cluster",
        "location": {"city": "Dhanbad", "state": "Jharkhand", "approx_lat": 23.7957, "approx_lng": 86.4304},
        "category": "Mining & Energy", "products": ["Coking coal", "Steam coal", "Coal washery products"],
        "major_trading_partners": ["Domestic steel plants (coking coal)", "Power plants (steam coal)"],
        "business_size_approx": "₹50,000+ Crores. India's 'Coal Capital'. Jharia-Jharkhand is richest coal belt.",
        "major_players": ["Bharat Coking Coal Ltd (BCCL/Coal India)", "ECL (Eastern Coalfields)"],
        "cluster_synergies": "Damodar Valley Corporation (DVC) hydroelectric + coal power grid makes this India's most power-dense industrial corridor. Critical coking coal supply for India's entire steel industry.",
        "year_of_existence_origin": "1894 (First commercial mining by Coke Ovens Company)"
    },
    {
        "id": "cluster_157", "name": "Bokaro Steel City",
        "location": {"city": "Bokaro", "state": "Jharkhand", "approx_lat": 23.6693, "approx_lng": 86.1511},
        "category": "Steel & Heavy Engineering", "products": ["Hot rolled coils", "Cold rolled sheets", "Galvanized sheets"],
        "major_trading_partners": ["Domestic automotive, construction & white goods sectors"],
        "business_size_approx": "₹30,000 Crores. India's primary flat steel (HR/CR) supplier.",
        "major_players": ["Bokaro Steel Plant (SAIL)", "Various ancillary MSMEs"],
        "cluster_synergies": "Designed with Soviet expertise. Exclusively flat products (unlike Bhilai's longs). Feeds India's entire auto, white goods and pipe manufacturing with HR/CR coils.",
        "year_of_existence_origin": "1964 (Construction); 1972 (First heat)"
    },
    {
        "id": "cluster_158", "name": "Giridih Mica & Lac Cluster",
        "location": {"city": "Giridih", "state": "Jharkhand", "approx_lat": 24.1851, "approx_lng": 86.3020},
        "category": "Minerals", "products": ["Mica sheets", "Mica powder", "Lac (natural resin)", "Lac dye"],
        "major_trading_partners": ["USA (electronics/insulation)", "Germany", "Japan"],
        "business_size_approx": "₹2,000 Crores. India holds ~60% global mica reserves.",
        "major_players": ["Khetri Copper (nearby)", "Local mica mining cooperatives"],
        "cluster_synergies": "Jharkhand-Bihar-Rajasthan belt has world's largest mica deposits. Mica is critical in electronics (capacitors), cosmetics, and fireproofing. Lac also a significant natural resin export.",
        "year_of_existence_origin": "19th Century (British export)"
    },
    {
        "id": "cluster_159", "name": "Rourkela Steel & Aluminum Cluster",
        "location": {"city": "Rourkela", "state": "Odisha", "approx_lat": 22.2270, "approx_lng": 84.8643},
        "category": "Steel & Metals", "products": ["Flat steel", "Silicon steel", "Pipes & tubes", "Fertilizers (IFFCO)"],
        "major_trading_partners": ["Domestic (automotive, power, construction)"],
        "business_size_approx": "₹20,000 Crores (SAIL RSP).",
        "major_players": ["Rourkela Steel Plant (SAIL)", "IFFCO (fertilizer plant)", "OCL India (cement)"],
        "cluster_synergies": "German-designed plant (West German collaboration 1959). Unique silicon steel production for transformers. IFFCO fertilizer plant uses by-product gases from steel operations.",
        "year_of_existence_origin": "1959 (West German collaboration)"
    },
    {
        "id": "cluster_160", "name": "Angul Aluminum & Coal Cluster",
        "location": {"city": "Angul", "state": "Odisha", "approx_lat": 20.8400, "approx_lng": 85.1005},
        "category": "Metals & Energy", "products": ["Primary aluminum", "Alumina", "Thermal power"],
        "major_trading_partners": ["Global aluminum markets", "Domestic"],
        "business_size_approx": "₹25,000+ Crores. NALCO is India's largest primary aluminum producer.",
        "major_players": ["NALCO (National Aluminium Company)", "Hindalco (Hirakud downstream)", "NTPC Talcher"],
        "cluster_synergies": "Panchpatmali bauxite mines feed NALCO's captive alumina refinery. CPP (captive power plant) using Talcher coal makes aluminum cost-competitive. World's most cost-efficient integrated aluminum system.",
        "year_of_existence_origin": "1981 (NALCO)"
    },
    {
        "id": "cluster_161", "name": "Cuttack Silver Filigree Cluster",
        "location": {"city": "Cuttack", "state": "Odisha", "approx_lat": 20.4625, "approx_lng": 85.8830},
        "category": "Handicrafts & Metalware", "products": ["Silver filigree jewellery", "Silver ornaments", "Dokra metal crafts"],
        "major_trading_partners": ["USA", "Europe", "Middle East", "Domestic"],
        "business_size_approx": "₹500 Crores. GI-tagged 'Tarakasi' (silver filigree).",
        "major_players": ["Odisha State Cooperative Handicraft Corporation (OSRHDC)", "Local Tarakasi artisan families"],
        "cluster_synergies": "Cuttack's Chandi Bazar (Silver Market) is the hub. Unique wire-twisting and soldering technique with near-zero silver solder to maintain purity. 700+ year tradition.",
        "year_of_existence_origin": "15th Century (Gajapati king period)"
    },
    {
        "id": "cluster_162", "name": "Berhampur Silk (Phulkari) Cluster",
        "location": {"city": "Berhampur (Brahmapur)", "state": "Odisha", "approx_lat": 19.3150, "approx_lng": 84.7941},
        "category": "Handlooms & Textiles", "products": ["Berhampur Patta sarees", "Silk fabrics", "Tussar silk"],
        "major_trading_partners": ["Domestic (Odisha, AP)", "NRI markets"],
        "business_size_approx": "₹1,200 Crores. GI-tagged Berhampur Patta silk.",
        "major_players": ["Odisha Handloom Cooperative", "Local Dehuri & Meher weaver communities"],
        "cluster_synergies": "City of Berhampur is known as 'Silk City of Odisha'. Unique tie-and-resist Ikat patterns combined with Odisha mirror work embroidery.",
        "year_of_existence_origin": "Pre-independence. Industrialized in 1950s."
    },
    {
        "id": "cluster_163", "name": "Howrah Engineering & Foundry Cluster",
        "location": {"city": "Howrah", "state": "West Bengal", "approx_lat": 22.5958, "approx_lng": 88.2636},
        "category": "Engineering & Foundry", "products": ["Castings", "Machined components", "Pumps", "Valves", "Light engineering"],
        "major_trading_partners": ["Domestic infrastructure & industrial buyers"],
        "business_size_approx": "₹10,000+ Crores. India's oldest and one of largest engineering clusters.",
        "major_players": ["Texmaco", "Burn Standard (wagons)", "Howrah Chamber of Commerce MSMEs"],
        "cluster_synergies": "Colonial-era engineering infrastructure left foundries that evolved into general engineering. Howrah Bridge proximity and Bengal's industrial legacy attracted multi-generational metalworking families.",
        "year_of_existence_origin": "1850s (British East India Company era)"
    },
    {
        "id": "cluster_164", "name": "Kolkata Leather Cluster (Tangra)",
        "location": {"city": "Kolkata", "state": "West Bengal", "approx_lat": 22.5448, "approx_lng": 88.3996},
        "category": "Leather Goods", "products": ["Leather bags", "Leather goods", "Footwear", "Belts"],
        "major_trading_partners": ["Europe", "USA", "Middle East"],
        "business_size_approx": "₹5,000+ Crores. Kolkata is India's 2nd largest leather goods hub.",
        "major_players": ["Shreeleathers", "Bata (manufacturing)", "Local Tangra tannery owners"],
        "cluster_synergies": "Tangra has tannery-to-goods integration in adjacent blocks. Cheap migrant labor from Bihar/Jharkhand. Victoria Memorial area wholesale market feeds domestic demand.",
        "year_of_existence_origin": "1880s (British era, evolved as East India tanning centre)"
    },
    {
        "id": "cluster_165", "name": "Murshidabad Silk Cluster",
        "location": {"city": "Murshidabad", "state": "West Bengal", "approx_lat": 24.1819, "approx_lng": 88.2710},
        "category": "Handlooms & Silk", "products": ["Murshidabad silk sarees", "Baluchari silk", "Silk fabric", "Murshidabad brass crafts"],
        "major_trading_partners": ["Domestic premium market", "USA", "Europe NRI"],
        "business_size_approx": "₹2,000 Crores. Historically Bengal's silk capital.",
        "major_players": ["WB Handloom Corporation", "Local Tanti weaver families"],
        "cluster_synergies": "Murshidabad-Bishnupur-Birbhum belt is a dense handloom corridor. Mulberry silk cultivation in district. Nawab of Murshidabad's historical patronage created master weaver dynasties.",
        "year_of_existence_origin": "Mughal era (17th-18th century)"
    },
    {
        "id": "cluster_166", "name": "Bishnupur Terracotta & Baluchari Cluster",
        "location": {"city": "Bishnupur", "state": "West Bengal", "approx_lat": 23.0763, "approx_lng": 87.3190},
        "category": "Handicrafts & Handlooms", "products": ["Terracotta temple tiles & toys", "Baluchari silk sarees", "Dokra metal crafts"],
        "major_trading_partners": ["Domestic collectors/museums", "NRI diaspora", "Europe"],
        "business_size_approx": "₹800 Crores. UNESCO-recognized craft heritage.",
        "major_players": ["West Bengal Crafts Council", "Individual artisan cooperatives"],
        "cluster_synergies": "Malla Rajput era (17th century) terracotta temples provide skill-continuity for terracotta craft. Bishnupur Baluchari sarees use mythological Ramayana/Mahabharata scenes in weft.",
        "year_of_existence_origin": "7th-17th Century (Malla dynasty)"
    },
    {
        "id": "cluster_167", "name": "Haldia Petrochem & Port Cluster",
        "location": {"city": "Haldia", "state": "West Bengal", "approx_lat": 22.0667, "approx_lng": 88.0707},
        "category": "Petrochemicals & Port", "products": ["Petrochemicals (HDPE, LDPE)", "Fertilizers", "Petroleum products"],
        "major_trading_partners": ["Domestic petrochemical buyers", "Middle East (crude import)"],
        "business_size_approx": "₹40,000+ Crores. Eastern India's largest port-industrial complex.",
        "major_players": ["HPCL (Haldia Refinery)", "IOCL (pipeline)", "HPPCL (petrochemicals)", "Haldia Port"],
        "cluster_synergies": "Deep draft port receiving VLCC crude tankers. HPCL refinery + HPPCL petrochemicals create full value chain. Fertilizer (IFFCO) and plastic units leverage port-based cheap raw material import.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_168", "name": "Dibrugarh Tea Cluster",
        "location": {"city": "Dibrugarh", "state": "Assam", "approx_lat": 27.4728, "approx_lng": 94.9120},
        "category": "Tea & Agri-Processing", "products": ["Assam CTC black tea", "Orthodox tea", "Green tea", "Tea extracts"],
        "major_trading_partners": ["UK", "Russia", "Pakistan", "Iran", "USA"],
        "business_size_approx": "₹15,000+ Crores. Assam produces 55% of India's tea output.",
        "major_players": ["Tata Tea (Tata Consumer)", "McLeod Russel", "Williamson Magor", "Amalgamated Plantations"],
        "cluster_synergies": "Brahmaputra valley's unique alluvial plains and humid climate produce world's strongest CTC tea. Guwahati Tea Auction Centre is the world's largest CTC tea auction.",
        "year_of_existence_origin": "1839 (First commercial plantation in Chabua)"
    },
    {
        "id": "cluster_169", "name": "Guwahati Agro-Processing & Bamboo Hub",
        "location": {"city": "Guwahati", "state": "Assam", "approx_lat": 26.1445, "approx_lng": 91.7362},
        "category": "Agri-Processing & Bamboo", "products": ["Mustard oil", "Rice milling", "Bamboo furniture", "Bamboo boards"],
        "major_trading_partners": ["Domestic Northeast & Eastern India markets"],
        "business_size_approx": "₹5,000+ Crores. Gateway to Northeast India's ₹1 Lakh Crore economy.",
        "major_players": ["Patanjali (large plant)", "Organic India", "Northeast Bamboo Mission supported MSMEs"],
        "cluster_synergies": "Guwahati is the supply chain hub for all Northeast states. Abundant bamboo from NE forests. National Bamboo Mission infrastructure. Inland Waterway (Brahmaputra) logistics advantage.",
        "year_of_existence_origin": "1990s (Accelerated post-2000)"
    },
    {
        "id": "cluster_170", "name": "Imphal Bamboo & Handloom Cluster",
        "location": {"city": "Imphal", "state": "Manipur", "approx_lat": 24.8170, "approx_lng": 93.9368},
        "category": "Bamboo Crafts & Handlooms", "products": ["Bamboo furniture", "Bamboo handicrafts", "Manipuri woven fabrics (Moirangphee)"],
        "major_trading_partners": ["Domestic", "Myanmar (border trade)", "Southeast Asia"],
        "business_size_approx": "₹1,000 Crores. Growing with ASEAN trade gateway potential.",
        "major_players": ["Manipur Handloom & Handicrafts Development Corporation"],
        "cluster_synergies": "Manipur's Moreh border town with Myanmar opens ASEAN market access. Dense bamboo forests. Ima Keithel (all-women market in Imphal) is Asia's largest all-female market — unique B2C handicraft hub.",
        "year_of_existence_origin": "Pre-independence. Ima Keithel: 16th Century."
    },
    {
        "id": "cluster_171", "name": "Darjeeling Tea Cluster",
        "location": {"city": "Darjeeling", "state": "West Bengal", "approx_lat": 27.0360, "approx_lng": 88.2627},
        "category": "Premium Tea", "products": ["Darjeeling First Flush tea", "Second Flush tea", "White tea"],
        "major_trading_partners": ["Germany", "Japan", "UK", "USA", "Netherlands"],
        "business_size_approx": "₹5,000 Crores. Produces only 9,000 MT/year but commands $7+ per kg premium globally.",
        "major_players": ["Goodricke Group", "Ambootia Tea", "Makaibari Tea Estate"],
        "cluster_synergies": "Unique muscatel flavour from Himalayan mist, elevation, and specific Sinensis cultivar is unreplicable. Strict GI protection. Darjeeling Tea is one of India's most famous GIs globally.",
        "year_of_existence_origin": "1841 (Archibald Campbell's first plantation)"
    },
    {
        "id": "cluster_172", "name": "Shimla Apple & Horticulture Cluster",
        "location": {"city": "Shimla/Kullu/Kinnaur", "state": "Himachal Pradesh", "approx_lat": 31.1048, "approx_lng": 77.1734},
        "category": "Horticulture & Agri-Processing", "products": ["Apples", "Apple juice concentrate", "Kinnow oranges", "Cherries"],
        "major_trading_partners": ["Domestic (Pan-India)", "Middle East", "UK"],
        "business_size_approx": "₹4,500 Crores. HP produces 25% of India's apples.",
        "major_players": ["HP Horticulture Produce Marketing Corp", "ITC Agri (apple concentrate)"],
        "cluster_synergies": "Himalayan altitude agro-climatic zones create natural pest-free conditions. Cold-chain infrastructure improving. GI tagged HP apple gaining premium exports traction.",
        "year_of_existence_origin": "1870s (Introduced by American missionary Rev. Stokes)"
    },
    {
        "id": "cluster_173", "name": "Paonta Sahib Pharma & Chemical Cluster",
        "location": {"city": "Paonta Sahib", "state": "Himachal Pradesh", "approx_lat": 30.4353, "approx_lng": 77.6241},
        "category": "Pharmaceuticals & Chemicals", "products": ["Formulations (tablets, injectables)", "Specialty chemicals"],
        "major_trading_partners": ["Global (via Baddi and direct export)", "Domestic"],
        "business_size_approx": "₹8,000+ Crores. Major pharma corridor extension of Baddi.",
        "major_players": ["Abbott India (plant)", "Ranbaxy (now Sun Pharma)", "Torrent Pharma plant"],
        "cluster_synergies": "Part of Himachal Pradesh pharma corridor (Baddi-Nalagarh-Paonta Sahib). Industrial package (J&K/HP tax concessions pre-2020) attracted major pharma brands.",
        "year_of_existence_origin": "2003 (Industrial Package era)"
    },
    {
        "id": "cluster_174", "name": "Dehradun IT & Herbal Products Cluster",
        "location": {"city": "Dehradun", "state": "Uttarakhand", "approx_lat": 30.3165, "approx_lng": 78.0322},
        "category": "IT & Herbal Products", "products": ["IT services", "Herbal/ayurvedic formulations", "Basmati rice processing"],
        "major_trading_partners": ["Global (IT)", "Middle East (Basmati)", "Domestic (herbal)"],
        "business_size_approx": "₹8,000+ Crores combined.",
        "major_players": ["SIDCUL IT Park tenants", "Himalaya Drug Company (plant)", "Baidyanath (units)"],
        "cluster_synergies": "Uttarakhand Medicinal Plants Board supports herb cultivation. Proximity to Himalayan forest herbs. SIDCUL IT Park leverages IIT-Roorkee engineering talent pipeline.",
        "year_of_existence_origin": "2000s (SIDCUL IT Park)"
    },
    {
        "id": "cluster_175", "name": "Haridwar BHEL & Pharma Cluster",
        "location": {"city": "Haridwar", "state": "Uttarakhand", "approx_lat": 29.9457, "approx_lng": 78.1642},
        "category": "Heavy Engineering & Pharma", "products": ["Power plant turbines (BHEL)", "Pharma formulations", "FMCG (Patanjali)"],
        "major_trading_partners": ["Domestic power sector (BHEL)", "Africa/SE Asia (pharma)"],
        "business_size_approx": "₹30,000+ Crores. BHEL Haridwar is India's largest power equipment factory.",
        "major_players": ["BHEL Haridwar (steam turbines/generators)", "Patanjali Ayurved", "Idex India"],
        "cluster_synergies": "BHEL Haridwar supplies steam turbines to 50%+ of India's thermal power plants. Patanjali's mega campus employs 15,000+ and dominates herbal FMCG. Dense SIDCUL pharma/FMCG estate.",
        "year_of_existence_origin": "1956 (BHEL)"
    },
    {
        "id": "cluster_176", "name": "Pantnagar Food & Auto Manufacturing Cluster",
        "location": {"city": "Pantnagar", "state": "Uttarakhand", "approx_lat": 29.0197, "approx_lng": 79.4823},
        "category": "Automotive & Food Processing", "products": ["SUVs/Tractors", "Motorcycles", "Food processing (rice, wheat)"],
        "major_trading_partners": ["Domestic (autos)", "Middle East (food)"],
        "business_size_approx": "₹20,000+ Crores. SIDCUL Pantnagar is India's fastest growing industrial estate.",
        "major_players": ["Tata Motors (Nano launched here)", "Bajaj Auto", "Mahindra", "ITC Agri (wheat flour)"],
        "cluster_synergies": "Uttarakhand excise/tax incentives (2001 industrial package). G.B. Pant University agri-engineering institution. Dense Terai plains feed food processing units. Bajaj, Tata, Mahindra plants all co-located.",
        "year_of_existence_origin": "2002 (Post industrial package)"
    },
    {
        "id": "cluster_177", "name": "Srinagar Handicrafts & Walnut Cluster",
        "location": {"city": "Srinagar", "state": "Jammu & Kashmir", "approx_lat": 34.0837, "approx_lng": 74.7973},
        "category": "Handicrafts & Horticulture", "products": ["Kashmiri carpets", "Pashmina shawls", "Walnut wood furniture", "Paper mache"],
        "major_trading_partners": ["USA", "Europe", "Middle East", "Domestic premium market"],
        "business_size_approx": "₹8,000 Crores handicraft exports. Kashmir is the world's 2nd largest carpet exporter.",
        "major_players": ["J&K Handicrafts Corporation", "Individual artisan cooperatives", "Craft Emporium exporters"],
        "cluster_synergies": "Unique high-altitude climate producing fine Pashmina (Changthang plateau). Persian-influenced carpet weaving (Persian & Mughal design vocabulary). Walnut woodcarving unique to Kashmir valley.",
        "year_of_existence_origin": "15th Century (Shah Mir era, Persian artisan migration)"
    },
    {
        "id": "cluster_178", "name": "Pulwama-Anantnag Saffron Cluster",
        "location": {"city": "Pampore/Pulwama", "state": "Jammu & Kashmir", "approx_lat": 33.9948, "approx_lng": 74.9510},
        "category": "Spices & Horticulture", "products": ["Kashmiri saffron (Kesar)", "Kashmiri apples", "Walnut kernels"],
        "major_trading_partners": ["Middle East", "Europe", "USA", "Domestic premium"],
        "business_size_approx": "Saffron: ₹500 Crores. Premium GI market. Apple exports: ₹5,000+ Crores.",
        "major_players": ["J&K Horticulture Department", "Pampore Saffron Cooperative"],
        "cluster_synergies": "Pampore karewa (plateau) unique clay soil and microclimate exclusively suitable for saffron. GI-protected Kashmiri Saffron is world's most prized saffron. Crocin content highest globally.",
        "year_of_existence_origin": "1st Century BC (Mentioned in ancient Sanskrit texts)"
    },
    {
        "id": "cluster_179", "name": "Leh Pashmina & Tourism Cluster",
        "location": {"city": "Leh", "state": "Ladakh", "approx_lat": 34.1526, "approx_lng": 77.5770},
        "category": "Luxury Textiles & Tourism", "products": ["Pashmina wool", "Ladakhi thangka paintings", "Tourism services"],
        "major_trading_partners": ["USA", "Europe", "Japan (luxury fashion)", "Global adventure tourism"],
        "business_size_approx": "₹2,000 Crores (tourism dominant). Pashmina: ₹500+ Crores.",
        "major_players": ["Changpa nomadic herders (raw Pashmina)", "J&K Khadi Board", "Tourism operators"],
        "cluster_synergies": "Changthang plateau Changpa nomads rear Changthangi goats producing the world's finest Pashmina (12-14 microns). Tourism at 15,000+ ft Pangong Lake/Khardung La draws adventure seekers globally.",
        "year_of_existence_origin": "Ancient herding. Tourism formalized: 1990s."
    },
    {
        "id": "cluster_180", "name": "Gangtok Cardamom & Tourism Cluster",
        "location": {"city": "Gangtok", "state": "Sikkim", "approx_lat": 27.3389, "approx_lng": 88.6065},
        "category": "Agri-Processing & Tourism", "products": ["Large cardamom", "Organic ginger", "Temi tea", "Eco-tourism"],
        "major_trading_partners": ["Pakistan (cardamom via Nepal)", "Middle East", "UK (tea)"],
        "business_size_approx": "₹1,500 Crores combined. Sikkim produces 60% of world's large cardamom.",
        "major_players": ["Sikkim Organic Mission", "Sikkim State Cooperative Supply and Marketing Federation"],
        "cluster_synergies": "Sikkim is India's first 100% organic state. Premium organic certification commands 2x price. Himalayan eco-tourism growing rapidly. Temi Tea Estate is India's highest altitude tea garden.",
        "year_of_existence_origin": "Pre-independence (cardamom). Organic certification: 2016."
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
