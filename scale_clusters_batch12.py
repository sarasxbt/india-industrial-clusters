import json

new_clusters = [
    {
        "id": "cluster_291", "name": "Suryapet Sugar & Cotton Cluster (Telangana)",
        "location": {"city": "Suryapet", "state": "Telangana", "approx_lat": 17.1433, "approx_lng": 79.6270},
        "category": "Sugar & Cotton", "products": ["Sugar", "Cotton yarn", "Rice milling"],
        "major_trading_partners": ["Domestic"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["DCM Shriram (sugar units)", "Local sugar cooperatives"],
        "cluster_synergies": "Nagarjunasagar irrigation transforms arid Telangana land. New TSIIC industrial zone. Proximity to Hyderabad (80km) gives market access.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_292", "name": "Sangareddy Pharma & Auto Cluster (Telangana)",
        "location": {"city": "Sangareddy", "state": "Telangana", "approx_lat": 17.6247, "approx_lng": 78.0879},
        "category": "Pharmaceuticals & Automotive", "products": ["Pharma APIs", "Generic formulations", "Vehicles (KIA)"],
        "major_trading_partners": ["USA", "EU", "Africa", "Domestic (auto)"],
        "business_size_approx": "₹20,000+ Crores. TSIIC's mega investment zone.",
        "major_players": ["Aurobindo Pharma (units)", "Hetero Drugs", "KIA Motors Anantapur (adjacent corridor)"],
        "cluster_synergies": "Hyderabad expansion zone. TSIIC Pashamylaram industrial estate. Pharma units benefit from Hyderabad's API supply chain. Outer Ring Road connectivity to Hyderabad.",
        "year_of_existence_origin": "2000s (TSIIC)"
    },
    {
        "id": "cluster_293", "name": "Adilabad Tribal Cotton & Steel Cluster",
        "location": {"city": "Adilabad", "state": "Telangana", "approx_lat": 19.6641, "approx_lng": 78.5320},
        "category": "Cotton & Steel", "products": ["Cotton", "Steel products", "Gond tribal crafts"],
        "major_trading_partners": ["Domestic (cotton, steel)"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["NINL (steel)", "Singareni Collieries (coal-based power)", "Gond tribal craft cooperatives"],
        "cluster_synergies": "Pranhita-Godavari river basin. Adilabad borders Maharashtra/Chhattisgarh coal belt. Gond Painted craft gaining recognition through Craft Council of India.",
        "year_of_existence_origin": "1960s (coal/steel). Tribal crafts: ancient."
    },
    {
        "id": "cluster_294", "name": "Mahbubnagar Cotton Textiles Cluster",
        "location": {"city": "Mahbubnagar", "state": "Telangana", "approx_lat": 16.7366, "approx_lng": 77.9877},
        "category": "Cotton Textiles", "products": ["Cotton yarn", "Woven fabrics", "Handlooms"],
        "major_trading_partners": ["Domestic textile mills"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Local cooperative spindle mills", "TSIIC estate tenants"],
        "cluster_synergies": "Krishna river irrigation. Cotton belt. Proximity to Hyderabad (90km). TSIIC Jadcherla industrial estate. Telangana industrial policy incentives driving MSME growth.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_295", "name": "Rohtak-Jhajjar Pharma & Auto Cluster",
        "location": {"city": "Jhajjar", "state": "Haryana", "approx_lat": 28.6172, "approx_lng": 76.6545},
        "category": "Pharmaceuticals & Auto", "products": ["Pharma formulations", "Auto ancillaries", "Consumer goods"],
        "major_trading_partners": ["Global pharma", "Domestic OEM supply"],
        "business_size_approx": "₹15,000+ Crores.",
        "major_players": ["Maruti Suzuki Kharkhoda plant (upcoming 250,000 car/year)", "Alkem Labs", "Eris Lifesciences"],
        "cluster_synergies": "IMT Manesar-Jhajjar-Kharkhoda corridor. Haryana DMIDC (Delhi-Mumbai Industrial Corridor) node. Maruti Suzuki's new Kharkhoda plant (announced) to anchor auto ecosystem.",
        "year_of_existence_origin": "2010s (DMIC development)"
    },
    {
        "id": "cluster_296", "name": "Panipat Oil Refinery & Petrochemicals Cluster",
        "location": {"city": "Panipat", "state": "Haryana", "approx_lat": 29.3909, "approx_lng": 76.9708},
        "category": "Petrochemicals", "products": ["Petroleum products", "Naphtha", "Polypropylene", "Paraxylene"],
        "major_trading_partners": ["Domestic petrochemical users"],
        "business_size_approx": "₹60,000+ Crores. IOCL Panipat Refinery = India's 2nd largest refinery.",
        "major_players": ["IOCL Panipat Refinery (15 MTPA)", "IOCL Petrochemicals Complex Panipat"],
        "cluster_synergies": "IOCL's biggest petrochemicals complex — India's first naphtha cracker. Produces PP, PX, MEG. Dense downstream plastics and fibre manufacturers cluster around. NH-44 connectivity for tank truck distribution.",
        "year_of_existence_origin": "1998 (refinery). 2010 (Petrochemicals)."
    },
    {
        "id": "cluster_297", "name": "Kurukshetra Textiles & Pilgrimage Cluster",
        "location": {"city": "Kurukshetra", "state": "Haryana", "approx_lat": 29.9695, "approx_lng": 76.8783},
        "category": "Textiles & Religious Tourism", "products": ["Hosiery", "Woolen goods", "Religious tourism (Brahma Sarovar)"],
        "major_trading_partners": ["Domestic market"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Local MSME hosiery units", "Kurukshetra Development Board"],
        "cluster_synergies": "Haryana's most sacred site (Mahabharata battlefield) draws pilgrims especially during solar eclipses. HSIDC industrial estate. Geeta Jayanti fair brings 2-5 million visitors.",
        "year_of_existence_origin": "Antiquity (religious). Industry: 1970s."
    },
    {
        "id": "cluster_298", "name": "Dholera Smart City Industrial Cluster (Gujarat)",
        "location": {"city": "Dholera", "state": "Gujarat", "approx_lat": 22.2417, "approx_lng": 72.2107},
        "category": "Smart City & Multi-Sector", "products": ["Electronics manufacturing", "Solar energy", "Semiconductors (future)", "Logistics"],
        "major_trading_partners": ["Global (planned DMIC anchor)"],
        "business_size_approx": "₹1,00,000+ Crores planned investment. India's largest greenfield smart city.",
        "major_players": ["Tata Electronics (semiconductor fab site)", "Renew Power (solar)", "DMIC Project Implementation Trust"],
        "cluster_synergies": "DMIC (Delhi-Mumbai Industrial Corridor) Dholera SIR (Special Investment Region). 6-lane dedicated freight expressway. GIFT City proximity. India's first semiconductor fab (Tata/Power Chip) announced here.",
        "year_of_existence_origin": "2016 (Planning). 2024 (Semiconductor announcement)."
    },
    {
        "id": "cluster_299", "name": "GIFT City Financial & IT Cluster (Gujarat)",
        "location": {"city": "Gandhinagar/GIFT City", "state": "Gujarat", "approx_lat": 23.1667, "approx_lng": 72.6852},
        "category": "IFSC & Fintech", "products": ["IFSC banking services", "Capital markets", "Fintech", "Insurance"],
        "major_trading_partners": ["Global finance (USD/GBP transactions)", "India domestic corporates"],
        "business_size_approx": "₹10,00,000+ Crores AUM (assets under management) in IFSC.",
        "major_players": ["NSE-IFSC", "BSE-IFSC", "HDFC Bank IFSC", "Barclays GIFT City"],
        "cluster_synergies": "India's only operational International Financial Services Centre. Competes with DIFC (Dubai), Singapore. Zero income tax on IFSC units. Aircraft leasing, ship leasing, bullion exchange all housed here.",
        "year_of_existence_origin": "2015"
    },
    {
        "id": "cluster_300", "name": "Gandhinagar IT & Pharma Cluster (Gujarat)",
        "location": {"city": "Gandhinagar", "state": "Gujarat", "approx_lat": 23.2156, "approx_lng": 72.6369},
        "category": "IT & Pharmaceuticals", "products": ["IT services", "Electronics", "Biotech", "Defense"],
        "major_trading_partners": ["Global (IT)", "USA/EU (pharma/biotech)"],
        "business_size_approx": "₹30,000+ Crores.",
        "major_players": ["Zydus Lifesciences (HQ Ahmedabad/R&D Gandhinagar)", "iCreate (Innovation hub)", "IIT Gandhinagar"],
        "cluster_synergies": "iCreate (International Centre for Entrepreneurship) + IIT Gandhinagar create startup ecosystem. PDPU (Pandit Deendayal Energy University) energy research. Proximity to Ahmedabad for capital access.",
        "year_of_existence_origin": "1970s (State capital). IT: 2000s."
    },
    {
        "id": "cluster_301", "name": "Thoothukudi-Tuticorin Port & Chemical Cluster",
        "location": {"city": "Thoothukudi (Tuticorin)", "state": "Tamil Nadu", "approx_lat": 8.7642, "approx_lng": 78.1348},
        "category": "Port, Chemicals & Fishing", "products": ["Sea salt", "Copper (Sterlite)", "Marine exports", "Container handling"],
        "major_trading_partners": ["Global (copper)", "Middle East (salt)", "Domestic"],
        "business_size_approx": "₹20,000+ Crores. 2nd largest port in Tamil Nadu.",
        "major_players": ["V.O.C. Port Authority", "Sterlite Copper (currently closed)", "Kayem Foods (marine)"],
        "cluster_synergies": "Natural harbor. World's deepest copper smelter (Vedanta Sterlite — currently shut post protests). India's largest sea salt producer (Tata Salt/TATA Chemicals Tuticorin salt farm).",
        "year_of_existence_origin": "1979 (Port). Salt: Pre-independence."
    },
    {
        "id": "cluster_302", "name": "Ennore Port & Heavy Industry Cluster (Tamil Nadu)",
        "location": {"city": "Ennore (Kamarajar Port)", "state": "Tamil Nadu", "approx_lat": 13.2168, "approx_lng": 80.3122},
        "category": "Port & Heavy Industry", "products": ["Thermal coal import", "Steel", "LNG"],
        "major_trading_partners": ["Australia (coal)", "Global (LNG)"],
        "business_size_approx": "₹30,000+ Crores industrial zone.",
        "major_players": ["Kamarajar Port Ltd", "NTPC (Vallur plant)", "Manali Petrochemicals", "TIDEL Park (IT)"],
        "cluster_synergies": "India's first corporatized major port. Dedicated coal terminal feeds NTPC Vallur (3,000 MW). LNG terminal under development. Northern Chennai's industrial gateway.",
        "year_of_existence_origin": "1999"
    },
    {
        "id": "cluster_303", "name": "Pune IT & Defense Technology Cluster",
        "location": {"city": "Pune", "state": "Maharashtra", "approx_lat": 18.5204, "approx_lng": 73.8567},
        "category": "IT & Defense", "products": ["Defense electronics", "IT software", "Armored vehicles", "Engineering R&D"],
        "major_trading_partners": ["Global IT markets", "Indian Defense (MoD)"],
        "business_size_approx": "₹1,50,000+ Crores. India's 3rd largest IT city.",
        "major_players": ["Infosys BPO", "Wipro Tech", "Tata Elxsi", "DRDO Armament Research", "Bharat Electronics (BEL plant)"],
        "cluster_synergies": "Pune's army cantonment history spawned defense R&D. IIT Pune, COEP, Symbiosis create talent. Multiple DRDO labs. Hinjewadi IT Park = India's 3rd largest IT cluster.",
        "year_of_existence_origin": "Defense: 1890s (British cantonment). IT: 1990s."
    },
    {
        "id": "cluster_304", "name": "Nagpur Dry Port & Logistics Hub",
        "location": {"city": "Nagpur", "state": "Maharashtra", "approx_lat": 21.1458, "approx_lng": 79.0882},
        "category": "Logistics & Multi-Modal", "products": ["Container handling (MIHAN)", "Air freight", "Warehousing", "Cold chain"],
        "major_trading_partners": ["Pan-India (via geographic center position)"],
        "business_size_approx": "₹30,000+ Crores. MIHAN is India's largest aviation-anchored SEZ.",
        "major_players": ["MADC (MIHAN)", "DHL (regional hub)", "Amazon/Flipkart (DCs)", "Haldiram's (pan-India distribution hub)"],
        "cluster_synergies": "Zero-mile city of India (exactly central). MIHAN SEZ + Nagpur International Airport. DHL chose Nagpur as hub for India's air cargo. National Highway crossing point (NH-44/NH-53/NH-6).",
        "year_of_existence_origin": "2006 (MIHAN)"
    },
    {
        "id": "cluster_305", "name": "Bengaluru Defense & Aerospace Mega Cluster",
        "location": {"city": "Bengaluru", "state": "Karnataka", "approx_lat": 12.9716, "approx_lng": 77.5946},
        "category": "Defense & Aerospace", "products": ["Fighter aircraft (Tejas LCA)", "Satellites (ISRO)", "Defense avionics", "Helicopters"],
        "major_trading_partners": ["Indian Defense (MoD)", "Global (satellite services)"],
        "business_size_approx": "₹1,50,000+ Crores defense-aerospace economy.",
        "major_players": ["HAL (HQ)", "BEL (HQ)", "ISRO (HQ)", "DRDO-DRDL", "Airbus India Engineering", "GE Aerospace India"],
        "cluster_synergies": "India's 'Aerospace City'. HAL designs and produces Tejas, ALH Dhruv helicopter. ISRO designs all India satellites. Private defense ecosystem (Kalyani, L&T, BrahMos) co-clustered. Aero India Airshow biennial.",
        "year_of_existence_origin": "1940 (HAL established by Walchand Hirachand)"
    },
    {
        "id": "cluster_306", "name": "Hyderabad DRDO & Defense Electronics Cluster",
        "location": {"city": "Hyderabad", "state": "Telangana", "approx_lat": 17.3850, "approx_lng": 78.4867},
        "category": "Defense Electronics & IT", "products": ["Missiles (BrahMos)", "Radar systems", "Electronic warfare", "Cyber security"],
        "major_trading_partners": ["Indian Defense (MoD)", "Friendly countries (defense exports)"],
        "business_size_approx": "₹50,000+ Crores defense-IT complex.",
        "major_players": ["DRDL (Defence Research)", "BrahMos Aerospace", "L&T Defense", "Cyient (defense IT)", "Tata Advanced Systems"],
        "cluster_synergies": "Hyderabad is India's missile city. DRDL (Missiles), NPOL (naval systems), DLRL (electronics) — all DRDO labs here. Genome Valley and Cyberabad IT park adjacent creating cyber-defense talent pool.",
        "year_of_existence_origin": "1950s (DRDO labs). Defense corridors: 2018."
    },
    {
        "id": "cluster_307", "name": "Chennai Defense Shipbuilding & Aerospace",
        "location": {"city": "Chennai", "state": "Tamil Nadu", "approx_lat": 13.0827, "approx_lng": 80.2707},
        "category": "Shipbuilding & Aerospace", "products": ["Naval frigates", "Coast guard ships", "Aerospace parts"],
        "major_trading_partners": ["Indian Navy/Coast Guard", "Export (Singapore, Oman)"],
        "business_size_approx": "₹25,000+ Crores.",
        "major_players": ["Garden Reach Shipbuilders (unit)", "Larsen & Toubro Kattupalli Shipyard", "BHEL Tiruchi-Chennai"],
        "cluster_synergies": "L&T Kattupalli is India's largest private shipyard (integrated defense + commercial). TIDEL Park defense tech startups. Aerospace SEZ at Sriperumbudur growing (DRS Technologies).",
        "year_of_existence_origin": "2012 (Kattupalli). Defense aerospace: 2015."
    },
    {
        "id": "cluster_308", "name": "Visakhapatnam Defense Shipyard Cluster",
        "location": {"city": "Visakhapatnam", "state": "Andhra Pradesh", "approx_lat": 17.6868, "approx_lng": 83.2185},
        "category": "Naval Shipbuilding", "products": ["Submarines", "Destroyers", "Fleet tankers"],
        "major_trading_partners": ["Indian Navy (100% domestic)"],
        "business_size_approx": "₹30,000+ Crores. Home to Eastern Naval Command.",
        "major_players": ["Hindustan Shipyard Ltd (HSL)", "DRDO NSTL (Naval Science & Technology)", "Indian Navy Eastern Command"],
        "cluster_synergies": "India's Eastern Naval Command HQ + Hindustan Shipyard (founded 1941) in same city. INS Visakhapatnam (India's most powerful destroyer) built here. NSTL develops torpedoes and underwater weapons.",
        "year_of_existence_origin": "1941 (Hindustan Shipyard)"
    },
    {
        "id": "cluster_309", "name": "Mumbai Financial & Entertainment Cluster",
        "location": {"city": "Mumbai", "state": "Maharashtra", "approx_lat": 18.9388, "approx_lng": 72.8354},
        "category": "Finance, Media & Entertainment", "products": ["Financial services", "Bollywood (films)", "Insurance", "Capital markets"],
        "major_trading_partners": ["Global finance (NYSE, LSE)", "South Asia (media)"],
        "business_size_approx": "₹50,00,000+ Crores financial economy. India's financial capital.",
        "major_players": ["BSE/NSE (stock exchanges)", "RBI (HQ)", "Dharavi Studios", "Red Chillies Entertainment", "T-Series"],
        "cluster_synergies": "Bombay Stock Exchange (Asia's oldest). 70% of India's investment banking, private equity, mutual funds located here. Bollywood (600+ films/year) a $3+ Billion soft power export.",
        "year_of_existence_origin": "1850s (BSE, India's first stock exchange). Bollywood: 1913."
    },
    {
        "id": "cluster_310", "name": "Bongaigaon-Numaligarh Refinery Cluster (Assam)",
        "location": {"city": "Bongaigaon", "state": "Assam", "approx_lat": 26.4776, "approx_lng": 90.5581},
        "category": "Petroleum Refining", "products": ["LPG", "Petrol", "Diesel", "Paraxylene"],
        "major_trading_partners": ["Northeast India domestic market"],
        "business_size_approx": "₹15,000+ Crores. Critical Northeast energy infrastructure.",
        "major_players": ["Numaligarh Refinery Ltd (NRL — OIL India majority)", "IOCL Bongaigaon Refinery", "Brahmaputra Cracker & Polymer Ltd"],
        "cluster_synergies": "Assam's crude oil from Digboi/Jorhat fields refined here. NRL Numaligarh expanded to 9 MTPA. BCPL (Brahmaputra Cracker) produces polyethylene using associated gas. Pipeline grid covers entire NE India.",
        "year_of_existence_origin": "1979 (IOCL BRC). NRL: 1999."
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
