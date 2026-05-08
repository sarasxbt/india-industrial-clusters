import json

new_clusters = [
    {
        "id": "cluster_331", "name": "Kolkata IT & BPO Cluster",
        "location": {"city": "Kolkata (Salt Lake/Rajarhat)", "state": "West Bengal", "approx_lat": 22.5859, "approx_lng": 88.4278},
        "category": "IT/ITES", "products": ["IT services", "BPO/KPO", "Animation & VFX"],
        "major_trading_partners": ["USA", "UK", "Europe"],
        "business_size_approx": "₹25,000+ Crores. Kolkata is India's 4th largest IT hub.",
        "major_players": ["TCS (largest employer)", "Wipro", "Cognizant", "ITC Infotech"],
        "cluster_synergies": "Sector V, Salt Lake is India's eastern IT hub. IIT Kharagpur (50km) talent pipeline. Low real estate cost vs NCR/Bangalore. WBIIDC & WEBEL tech parks.",
        "year_of_existence_origin": "1990s"
    },
    {
        "id": "cluster_332", "name": "Darjeeling-Kalimpong Himalayan Textile Cluster",
        "location": {"city": "Kalimpong", "state": "West Bengal", "approx_lat": 27.0591, "approx_lng": 88.4694},
        "category": "Wool & Textiles", "products": ["Himalayan wool carpets", "Hand-knitted woollen garments", "Cactus fibre goods"],
        "major_trading_partners": ["Europe", "USA", "Japan (niche craft market)"],
        "business_size_approx": "₹500 Crores. Niche high-value.",
        "major_players": ["Himalayan Handcraft Cooperative", "Local Tibetan artisan families"],
        "cluster_synergies": "Tibetan refugee artisans from Kalimpong maintain traditional Tibetan carpet knotting. Altitude and cold drive year-round wool production. Darjeeling tea tourism creates captive B2C market.",
        "year_of_existence_origin": "1959 (Tibetan refugees settled)"
    },
    {
        "id": "cluster_333", "name": "Bankura Terracotta & Baluchari Weaving Cluster",
        "location": {"city": "Bankura", "state": "West Bengal", "approx_lat": 23.2324, "approx_lng": 87.0753},
        "category": "Handicrafts & Handlooms", "products": ["Bankura horse (terracotta)", "Dokra metal casting", "Baluchari silk"],
        "major_trading_partners": ["Domestic museums/collectors", "Europe", "USA"],
        "business_size_approx": "₹600 Crores.",
        "major_players": ["West Bengal Crafts Council", "Bishnupur-Bankura artisan families"],
        "cluster_synergies": "Panchmura village is GI-tagged for Bankura Horse terracotta. Bankura Bishnupur heritage art corridor. Dokra (lost-wax casting) tribe specific to this belt.",
        "year_of_existence_origin": "Pre-historic (terracotta tradition)"
    },
    {
        "id": "cluster_334", "name": "Jute Value-Added Products Cluster (West Bengal)",
        "location": {"city": "Barrackpore/North 24 Parganas", "state": "West Bengal", "approx_lat": 22.7659, "approx_lng": 88.3822},
        "category": "Natural Fibres", "products": ["Jute shopping bags", "Jute composites", "Jute geo-textiles"],
        "major_trading_partners": ["EU (eco-packaging)", "USA", "Australia"],
        "business_size_approx": "₹8,000+ Crores. India + Bangladesh produce 80%+ of world's jute.",
        "major_players": ["National Jute Board (HQ Kolkata)", "Birla Jute Mills", "Chandmari Industries"],
        "cluster_synergies": "Hooghly-Barrackpore jute mill belt (world's densest). Jute geo-textiles for road construction growing 25% annually. EU's plastic ban boosted jute bags export 3x.",
        "year_of_existence_origin": "1855 (First jute mill globally)"
    },
    {
        "id": "cluster_335", "name": "Chittoor Mango & Tomato Processing Cluster",
        "location": {"city": "Chittoor", "state": "Andhra Pradesh", "approx_lat": 13.2172, "approx_lng": 79.1003},
        "category": "Agri-Processing", "products": ["Mango pulp", "Tomato paste", "Tomato ketchup", "Fresh mango export"],
        "major_trading_partners": ["USA (mango pulp)", "EU (tomato paste)", "Middle East"],
        "business_size_approx": "₹6,000 Crores. India's largest mango pulp exporting district.",
        "major_players": ["Capricorn Food Products", "Jain Irrigation (plant)", "Freshtrop Fruits"],
        "cluster_synergies": "Chittoor has India's highest mango density. Close to Bangalore for cold-chain logistics. Specific Totapuri variety dominant for pulp processing (heat-stable). Large tomato belt in Krishna border region.",
        "year_of_existence_origin": "1980s (processing plants)"
    },
    {
        "id": "cluster_336", "name": "Agra-Mathura-Firozabad Glass & Leather Corridor",
        "location": {"city": "Agra", "state": "Uttar Pradesh", "approx_lat": 27.1767, "approx_lng": 78.0081},
        "category": "Leather & Glass", "products": ["Taj Mahal replica souvenirs", "Leather shoes", "Marble inlay work", "Glass goods"],
        "major_trading_partners": ["Global tourists", "USA/EU (leather exports)"],
        "business_size_approx": "₹15,000+ Crores combined.",
        "major_players": ["Dawars footwear", "Agra Shoe Manufacturers Federation", "Local marble inlay craftsmen"],
        "cluster_synergies": "Taj Mahal drives 8-10 million tourists/year creating massive souvenir-hospitality economy. Leather cluster supplies global brands. Marble inlay (pietra dura) craftsmen direct descendants of Mughal artisans.",
        "year_of_existence_origin": "Leather: 1600s (Mughal court). Tourism economy: Pre-independence."
    },
    {
        "id": "cluster_337", "name": "Allahabad-Prayagraj Mela Economy Cluster",
        "location": {"city": "Prayagraj (Allahabad)", "state": "Uttar Pradesh", "approx_lat": 25.4358, "approx_lng": 81.8463},
        "category": "Religious Economy & Education", "products": ["Kumbh Mela services", "UPSC coaching", "Publishing"],
        "major_trading_partners": ["Domestic pilgrims (40-50 million at Kumbh)", "Education services"],
        "business_size_approx": "₹1,00,000+ Crores for Kumbh Mela (once-in-6/12-years). Coaching ₹2,000+ Crores/year.",
        "major_players": ["UP Tourism", "Coaching institutes (Lakshya, Vajiram & Ravi local centers)", "Triveni Sangam Trust"],
        "cluster_synergies": "World's largest peaceful human gathering (Kumbh 2019: 240 million visitors). Allahabad High Court and UPSC coaching hub. IIT Allahabad engineering talent. Triveni Sangam sacred site.",
        "year_of_existence_origin": "Ancient (Kumbh). Coaching: 1980s."
    },
    {
        "id": "cluster_338", "name": "Shahjahanpur Rosewater & Sugar Cluster",
        "location": {"city": "Shahjahanpur", "state": "Uttar Pradesh", "approx_lat": 27.8819, "approx_lng": 79.9048},
        "category": "Fragrances & Sugar", "products": ["Rose water (gulkand)", "Rose attar", "Sugar"],
        "major_trading_partners": ["Middle East (rose water)", "Domestic (sugar)"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Local rose oil distilleries", "UP Sugar Corporation units"],
        "cluster_synergies": "Shahjahanpur is part of UP's 'Perfume belt' (Kannauj–Barabanki-Shahjahanpur). Rose cultivation ecosystem adjacent. Integrated sugar-ethanol value chain.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_339", "name": "Bahraich-Gonda Sugar & Paddy Cluster",
        "location": {"city": "Bahraich", "state": "Uttar Pradesh", "approx_lat": 27.5742, "approx_lng": 81.5962},
        "category": "Sugar & Rice", "products": ["Sugar", "Molasses", "Aromatic Basmati rice", "Ethanol"],
        "major_trading_partners": ["Domestic (sugar/rice)"],
        "business_size_approx": "₹6,000 Crores.",
        "major_players": ["Bajaj Hindustan Sugar (HQ)", "Triveni Engineering (units)"],
        "cluster_synergies": "Nepal-bordering Terai zone with highest water table. Bajaj Hindustan Sugar — India's largest sugar company — has majority mills in this belt. Deoaria/Gonda sugarcane productivity among India's best.",
        "year_of_existence_origin": "1930s"
    },
    {
        "id": "cluster_340", "name": "Roorkee Engineering & IIT Cluster",
        "location": {"city": "Roorkee", "state": "Uttarakhand", "approx_lat": 29.8543, "approx_lng": 77.8880},
        "category": "Engineering & Research", "products": ["Engineering services", "Heavy engineering", "Research outputs"],
        "major_trading_partners": ["Domestic industry & government R&D"],
        "business_size_approx": "₹5,000 Crores engineering economy.",
        "major_players": ["IIT Roorkee (India's oldest technical institution, 1847)", "CBRI (Central Building Research Institute)", "Solani Paper Mills"],
        "cluster_synergies": "IIT Roorkee (oldest engineering institution in Asia) spawns startups and research. CBRI develops construction standards used nationally. Dense small engineering units feeding Haridwar-Pantnagar industrial corridor.",
        "year_of_existence_origin": "1847 (Thomason Civil Engineering College)"
    },
    {
        "id": "cluster_341", "name": "Kashipur Agro & Chemical Cluster (Uttarakhand)",
        "location": {"city": "Kashipur", "state": "Uttarakhand", "approx_lat": 29.2091, "approx_lng": 78.9620},
        "category": "Agro-Processing & Chemicals", "products": ["Food processing", "Specialty chemicals", "Engineering goods"],
        "major_trading_partners": ["Domestic market"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["ITC (food plant)", "Himalaya Drug (units)", "Hindustan Pencils (Nataraj brand factory)"],
        "cluster_synergies": "Uttarakhand industrial package units. SIDCUL estate Kashipur. ITC's food processing plant. Nataraj (Hindustan Pencils) is world's largest pencil factory — located in Kashipur since 1980.",
        "year_of_existence_origin": "2002 (post industrial package)"
    },
    {
        "id": "cluster_342", "name": "Jodhpur Solar & Industrial Cluster",
        "location": {"city": "Jodhpur", "state": "Rajasthan", "approx_lat": 26.2389, "approx_lng": 73.0243},
        "category": "Solar Energy & Light Engineering", "products": ["Solar modules (solar city)", "Industrial goods", "Handicrafts"],
        "major_trading_partners": ["Domestic grid", "Middle East (handicrafts)"],
        "business_size_approx": "₹8,000 Crores.",
        "major_players": ["Adani Solar (Mundra-Jodhpur corridor)", "Rajasthan Electronics (units)", "RIICO industrial estate"],
        "cluster_synergies": "Rajasthan's Thar Desert solar irradiation. Jodhpur is node on Delhi-Mumbai Industrial Corridor (DMIC). RIICO industrial estate expanding rapidly. Air Force station (defense supply).",
        "year_of_existence_origin": "2010s (Solar city initiative)"
    },
    {
        "id": "cluster_343", "name": "Indore Extended Pharma & IT Cluster",
        "location": {"city": "Indore", "state": "Madhya Pradesh", "approx_lat": 22.7196, "approx_lng": 75.8577},
        "category": "Pharmaceuticals & IT", "products": ["Pharma APIs", "IT services", "FMCG distribution"],
        "major_trading_partners": ["Global (pharma)", "Pan-India (FMCG)"],
        "business_size_approx": "₹30,000+ Crores combined.",
        "major_players": ["Lupin Ltd (units)", "Ipca Laboratories", "Mastek (IT)", "Info Edge India (unit)"],
        "cluster_synergies": "Central India's largest city. MPDIC pharma park. Indore is India's cleanest city (7 consecutive times, Swachh Bharat) — branding for food and pharma. IIM Indore drives MBA-led startup ecosystem.",
        "year_of_existence_origin": "2000s (pharma/IT acceleration)"
    },
    {
        "id": "cluster_344", "name": "Hoshangabad (Narmadapuram) Agro & Paper Cluster",
        "location": {"city": "Hoshangabad", "state": "Madhya Pradesh", "approx_lat": 22.7534, "approx_lng": 77.7274},
        "category": "Agri-Processing & Paper", "products": ["Wheat", "Soybean", "Security paper (SPMCIL)"],
        "major_trading_partners": ["Domestic (grain trading)", "Government (security paper)"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["Security Paper Mill (Government of India)", "Local agri-trading MSMEs"],
        "cluster_synergies": "Narmada valley's fertile alluvial plains. Security Paper Mill Hoshangabad produces India's currency paper and passport paper — one of world's few GS1-certified security paper producers.",
        "year_of_existence_origin": "1968 (Security Paper Mill)"
    },
    {
        "id": "cluster_345", "name": "Chhindwara Coriander & Coal Cluster",
        "location": {"city": "Chhindwara", "state": "Madhya Pradesh", "approx_lat": 22.0570, "approx_lng": 78.9320},
        "category": "Agriculture & Coal", "products": ["Coriander seeds", "Cauliflower (global seed supplier)", "Coal"],
        "major_trading_partners": ["Global seed companies (cauliflower seed)", "Domestic (coal)"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["WCL (Western Coalfields Ltd)", "Mahindra Agribusiness (seed units)", "East-West Seeds (units)"],
        "cluster_synergies": "Chhindwara is India's and world's largest cauliflower seed producer. Agro-biotech seed companies from Netherlands/Japan source here. WCL Chhindwara coalfield powers Maharashtra's industry.",
        "year_of_existence_origin": "1970s (Coal). 1980s (vegetable seed)"
    },
    {
        "id": "cluster_346", "name": "Visakhapatnam Steel + Smart Industrial Cluster",
        "location": {"city": "Visakhapatnam", "state": "Andhra Pradesh", "approx_lat": 17.6868, "approx_lng": 83.2185},
        "category": "Steel, Pharma & Port", "products": ["Steel (RINL)", "Pharma (JNPC)", "Port logistics"],
        "major_trading_partners": ["Global (steel export)", "USA/EU (pharma)", "Global (port throughput)"],
        "business_size_approx": "₹80,000+ Crores. India's largest beach port + mega steel plant.",
        "major_players": ["RINL (Vizag Steel — India's only shore-based integrated steel plant)", "Aurobindo (JNPC)", "Divi's Labs (JNPC)", "Vizag Port"],
        "cluster_synergies": "Shore-based steel plant = lowest raw material logistics cost (ships dock directly). JNPC (Jawaharlal Nehru Pharma City) has world-class CETP. Visakhapatnam Smart City initiative.",
        "year_of_existence_origin": "1971 (RINL). JNPC: 2002."
    },
    {
        "id": "cluster_347", "name": "Pimpri-Chinchwad Extended Auto Cluster",
        "location": {"city": "Pune-PCMC", "state": "Maharashtra", "approx_lat": 18.6279, "approx_lng": 73.8009},
        "category": "Automotive & Engineering", "products": ["Heavy trucks", "SUVs", "Two-wheelers", "Tractors", "Defense vehicles"],
        "major_trading_partners": ["Global (via OEM chains)", "Africa", "Middle East"],
        "business_size_approx": "₹2,00,000+ Crores. India's 2nd largest auto hub.",
        "major_players": ["Tata Motors (commercial vehicle HQ)", "Bajaj Auto (2-wheelers)", "Mahindra & Mahindra", "Force Motors", "Kinetic Engineering"],
        "cluster_synergies": "MIDC Pimpri-Chinchwad: 4,000+ auto component MSMEs. Tata Motors' truck R&D center. ARAI (national automobile testing agency). Dense Japanese/German ancillary ecosystem.",
        "year_of_existence_origin": "1960s (MIDC)"
    },
    {
        "id": "cluster_348", "name": "Salem Stainless Steel & Textiles Extended",
        "location": {"city": "Salem", "state": "Tamil Nadu", "approx_lat": 11.6643, "approx_lng": 78.1460},
        "category": "Steel & Textiles", "products": ["Stainless steel flats/coils", "Power generation equipment (BHEL units)"],
        "major_trading_partners": ["USA (stainless exports)", "Global (via BHEL)"],
        "business_size_approx": "₹12,000 Crores.",
        "major_players": ["SAIL Salem Steel Plant", "Sakthi Finance (agri-equipment leasing)"],
        "cluster_synergies": "SAIL Salem is India's only stainless steel flat products producer — critical for Indian infrastructure and kitchen appliances. Convergence with textile belt creates manufacturing economy diversity.",
        "year_of_existence_origin": "1982"
    },
    {
        "id": "cluster_349", "name": "Hubli-Dharwad Rail & Logistics Hub",
        "location": {"city": "Hubli", "state": "Karnataka", "approx_lat": 15.3647, "approx_lng": 75.1240},
        "category": "Logistics & Rail", "products": ["Rail freight handling", "Cotton-yarn bales", "Pumps-motors"],
        "major_trading_partners": ["Pan-India (rail freight)", "Middle East (textiles)"],
        "business_size_approx": "₹10,000 Crores logistics economy.",
        "major_players": ["Indian Railways (Southwest Railway division HQ in Hubli)", "Karnataka Udyog Mitra (KUM)"],
        "cluster_synergies": "Hubli is India's railway crossroads for South-Western zone. Rail wagons serviced here. NH-748 junction. Cotton from North Karnataka funneled through Hubli's massive mandis to Bombay mills.",
        "year_of_existence_origin": "1887 (Railway established)"
    },
    {
        "id": "cluster_350", "name": "Bhubaneswar IT & Start-up Cluster",
        "location": {"city": "Bhubaneswar", "state": "Odisha", "approx_lat": 20.2961, "approx_lng": 85.8245},
        "category": "IT & Start-ups", "products": ["IT services", "Fintech", "Agri-tech", "Deep-tech"],
        "major_trading_partners": ["USA", "Europe", "Southeast Asia"],
        "business_size_approx": "₹10,000+ Crores. Odisha's fastest-growing sector.",
        "major_players": ["Infosys BPO (Bhubaneswar)", "TCS", "NASSCOM CoE (AI/ML hub)", "Startup Odisha"],
        "cluster_synergies": "Odisha's Smart City initiative. IIT Bhubaneswar and KIIT University talent pipeline. Low real estate vs Bengaluru/Hyderabad. Startup Odisha initiative has 1,000+ registered startups.",
        "year_of_existence_origin": "2000s (IT boom)"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
