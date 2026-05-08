import json

new_clusters = [
    {
        "id": "cluster_411", "name": "Bhopal-Indore EV & Green Energy Corridor (MP)",
        "location": {"city": "Indore", "state": "Madhya Pradesh", "approx_lat": 22.7196, "approx_lng": 75.8577},
        "category": "Electric Vehicles & Renewables", "products": ["EV components", "Solar panels", "Green hydrogen (planned)"],
        "major_trading_partners": ["Domestic EV OEMs", "Global renewable energy market"],
        "business_size_approx": "₹20,000+ Crores investment committed.",
        "major_players": ["Tata Automotives (components)", "Rewa Solar Zone", "MPPMCL (state solar distribution)"],
        "cluster_synergies": "MP's Rewa Solar Park model being replicated in Indore-Bhopal corridor. AKVN (Madhya Pradesh industrial development) attracting EV component makers. IIT Indore cleantech R&D.",
        "year_of_existence_origin": "2020s"
    },
    {
        "id": "cluster_412", "name": "Neemrana Japanese Industrial Zone (Rajasthan)",
        "location": {"city": "Neemrana", "state": "Rajasthan", "approx_lat": 27.9807, "approx_lng": 76.3957},
        "category": "Japanese Industrial Township", "products": ["Bearings", "Electronics", "Auto components", "Precision machinery"],
        "major_trading_partners": ["Japan (parent companies)", "Domestic OEMs"],
        "business_size_approx": "₹15,000+ Crores. Japan's largest industrial zone outside Japan.",
        "major_players": ["NSK (bearings)", "JTEKT (steering)", "Oriental Motor", "Daikin (AC)"],
        "cluster_synergies": "RIICO-JETRO (Japan External Trade Organization) promoted zone. 50+ Japanese companies with captive units. Delhi-Mumbai Industrial Corridor (DMIC) Neemrana node. Single-window Japanese-language assistance.",
        "year_of_existence_origin": "2007 (JETRO/RIICO partnership)"
    },
    {
        "id": "cluster_413", "name": "Rajasthan Renewable Energy Mega Zone",
        "location": {"city": "Jodhpur/Barmer/Bikaner", "state": "Rajasthan", "approx_lat": 27.0238, "approx_lng": 72.8000},
        "category": "Solar & Wind Energy", "products": ["Solar power (utility scale)", "Wind power", "Green hydrogen (emerging)"],
        "major_trading_partners": ["National Power Grid (PGCIL)", "Industry (captive RE buyers)"],
        "business_size_approx": "₹3,00,000+ Crores investment target. Rajasthan aims 100 GW RE by 2030.",
        "major_players": ["Adani Green Energy", "ReNew Power", "Greenko Group", "Azure Power"],
        "cluster_synergies": "Rajasthan has India's highest solar irradiation AND wind density. Ultra Mega Solar Parks (Bhadla 2,245 MW = world's largest solar park). HVDC transmission grid connecting to Delhi NCR.",
        "year_of_existence_origin": "Bhadla Solar Park: 2017. Sector launch: 2010."
    },
    {
        "id": "cluster_414", "name": "Tamil Nadu Textile Machinery & Technical Clusters",
        "location": {"city": "Coimbatore/Erode", "state": "Tamil Nadu", "approx_lat": 11.3000, "approx_lng": 77.0000},
        "category": "Textile Technology", "products": ["Spun yarn", "Woven fabric", "Technical textiles", "Textile machinery"],
        "major_trading_partners": ["Bangladesh (yarn)", "Vietnam", "Cambodia"],
        "business_size_approx": "₹80,000+ Crores. Tamil Nadu is India's #1 textile state.",
        "major_players": ["Coimbatore-Tirupur-Erode textile corridor", "LMW Textile Machinery", "KG Denim"],
        "cluster_synergies": "Largest integrated textile corridor globally (Coimbatore-Tirupur-Erode-Salem-Karur belt). 60% of India's textile machinery made here. Kalingarayan Canal irrigation. Complete value chain from cotton to garment.",
        "year_of_existence_origin": "1920s (Coimbatore spinning). 1970s (full belt)"
    },
    {
        "id": "cluster_415", "name": "Greater Noida Knowledge Park & Auto Cluster",
        "location": {"city": "Greater Noida", "state": "Uttar Pradesh", "approx_lat": 28.4744, "approx_lng": 77.5040},
        "category": "Automotive & Knowledge Economy", "products": ["Passenger cars", "IT R&D", "Education"],
        "major_trading_partners": ["Global (Honda, LG supply chains)", "Domestic"],
        "business_size_approx": "₹30,000+ Crores.",
        "major_players": ["Honda Cars India (Greater Noida plant)", "LG Electronics (India HQ)", "GL Bajaj Group", "Sharda University"],
        "cluster_synergies": "Greater Noida-Yamuna Expressway. Honda's 180,000 car/year plant. LG Electronics India HQ. Planned Jewar Airport (India's largest greenfield airport, opening 2025) will transform logistics.",
        "year_of_existence_origin": "1991 (GNIDA). Honda plant: 1997."
    },
    {
        "id": "cluster_416", "name": "Dadra NH & Silvassa Specialty Chemicals",
        "location": {"city": "Silvassa", "state": "Dadra & Nagar Haveli", "approx_lat": 20.2766, "approx_lng": 73.0152},
        "category": "Specialty Chemicals & Polymers", "products": ["Specialty polymers", "Rubber chemicals", "Adhesives", "Pharmaceutical intermediates"],
        "major_trading_partners": ["Domestic industry", "Global specialty chemical buyers"],
        "business_size_approx": "₹12,000 Crores.",
        "major_players": ["Kiri Industries (azo dyes)", "SRF Specialty Chemicals", "Nilkamal (HQ)"],
        "cluster_synergies": "Industrial policy advantages (excise). Proximity to Vapi's chemical raw material ecosystem. SIPCOT-equivalent industrial estates.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_417", "name": "Medchal Pharma Cluster (Telangana)",
        "location": {"city": "Medchal", "state": "Telangana", "approx_lat": 17.6274, "approx_lng": 78.4800},
        "category": "Pharmaceuticals & Biotech", "products": ["Biosimilars", "Vaccines", "Oncology drugs"],
        "major_trading_partners": ["USA (oncology)", "EU", "Africa"],
        "business_size_approx": "₹20,000+ Crores. Northern Hyderabad pharma expansion zone.",
        "major_players": ["Bharat Biotech (HQ, COVAXIN production)", "Biological E (Hyderabad)", "Shantha Biotech"],
        "cluster_synergies": "Hyderabad's pharma ecosystem's northern expansion. Bharat Biotech produced 1 Billion Covaxin doses here. Adjacent to Genome Valley (200+ biotech companies). BSL-3 compliant facilities.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_418", "name": "Hubli Engineering Products Cluster",
        "location": {"city": "Hubli", "state": "Karnataka", "approx_lat": 15.3647, "approx_lng": 75.1240},
        "category": "Engineering & Agri-Products", "products": ["Agri machinery", "Pumps", "Cotton ginning machinery"],
        "major_trading_partners": ["Domestic agriculture", "Africa (agri machinery)"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["Kirloskar (historical units)", "Gujarat Ambuja Cements (plant)", "Karnataka Khadi Gramodyog"],
        "cluster_synergies": "KIADB estates. Hubli's rail junction connects to all of Karnataka and Maharashtra. North Karnataka cotton belt creates agri-machinery demand. State industrial townships.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_419", "name": "Dharwad Pharma & Agri-Biotech Cluster",
        "location": {"city": "Dharwad", "state": "Karnataka", "approx_lat": 15.4589, "approx_lng": 75.0078},
        "category": "Pharmaceuticals & Agri-Biotech", "products": ["Generic pharma", "Seeds biotech", "Diagnostic kits"],
        "major_trading_partners": ["Africa (pharma)", "Domestic agri (biotech seeds)"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["Cipla (units)", "UAS Dharwad (agricultural university — India's top 5)", "Mahyco Seeds (research station)"],
        "cluster_synergies": "University of Agricultural Sciences Dharwad developed India's first Bt cotton (MECH-162) in collaboration with Monsanto. KIADB pharma estate. North Karnataka's educated semi-urban talent pool.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_420", "name": "Bellary-Hospet Steel Downstream Cluster",
        "location": {"city": "Hospet", "state": "Karnataka", "approx_lat": 15.2700, "approx_lng": 76.3900},
        "category": "Steel Downstream", "products": ["Re-rolled steel", "Sponge iron", "Steel billets", "Wire rods"],
        "major_trading_partners": ["Domestic construction"],
        "business_size_approx": "₹30,000+ Crores. Bellary-Hospet-Sandur iron ore triangle.",
        "major_players": ["JSW Steel Toranagallu (India's largest single-location private steel plant)", "NMDC Bellary"],
        "cluster_synergies": "JSW Toranagallu (12+ MTPA) is India's single-site private steel plant champion. Hospet downstream: dozens of re-rolling mills and TMT bar producers using JSW's billets.",
        "year_of_existence_origin": "1994 (JSW Steel founded). 2000s (full scale)"
    },
    {
        "id": "cluster_421", "name": "Anantapur Wind & KIA Auto Cluster (AP)",
        "location": {"city": "Anantapur", "state": "Andhra Pradesh", "approx_lat": 14.6819, "approx_lng": 77.6006},
        "category": "Automotive & Wind Energy", "products": ["Passenger cars (KIA)", "Wind power", "Groundnut"],
        "major_trading_partners": ["Global (KIA export)", "Domestic grid (wind)", "Global (groundnut)"],
        "business_size_approx": "₹40,000+ Crores.",
        "major_players": ["KIA Motors India (Penukonda plant)", "AP state wind farms", "Local groundnut traders"],
        "cluster_synergies": "KIA's 3 lakh car/year Anantapur plant is India's largest single-brand car factory (non-Maruti). Wind corridor between Eastern and Western Ghats. Groundnut belt (AP is India's 2nd largest).",
        "year_of_existence_origin": "KIA: 2019 (plant opened). Wind: 2000s."
    },
    {
        "id": "cluster_422", "name": "Warangal IT & Smart City Cluster (Telangana)",
        "location": {"city": "Warangal", "state": "Telangana", "approx_lat": 17.9689, "approx_lng": 79.5941},
        "category": "IT & Smart City", "products": ["IT services", "Engineering goods", "BPO"],
        "major_trading_partners": ["Global (IT)", "Domestic"],
        "business_size_approx": "₹8,000 Crores.",
        "major_players": ["NIT Warangal (India's top NIT)", "TCS/Infosys (units)", "TSIIC Warangal Industrial Park"],
        "cluster_synergies": "NIT Warangal produces 3,000+ engineers/year — directly feeds Hyderabad IT ecosystem. Smart City project investments. Telangana's '2-city' approach (Hyderabad + Warangal).",
        "year_of_existence_origin": "2010s (IT expansion)"
    },
    {
        "id": "cluster_423", "name": "Dehradun-Rishikesh Yoga & Wellness Economy",
        "location": {"city": "Rishikesh/Haridwar", "state": "Uttarakhand", "approx_lat": 30.0869, "approx_lng": 78.2676},
        "category": "Wellness Tourism & Herbal Products", "products": ["Yoga tourism", "Ayurvedic formulations", "Herbal supplements", "Organic products"],
        "major_trading_partners": ["USA (yoga tourism)", "Europe", "Japan"],
        "business_size_approx": "₹5,000 Crores. Rishikesh is global capital of yoga.",
        "major_players": ["Patanjali Ayurved (Haridwar HQ)", "The Beatles' ashram (Maharishi Mahesh Yogi)", "Multiple yoga schools (800+)"],
        "cluster_synergies": "Rishikesh receives 1 million+ international yoga tourists annually. International Yoga Day (June 21) UN declaration boosted arrivals. 800+ yoga schools. Herbal FMCG (Patanjali) built on this cultural capital.",
        "year_of_existence_origin": "Ancient yoga tradition. Modern tourism: 1960s (Beatles). Patanjali: 2006."
    },
    {
        "id": "cluster_424", "name": "Vadodara-Anand Knowledge & FMCG Corridor (Gujarat)",
        "location": {"city": "Anand/Vallabh Vidyanagar", "state": "Gujarat", "approx_lat": 22.5645, "approx_lng": 72.9289},
        "category": "FMCG, Dairy & Research", "products": ["Dairy products (Amul)", "Confectionery", "Agricultural research"],
        "major_trading_partners": ["Global (Amul brand)", "Middle East (FMCG)"],
        "business_size_approx": "₹1,00,000+ Crores (Amul's national network value).",
        "major_players": ["GCMMF (Amul — world's largest dairy cooperative)", "NDDB HQ (National Dairy Development Board)", "Hatsun Agro (sourcing)"],
        "cluster_synergies": "Anand is the birthplace of India's milk revolution. NDDB replicates Amul model globally (Operation Flood). AAU (Anand Agricultural University) produces agriculture graduates. Kaira milk cooperative — largest in the world.",
        "year_of_existence_origin": "1946 (Amul cooperative). White Revolution: 1970-1996."
    },
    {
        "id": "cluster_425", "name": "Pune BioTech & Medical Devices Cluster",
        "location": {"city": "Pune", "state": "Maharashtra", "approx_lat": 18.5204, "approx_lng": 73.8567},
        "category": "Biotechnology & Medical Devices", "products": ["Diagnostic kits", "Biotech reagents", "Orthopaedic implants", "Pharma R&D"],
        "major_trading_partners": ["USA", "EU", "Southeast Asia"],
        "business_size_approx": "₹20,000+ Crores.",
        "major_players": ["Serum Institute of India (world's largest vaccine producer)", "Bharat Serums & Vaccines", "Piramal Enterprises (pharma)"],
        "cluster_synergies": "Serum Institute Pune produces 1.5 Billion vaccine doses/year — world's largest. Piramal's Nirlon Knowledge Park. Technopark Pune has 100+ biotech companies. Pune University-NCCS bioscience research.",
        "year_of_existence_origin": "1966 (Serum Institute). Cluster: 1990s."
    },
    {
        "id": "cluster_426", "name": "Jaipur IT & Digital Cluster",
        "location": {"city": "Jaipur", "state": "Rajasthan", "approx_lat": 26.9124, "approx_lng": 75.7873},
        "category": "IT & Digital Services", "products": ["IT services", "BPO", "Fintech", "EdTech"],
        "major_trading_partners": ["USA", "UK", "Middle East"],
        "business_size_approx": "₹15,000+ Crores. Rajasthan's IT capital.",
        "major_players": ["HCL BPO", "Infosys BPO", "Genpact (units)", "Wipro", "Jaipur-based startups (250+)"],
        "cluster_synergies": "Jaipur IT Park (EPIP Zone). Low-cost real estate vs NCR. Strong talent pool from MNIT/IIT Jodhpur/Banasthali University. Jaipur's smart city transformation. Rajasthan IT Policy 2015.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_427", "name": "Gurugram FinTech & Startup Cluster",
        "location": {"city": "Gurugram", "state": "Haryana", "approx_lat": 28.4595, "approx_lng": 77.0266},
        "category": "FinTech & Startups", "products": ["Fintech platforms", "Enterprise SaaS", "Travel tech", "Agritech"],
        "major_trading_partners": ["Global (B2B SaaS)", "Domestic (consumer fintech)"],
        "business_size_approx": "₹1,00,000+ Crores startup ecosystem.",
        "major_players": ["MakeMyTrip (HQ)", "IndiGo (HQ)", "PolicyBazaar", "PB Fintech", "Ecom Express"],
        "cluster_synergies": "India's largest startup ecosystem outside Bengaluru. Udyog Vihar and Cyber City. MakeMyTrip + PolicyBazaar's HQs create India's largest travel and insurance tech hubs. IGI airport.",
        "year_of_existence_origin": "1990s (MNC IT/BPO). Startups: 2010s."
    },
    {
        "id": "cluster_428", "name": "Kota Industrial & Coaching Economy",
        "location": {"city": "Kota", "state": "Rajasthan", "approx_lat": 25.2138, "approx_lng": 75.8648},
        "category": "Education Economy & Chemicals", "products": ["UPSC/IIT-JEE coaching", "Urea (CFCL)", "Stone slabs"],
        "major_trading_partners": ["Pan-India students", "Domestic fertilizer market", "Middle East (stone)"],
        "business_size_approx": "₹15,000 Crores. India's coaching capital.",
        "major_players": ["Allen Career Institute", "CFCL (Chambal Fertilizers)", "JK Tyre"],
        "cluster_synergies": "Kota coaching prepares 200,000+ students/year for IIT-JEE and NEET. CFCL produces 2 MTPA urea. JK Tyre's India's largest tyre plant. Chambal River hydro dam powers industry.",
        "year_of_existence_origin": "Coaching: 1985 (Vinod Kumar Bansal). CFCL: 1975."
    },
    {
        "id": "cluster_429", "name": "Aurangabad-Nanded Pharma Corridor (Maharashtra)",
        "location": {"city": "Nanded", "state": "Maharashtra", "approx_lat": 19.1383, "approx_lng": 77.3210},
        "category": "Pharmaceuticals", "products": ["Generic formulations", "APIs", "Herbal drugs"],
        "major_trading_partners": ["Africa", "Southeast Asia", "Domestic"],
        "business_size_approx": "₹8,000 Crores.",
        "major_players": ["Wockhardt (Nanded units)", "MIDC pharma estate tenants"],
        "cluster_synergies": "Marathwada region's MIDC industrial estates offer land at 1/5th cost of Pune. Aurangabad-Nanded rail corridor. MCED (Maharashtra Centre for Entrepreneurship) pharma focus.",
        "year_of_existence_origin": "1990s (MIDC)"
    },
    {
        "id": "cluster_430", "name": "Panipat Petrochem & Smart Textiles Cluster",
        "location": {"city": "Panipat", "state": "Haryana", "approx_lat": 29.3909, "approx_lng": 76.9708},
        "category": "Petrochemicals & Textiles", "products": ["Polypropylene", "Polyester textiles", "Recycled blankets", "Naphtha"],
        "major_trading_partners": ["Domestic textile industry", "Global (recycled textile export)"],
        "business_size_approx": "₹80,000+ Crores combined (refinery + textiles).",
        "major_players": ["IOCL Panipat Refinery (15 MTPA)", "IOCL Naphtha Cracker", "Panipat Handloom Recycled Cluster"],
        "cluster_synergies": "Panipat is simultaneously India's 'Cast-off Capital' (recycled textiles from global charity clothes) AND home to IOCL's largest petrochemical complex. The circular economy is embedded in Panipat's DNA.",
        "year_of_existence_origin": "Textiles: post-1947. Refinery: 1998."
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
