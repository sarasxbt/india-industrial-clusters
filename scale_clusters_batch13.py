import json

new_clusters = [
    {
        "id": "cluster_311", "name": "Kandla SEZ & Free Trade Zone (Gujarat)",
        "location": {"city": "Gandhidham/Kandla", "state": "Gujarat", "approx_lat": 23.0333, "approx_lng": 70.2167},
        "category": "Free Trade Zone & Logistics", "products": ["Container handling", "Bulk cargo", "Special Economic Zone products"],
        "major_trading_partners": ["Middle East", "East Africa", "Central Asia"],
        "business_size_approx": "₹70,000+ Crores cargo throughput. India's largest port by cargo volume.",
        "major_players": ["Deendayal Port Authority (Kandla Port)", "KASEZ (Kandla SEZ)", "Various multi-product SEZ units"],
        "cluster_synergies": "Kandla is India's largest port by cargo tonnage. KASEZ India's first SEZ (established 1965). Gandhidham (planned township) houses 1,000+ import-export businesses.",
        "year_of_existence_origin": "1955 (Port). 1965 (SEZ — India's first)."
    },
    {
        "id": "cluster_312", "name": "Navi Mumbai Pharma & IT Cluster",
        "location": {"city": "Navi Mumbai/Belapur", "state": "Maharashtra", "approx_lat": 19.0368, "approx_lng": 73.0158},
        "category": "Pharmaceuticals & IT", "products": ["Pharma distribution", "IT services", "Financial services"],
        "major_trading_partners": ["Global (pharma + IT)", "JNPT port logistics"],
        "business_size_approx": "₹50,000+ Crores.",
        "major_players": ["Cipla India (corporate HQ)", "Sun Pharma (admin)", "Infosys BPO", "TCS (units)"],
        "cluster_synergies": "Planned city designed to decongest Mumbai. CIDCO-developed industrial zones. JNPT port within 10km for pharma imports/exports. Special Economic Zones and IT SEZs. Airoli IT Park.",
        "year_of_existence_origin": "1971 (CIDCO Navi Mumbai). Pharma/IT: 1990s."
    },
    {
        "id": "cluster_313", "name": "Thane Chemicals & Pharma Cluster",
        "location": {"city": "Thane", "state": "Maharashtra", "approx_lat": 19.2183, "approx_lng": 72.9781},
        "category": "Chemicals & Pharmaceuticals", "products": ["Specialty chemicals", "Pharma APIs", "Paints", "Dyes"],
        "major_trading_partners": ["Global chemical buyers", "USA/EU (pharma)"],
        "business_size_approx": "₹40,000+ Crores. Thane-Belapur industrial belt.",
        "major_players": ["Clariant (India HQ)", "Colorcon", "Pidilite Industries", "Henkel India"],
        "cluster_synergies": "Thane-Belapur Road industrial corridor. Proximity to JNPT and BHEL. Dense specialty chemical manufacturing ecosystem. MIDC Thane estate with 2,000+ units.",
        "year_of_existence_origin": "1960s (MIDC Thane)"
    },
    {
        "id": "cluster_314", "name": "Coimbatore Textile Machinery Cluster",
        "location": {"city": "Coimbatore", "state": "Tamil Nadu", "approx_lat": 11.0168, "approx_lng": 76.9558},
        "category": "Textile Machinery & Engineering", "products": ["Spinning machines", "Knitting machines", "Textile machinery parts"],
        "major_trading_partners": ["Bangladesh", "Sri Lanka", "Vietnam", "Africa (textile machinery)"],
        "business_size_approx": "₹6,000 Crores. Coimbatore produces 60% of India's textile machinery.",
        "major_players": ["LMW (Lakshmi Machine Works)", "Elgi Equipments", "Precitex", "Pernix"],
        "cluster_synergies": "LMW designs and manufactures complete spinning lines — one of only 5 companies globally. Coimbatore's machine tool expertise naturally evolved into textile machinery. Strong export to Southeast Asia.",
        "year_of_existence_origin": "1962 (LMW founded)"
    },
    {
        "id": "cluster_315", "name": "Aurangabad-Khed Electronics & Auto Cluster",
        "location": {"city": "Pune/Khed", "state": "Maharashtra", "approx_lat": 18.8484, "approx_lng": 73.9820},
        "category": "Electronics & Automotive", "products": ["Consumer electronics", "Auto parts", "Industrial electronics"],
        "major_trading_partners": ["Global supply chains (Samsung, Bajaj)"],
        "business_size_approx": "₹20,000+ Crores.",
        "major_players": ["Bajaj Auto (Chakan Plant)", "Samsung India (R&D)", "Kirloskar Electric", "Schaeffler India"],
        "cluster_synergies": "Chakan MIDC is Pune metro's fastest-growing industrial belt. Dense mix of German-Japanese auto ancillaries and Korean electronics. Pune Airport proximity.",
        "year_of_existence_origin": "2000s (Chakan MIDC)"
    },
    {
        "id": "cluster_316", "name": "Sriperumbudur-Oragadam Auto Hub (Tamil Nadu)",
        "location": {"city": "Sriperumbudur/Oragadam", "state": "Tamil Nadu", "approx_lat": 12.9755, "approx_lng": 79.8862},
        "category": "Automotive Mega Cluster", "products": ["Passenger cars", "Commercial vehicles", "Auto electronics"],
        "major_trading_partners": ["Global OEM network (Hyundai, Renault-Nissan, Kia)"],
        "business_size_approx": "₹1,00,000+ Crores. Chennai Auto Hub produces 35%+ of India's cars.",
        "major_players": ["Hyundai Motor India (Sriperumbudur)", "Renault-Nissan India (Oragadam)", "Daimler India Commercial Vehicles", "TVS Auto"],
        "cluster_synergies": "Chennai-Bengaluru Industrial Corridor. 5 car OEMs within 30km radius. Dedicated auto freight corridor to Chennai Port. Japan/Korea auto supplier ecosystems transplanted here.",
        "year_of_existence_origin": "1996 (Hyundai India plant)"
    },
    {
        "id": "cluster_317", "name": "Vapi-Silvassa-Daman Chemical Corridor",
        "location": {"city": "Silvassa/Daman", "state": "Dadra & Nagar Haveli/Daman", "approx_lat": 20.2766, "approx_lng": 73.0152},
        "category": "Chemicals & Textiles", "products": ["Chemicals", "Plastics", "Synthetic textiles", "Rubber"],
        "major_trading_partners": ["Global chemical buyers", "Domestic textile mills"],
        "business_size_approx": "₹15,000 Crores. Union Territory industrial advantage.",
        "major_players": ["SRF Ltd", "Nilkamal Plastics (HQ)", "Local chemical and plastic units"],
        "cluster_synergies": "Silvassa and Daman's UT status provides central excise exemption (historically). Proximity to Vapi GIDC chemical hub creates supply chain density. Gujarat-Maharashtra border trade zone.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_318", "name": "Ludhiana Fasteners & Precision Parts Cluster",
        "location": {"city": "Ludhiana", "state": "Punjab", "approx_lat": 30.9010, "approx_lng": 75.8523},
        "category": "Engineering (Precision)", "products": ["Fasteners (bolts, nuts)", "Precision turned parts", "Castings"],
        "major_trading_partners": ["Auto OEMs (domestic)", "Middle East", "USA"],
        "business_size_approx": "₹5,000 Crores. Punjab's precision engineering backbone.",
        "major_players": ["Sundram Fasteners (units)", "Hi-Tech Gears", "Local MSME cold-forging units"],
        "cluster_synergies": "Ludhiana's traditional cold-heading and cold-forging skills from bicycle era. Hero MotoCorp and TVS procurement drives massive fastener demand. Advanced CNC turning centers now installed.",
        "year_of_existence_origin": "1950s"
    },
    {
        "id": "cluster_319", "name": "Pune Wine & Grape Processing Cluster",
        "location": {"city": "Nashik/Baramati", "state": "Maharashtra", "approx_lat": 18.1788, "approx_lng": 74.5815},
        "category": "Wine & Beverages", "products": ["Indian wine", "Brandy", "Grape juice", "Raisins"],
        "major_trading_partners": ["UK", "Singapore", "USA (Indian wine export)", "Domestic premium"],
        "business_size_approx": "₹2,500 Crores. India's wine industry is Nashik/Pune region.",
        "major_players": ["Sula Vineyards", "Grover Zampa", "York Winery", "Four Seasons Wine"],
        "cluster_synergies": "Sahyadri foothills microclimate with diurnal temperature variation ideal for quality grapes. Wine tourism (Nashik wine trail) adds B2C revenue. Maharashtra's wine policy (2001) unlocked growth.",
        "year_of_existence_origin": "2000s (Sula founded 1999)"
    },
    {
        "id": "cluster_320", "name": "Varanasi Tourism & Weaving Cluster",
        "location": {"city": "Varanasi", "state": "Uttar Pradesh", "approx_lat": 25.3176, "approx_lng": 82.9739},
        "category": "Religious Tourism & Handlooms", "products": ["Banarasi silk sarees", "Religious tourism", "Brass puja items", "Wooden toys"],
        "major_trading_partners": ["India-wide bridal market", "USA/UK NRI", "Southeast Asian Buddhist tourists"],
        "business_size_approx": "₹15,000+ Crores (tourism + weaving combined).",
        "major_players": ["Taj Estate (local brand)", "UP Tourism Board", "Varanasi Weavers Cooperative"],
        "cluster_synergies": "Ghats on Ganges among world's greatest spiritual spectacles. 60,000+ daily pilgrims. Tourism multiplier effect: hotels, restaurants, boats, crafts. Banarasi sarees supply India's entire premium bridal market.",
        "year_of_existence_origin": "Antiquity (one of world's oldest inhabited cities)"
    },
    {
        "id": "cluster_321", "name": "Ahmedabad Textiles & IT Cluster",
        "location": {"city": "Ahmedabad", "state": "Gujarat", "approx_lat": 23.0225, "approx_lng": 72.5714},
        "category": "Textiles & IT", "products": ["Denim", "Printed cotton", "IT services", "Pharma"],
        "major_trading_partners": ["USA (textiles, IT)", "Europe", "Middle East"],
        "business_size_approx": "₹2,00,000+ Crores. India's 5th largest city economy.",
        "major_players": ["Arvind Mills (India's largest denim maker)", "Zydus Lifesciences", "CEPT University", "ISRO-SAC"],
        "cluster_synergies": "Arvind's denim innovation (Ruf & Tuf jeans — India's first affordable denim 1995). GIFT City (15km). ISRO Space Applications Centre. IIM Ahmedabad entrepreneurship culture.",
        "year_of_existence_origin": "1411 (Sultan Ahmad Shah). Industry: 1850s (textiles)."
    },
    {
        "id": "cluster_322", "name": "Vadodara Petrochemicals & Engineering Cluster",
        "location": {"city": "Vadodara (Baroda)", "state": "Gujarat", "approx_lat": 22.3072, "approx_lng": 73.1812},
        "category": "Petrochemicals & Engineering", "products": ["HDPE", "LDPE", "Engineering goods", "Chemicals"],
        "major_trading_partners": ["Global (via GNFC and GAIL downstream)", "Domestic"],
        "business_size_approx": "₹50,000+ Crores. Major industrial corridor node.",
        "major_players": ["IPCL (now Reliance)", "GNFC (Gujarat Narmada Valley Fertilizers)", "Larsen & Toubro (HQ chemicals/heavy engineering)", "Alstom India"],
        "cluster_synergies": "IPCL Baroda (India's first polyethylene cracker). National Chemical Laboratory's CSMCRI. MS University engineering talent pool. L&T Baroda Complex for heavy engineering.",
        "year_of_existence_origin": "1969 (IPCL established)"
    },
    {
        "id": "cluster_323", "name": "Rajkot Extended Engineering Cluster",
        "location": {"city": "Rajkot", "state": "Gujarat", "approx_lat": 22.3039, "approx_lng": 70.8022},
        "category": "Engineering & Auto Parts", "products": ["Agro machinery", "Submersible pumps", "Diesel engine parts", "Jewellery"],
        "major_trading_partners": ["Africa", "Southeast Asia", "Middle East", "Domestic"],
        "business_size_approx": "₹20,000 Crores combined.",
        "major_players": ["Jyoti CNC (exports CNC machines globally)", "Kirloskar (pump unit)", "Fieldmarshal Pumps", "Sudatta Jewellers"],
        "cluster_synergies": "Rajkot's unique frugal innovation culture: everything from diesel engines to tractors to CNC machines. Regional engineering college (REC Rajkot) creates talent. Kalavad Road industrial zone expanding.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_324", "name": "Surat Extended Petrochemical & Port Cluster",
        "location": {"city": "Hazira/Surat", "state": "Gujarat", "approx_lat": 21.1702, "approx_lng": 72.8311},
        "category": "Petrochemicals & Port", "products": ["LNG", "Polyester fiber", "Naphtha", "Container logistics"],
        "major_trading_partners": ["Middle East (LNG)", "Global (polyester/textile chain)"],
        "business_size_approx": "₹1,00,000+ Crores. Hazira = India's 3rd largest LNG terminal.",
        "major_players": ["Essar Steel (now ArcelorMittal Nippon Steel)", "Shell (Hazira LNG terminal)", "Reliance (JNPT downstream)", "ONGC Hazira plant"],
        "cluster_synergies": "Hazira Industrial Zone: ArcelorMittal-Nippon (India's largest EAF steelmaker), Shell LNG, ONGC Hazira (largest gas processing facility). Proximity to Surat diamond cluster creates luxury economy adjacency.",
        "year_of_existence_origin": "1990s (Hazira complex)"
    },
    {
        "id": "cluster_325", "name": "Dadra Nagar Haveli Industrial Cluster",
        "location": {"city": "Dadra & Nagar Haveli", "state": "Dadra & Nagar Haveli", "approx_lat": 20.1809, "approx_lng": 73.0169},
        "category": "Multi-Product Industrial Zone", "products": ["Plastics", "Metal goods", "Textiles", "Food processing"],
        "major_trading_partners": ["Domestic (Gujarat/Maharashtra markets)"],
        "business_size_approx": "₹15,000 Crores. One of India's most industrialized UTs per sq km.",
        "major_players": ["Ester Industries", "Piramal Glass", "Various MSME units"],
        "cluster_synergies": "UT status provides competitive excise exemption benefits. Located between Surat and Nashik industrial belts — natural supply chain node. Dense MSME micro-units in plastics and metals.",
        "year_of_existence_origin": "1961 (Integration with India). Industrial: 1970s."
    },
    {
        "id": "cluster_326", "name": "Koraput Coffee, Aluminum & Tribal Cluster (Odisha)",
        "location": {"city": "Koraput", "state": "Odisha", "approx_lat": 18.8135, "approx_lng": 82.7107},
        "category": "Agri-Processing & Mining", "products": ["Arabica coffee", "Bauxite", "Tribal crafts", "Sal leaf products"],
        "major_trading_partners": ["Italy/Germany (coffee)", "Global (bauxite)", "Domestic (crafts)"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Tata Coffee (plantation)", "NALCO (Panchpatmali bauxite source)", "Tribal craft cooperatives (TRIFED)"],
        "cluster_synergies": "Koraput Arabica coffee is GI-tagged, grown at 1,000-1,500m on tribal lands. Panchpatmali plateau holds India's largest bauxite reserve feeding NALCO Damanjodi. TRIFED supports tribal artisans.",
        "year_of_existence_origin": "Coffee: 1960s. Bauxite: 1981."
    },
    {
        "id": "cluster_327", "name": "Amritsar-Batala Agro Machinery & Food Cluster",
        "location": {"city": "Batala", "state": "Punjab", "approx_lat": 31.8186, "approx_lng": 75.2028},
        "category": "Agro Machinery & Food", "products": ["Combine harvesters", "Tractor implements", "Rice milling machinery"],
        "major_trading_partners": ["Domestic agriculture (India's granary)", "Bangladesh", "Nepal (agro machinery)"],
        "business_size_approx": "₹8,000+ Crores.",
        "major_players": ["Kartar Agro Industries", "Mahindra (implement tie-ups)", "Local MSME combine-harvester assemblers"],
        "cluster_synergies": "Punjab's mechanized agriculture drives demand for combines and tractors. Local engineering clusters assemble 60%+ of India's combine harvesters. Bangladesh-Nepal agricultural mechanization demand.",
        "year_of_existence_origin": "1960s (Green Revolution era)"
    },
    {
        "id": "cluster_328", "name": "Solan Pharmaceuticals & Mushroom Cluster (HP)",
        "location": {"city": "Solan", "state": "Himachal Pradesh", "approx_lat": 30.9045, "approx_lng": 77.1009},
        "category": "Pharma & Agri-Processing", "products": ["Button mushrooms", "Pharma formulations", "Tomato paste"],
        "major_trading_partners": ["Domestic pharma", "Middle East (agri)"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["Ajanta Pharma (units)", "Karnataka Antibiotics (unit)", "Solan Mushroom Farmers"],
        "cluster_synergies": "Solan is 'Mushroom City of India' — cool climate perfect for button mushroom cultivation year-round. Mohan Meakin (India's oldest brewery) also here (Solan Brewery 1855). HP pharma estate within Baddi corridor.",
        "year_of_existence_origin": "1855 (brewery). Pharma/mushroom: 1970s."
    },
    {
        "id": "cluster_329", "name": "Noida Apparel Export & IT Cluster",
        "location": {"city": "Noida Phase-2 & 3", "state": "Uttar Pradesh", "approx_lat": 28.4744, "approx_lng": 77.5040},
        "category": "Apparel Export & IT", "products": ["Readymade garments", "Home textiles", "IT exports"],
        "major_trading_partners": ["USA", "EU", "UK", "Middle East"],
        "business_size_approx": "₹30,000+ Crores combined IT + garment exports.",
        "major_players": ["Pearl Global Industries", "Shahi Exports", "HCL Technologies (HQ)", "Adobe India (HQ)"],
        "cluster_synergies": "NSEZ (Noida SEZ) garment zone is India's most valuable apparel export estate. Sector 62-63-65 IT corridor — HCL, Adobe, Samsung R&D, Infosys BPO all headquartered.",
        "year_of_existence_origin": "1986 (Noida Phase 2). IT: 1990s."
    },
    {
        "id": "cluster_330", "name": "Hapur-Ghaziabad Plastics & Paper Cluster",
        "location": {"city": "Hapur", "state": "Uttar Pradesh", "approx_lat": 28.7304, "approx_lng": 77.7756},
        "category": "Plastics & Paper", "products": ["Plastic moulded products", "Plastic woven bags", "Corrugated cartons"],
        "major_trading_partners": ["Domestic FMCG/industrial packaging market"],
        "business_size_approx": "₹5,000 Crores.",
        "major_players": ["Raj Ratan Global Wire", "Local MSME plastics units"],
        "cluster_synergies": "NCR proximity drives massive demand for packaging materials. MSME cluster specializing in low-cost commodity packaging — one of UP's largest industrial pockets.",
        "year_of_existence_origin": "1970s"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
