import json
import os

new_clusters = [
    {
        "id": "cluster_021", "name": "Bhiwandi Powerloom Cluster",
        "location": {"city": "Bhiwandi", "state": "Maharashtra", "approx_lat": 19.2966, "approx_lng": 73.0631},
        "category": "Textiles (Powerlooms)", "products": ["Grey fabrics", "Synthetic textiles", "Yarn"],
        "major_trading_partners": ["Domestic (Pan-India)", "Middle East", "Africa"],
        "business_size_approx": "Over 1 Million powerlooms, ₹1.5+ Lakh Crore turnover, largest in Asia.",
        "major_players": ["NESCO", "Countless small master-weavers and MSME godowns"],
        "cluster_synergies": "Massive migrant workforce from UP/Bihar, unparalleled warehousing ecosystem for e-commerce, low-end cost advantages.",
        "year_of_existence_origin": "1930s (Initially handlooms, converted to powerlooms heavily in 1960s)"
    },
    {
        "id": "cluster_022", "name": "Coimbatore Pumps & Motors Cluster",
        "location": {"city": "Coimbatore", "state": "Tamil Nadu", "approx_lat": 11.0168, "approx_lng": 76.9558},
        "category": "Engineering", "products": ["Agricultural pumps", "Submersible motors", "Castings"],
        "major_trading_partners": ["Middle East", "Africa", "Domestic Agriculture"],
        "business_size_approx": "Meets nearly 50% of India's motor/pump requirements, huge export scale.",
        "major_players": ["CRI Pumps", "Texmo", "Deccan", "Suguna", "Aqua Sub"],
        "cluster_synergies": "Legacy technical institutes created highly educated mechanical workforce. Dense local foundry networks for immediate localized casting.",
        "year_of_existence_origin": "1920s (Grew out of textile machinery repairs)"
    },
    {
        "id": "cluster_023", "name": "Kanpur Leather & Saddlery Cluster",
        "location": {"city": "Kanpur", "state": "Uttar Pradesh", "approx_lat": 26.4499, "approx_lng": 80.3319},
        "category": "Leather", "products": ["Saddlery (Equestrian goods)", "Leather footwear", "Finished leather", "Safety shoes"],
        "major_trading_partners": ["Europe (Germany, UK)", "USA", "Australia"],
        "business_size_approx": "₹10,000+ Crores, India's undisputed saddles hub",
        "major_players": ["Superhouse Group", "Mirza International", "Model Exims"],
        "cluster_synergies": "Historical presence of British cavalry tanning outposts, vast local supply of raw hides from northern plains, heavy legacy tanning infrastructure.",
        "year_of_existence_origin": "1850s (British established Harness and Saddlery Factory here)"
    },
    {
        "id": "cluster_024", "name": "Bhadohi-Mirzapur Carpet Cluster",
        "location": {"city": "Bhadohi", "state": "Uttar Pradesh", "approx_lat": 25.3941, "approx_lng": 82.5694},
        "category": "Textiles & Carpets", "products": ["Hand-knotted carpets", "Tufted carpets", "Durries"],
        "major_trading_partners": ["USA", "Germany", "UK", "Canada"],
        "business_size_approx": "₹15,000 Crore exports, employs over 2.5 million rural artisans across UP.",
        "major_players": ["Surya", "Obeetee", "Hansa Carpets", "Jaipur Rugs (Production base)"],
        "cluster_synergies": "Decentralized cottage industry. Washing, dyeing, clipping, and finishing stages happen across various rural nodes in a synchronized value chain.",
        "year_of_existence_origin": "16th Century (Introduced by Mughal emperor Akbar)"
    },
    {
        "id": "cluster_025", "name": "Ambala Scientific Instruments Cluster",
        "location": {"city": "Ambala", "state": "Haryana", "approx_lat": 30.3782, "approx_lng": 76.7767},
        "category": "Precision/Scientific Goods", "products": ["Laboratory glassware", "Microscopes", "Educational models", "Electronic testing kits"],
        "major_trading_partners": ["Africa", "Middle East", "Southeast Asia", "Domestic Schools/Colleges"],
        "business_size_approx": "₹1,500 Crores, 2,000+ MSME units",
        "major_players": ["Shiv Dial Sud & Sons", "Jain Scientific", "Oriental Science Apparatus"],
        "cluster_synergies": "Total reliance on trained multigenerational micro-machinists/glassblowers. Dense integration between local electronics vendors and glass makers.",
        "year_of_existence_origin": "1890s (Developed heavily post-partition)"
    },
    {
        "id": "cluster_026", "name": "Faridabad Auto-Components Cluster",
        "location": {"city": "Faridabad", "state": "Haryana", "approx_lat": 28.4089, "approx_lng": 77.3178},
        "category": "Engineering", "products": ["Tractor parts", "Two-wheeler components", "Forgings", "Sheet metal"],
        "major_trading_partners": ["Global OEMs", "Domestic market (JCB, Escorts, Maruti)"],
        "business_size_approx": "Multi-billion dollar anchor hub, thousands of Tier 1/2/3 vendors",
        "major_players": ["Escorts", "JCB India", "Imperial Auto", "Lakhani"],
        "cluster_synergies": "Direct proximity to Delhi NCR. Spurred heavily by Escorts and Maruti. Strong associations managing massive power and zoning needs.",
        "year_of_existence_origin": "1950s (Post-partition refugee rehabilitation industrial zone)"
    },
    {
        "id": "cluster_027", "name": "Saharanpur Woodcraft Cluster",
        "location": {"city": "Saharanpur", "state": "Uttar Pradesh", "approx_lat": 29.9640, "approx_lng": 77.5460},
        "category": "Handicrafts & Furniture", "products": ["Carved wooden furniture", "Wooden artifacts", "Jali work"],
        "major_trading_partners": ["USA", "Europe", "Middle East"],
        "business_size_approx": "₹1,000+ Crores, ~1.5 lakh artisans",
        "major_players": ["Various MSME Exporters", "Woodcraft associations"],
        "cluster_synergies": "Use of Himalayan foothill timbers (Sheesham, Mango wood). Artisan skills transferred down families over centuries. Entire city is a workshop floor.",
        "year_of_existence_origin": "Late 19th century (Mughal and Kashmiri artisan convergence)"
    },
    {
        "id": "cluster_028", "name": "Jamnagar Brass Parts Cluster",
        "location": {"city": "Jamnagar", "state": "Gujarat", "approx_lat": 22.4707, "approx_lng": 70.0577},
        "category": "Engineering & Metals", "products": ["Brass electrical connectors", "Sanitary fittings", "Auto valves", "Fasteners"],
        "major_trading_partners": ["Europe", "USA", "Middle East", "Southeast Asia"],
        "business_size_approx": "₹10,000 Crores, 4000+ units, supplies 70% of India's brass components.",
        "major_players": ["Kirloskar (historically)", "Local MSMEs (Gita Brass, Shree Extrusions)"],
        "cluster_synergies": "Relies entirely on imported brass scrap from US/Europe/Middle East. Specialized scrap melting and extremely low-cost local extrusion processing.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_029", "name": "Bhavnagar Ship Breaking Cluster (Alang)",
        "location": {"city": "Alang/Bhavnagar", "state": "Gujarat", "approx_lat": 21.3916, "approx_lng": 72.1764},
        "category": "Scrap & Metal", "products": ["Scrap steel/iron", "Re-rolled steel", "Reclaimed ship furniture/machinery"],
        "major_trading_partners": ["Domestic rolling mills", "Scrap importers globally"],
        "business_size_approx": "Largest shipbreaking yard globally, recycling ~30% of world's ships.",
        "major_players": ["Shree Ram Group", "Priya Blue Industries", "Leela Ship Recycling"],
        "cluster_synergies": "Unique tidal variance on Alang beach allowing huge ships to beach easily. Provides feed for hundreds of re-rolling steel mills in Bhavnagar/Rajkot.",
        "year_of_existence_origin": "1983"
    },
    {
        "id": "cluster_030", "name": "Jaipur Gems & Jewellery Cluster",
        "location": {"city": "Jaipur", "state": "Rajasthan", "approx_lat": 26.9124, "approx_lng": 75.7873},
        "category": "Gems & Jewellery", "products": ["Colored gemstones", "Kundan Meena (traditional jewelry)", "Silver jewelry"],
        "major_trading_partners": ["USA", "Europe", "Middle East"],
        "business_size_approx": "₹3,000+ Crores exports. Global hub for emerald and colored stone cutting.",
        "major_players": ["Amrapali", "Derewala", "Gemfields partner cutters"],
        "cluster_synergies": "Johari Bazaar ecosystem. Extremely traditional hand-cutting skills that machines still struggle to replicate for colored fragile stones.",
        "year_of_existence_origin": "1727 (Invited by founder Maharaja Sawai Jai Singh II)"
    },
    {
        "id": "cluster_031", "name": "Bhilwara Textiles Cluster",
        "location": {"city": "Bhilwara", "state": "Rajasthan", "approx_lat": 25.3478, "approx_lng": 74.6408},
        "category": "Textiles", "products": ["Polyester/viscose suiting (PV blended fabrics)", "Yarn", "Denim"],
        "major_trading_partners": ["Middle East", "Africa", "Domestic Apparels Market"],
        "business_size_approx": "Produces ~50% of India's polyester/viscose suitings. ₹25,000+ Cr turnover.",
        "major_players": ["RSWM (LNJ Bhilwara Group)", "Sangam India", "Banswara Syntex"],
        "cluster_synergies": "Integration of spinning, weaving, and massive processing houses. Strong local Marwari capital investment driving automation.",
        "year_of_existence_origin": "1960s (Spearheaded by modern powerloom entrepreneurs)"
    },
    {
        "id": "cluster_032", "name": "Kishangarh Marble Cluster",
        "location": {"city": "Kishangarh", "state": "Rajasthan", "approx_lat": 26.5726, "approx_lng": 74.8773},
        "category": "Construction Materials", "products": ["Marble slabs", "Granite", "Tiles"],
        "major_trading_partners": ["Domestic (Pan-India)", "Middle East", "Europe"],
        "business_size_approx": "Asia's largest marble market, over 1,000 gang-saws, multi-billion turnover.",
        "major_players": ["RK Marble", "Stonex", "Bhandari Marble"],
        "cluster_synergies": "Dry port for imported Italian/Turkey marble blocks which are cut/polished here cheaply before nationwide distribution.",
        "year_of_existence_origin": "1980s (Boomed heavily in 1990s as housing grew)"
    },
    {
        "id": "cluster_033", "name": "Khurja Pottery Cluster",
        "location": {"city": "Khurja", "state": "Uttar Pradesh", "approx_lat": 28.2529, "approx_lng": 77.8504},
        "category": "Ceramics", "products": ["Bone china tableware", "High-tension insulators", "Decorative pottery"],
        "major_trading_partners": ["UK", "Middle East", "Domestic Hospitality"],
        "business_size_approx": "₹1,500 Crores, 400 MSME factories",
        "major_players": ["CGCRI testing center supported MSMEs"],
        "cluster_synergies": "Common clay processing units. CGCRI (Govt Research Institute) presence to test insulator strength. Shifted to modern gas kilns recently.",
        "year_of_existence_origin": "14th Century (Timur's potters settling), industrialized in 1940s"
    },
    {
        "id": "cluster_034", "name": "Ambur & Ranipet Leather Cluster",
        "location": {"city": "Ambur", "state": "Tamil Nadu", "approx_lat": 12.7949, "approx_lng": 78.7166},
        "category": "Leather Goods", "products": ["Finished luxury leather", "Formal shoes", "Leather garments"],
        "major_trading_partners": ["Europe (Italy, UK)", "USA", "Global luxury brands (Hugo Boss, Clarks, Zara)"],
        "business_size_approx": "Accounts for nearly 40% of India's leather exports. Massive scale.",
        "major_players": ["Farida Group", "KH Exports", "Florence Shoe", "Shafeeq Shadeeq"],
        "cluster_synergies": "Highest environmental tanning compliance in India (Zero Liquid Discharge). Huge female workforce integration in stitching.",
        "year_of_existence_origin": "Late 19th Century (Established by local Nawab dynasties and British trade)"
    },
    {
        "id": "cluster_035", "name": "Varanasi Handloom Silk Cluster",
        "location": {"city": "Varanasi", "state": "Uttar Pradesh", "approx_lat": 25.3176, "approx_lng": 82.9739},
        "category": "Handlooms & Textiles", "products": ["Banarasi silk sarees", "Brocades", "Stoles"],
        "major_trading_partners": ["Domestic Weddings Market", "Middle East", "USA Diaspora"],
        "business_size_approx": "₹5,000 Crores, ~100,000+ weavers",
        "major_players": ["Taj Estate", "Local Master Weavers (Gaddidars)"],
        "cluster_synergies": "The intricate jacquard designs are a synchronized dance between Hindu traders/financiers (Gaddidars) and Muslim Ansari weaving communities.",
        "year_of_existence_origin": "Antiquity (Mentioned in Rig Veda, perfected in Mughal era)"
    },
    {
        "id": "cluster_036", "name": "Indore Poha & Food Processing Cluster",
        "location": {"city": "Indore", "state": "Madhya Pradesh", "approx_lat": 22.7196, "approx_lng": 75.8577},
        "category": "Food Processing", "products": ["Poha (Flattened rice)", "Namkeen/Snacks", "Soya products"],
        "major_trading_partners": ["Domestic (Pan-India)", "USA/Canada/UAE (NRI Exports)"],
        "business_size_approx": "₹3,000+ Crores for traditional snacks, produces highest Poha volume in India.",
        "major_players": ["Pratap Snacks (Yellow Diamond)", "Haldiram's (local plants)", "Om Namkeen"],
        "cluster_synergies": "Sitting centrally in India's agricultural belt (Malwa). Soya bean farming boom translated into oil and snack processing wealth. Highly automated MSMEs.",
        "year_of_existence_origin": "1970s (Modernized from traditional recipes)"
    },
    {
        "id": "cluster_037", "name": "Pithampur Auto Cluster (Detroit of India)",
        "location": {"city": "Pithampur", "state": "Madhya Pradesh", "approx_lat": 22.6133, "approx_lng": 75.6738},
        "category": "Automotive Engineering", "products": ["Commercial vehicles", "Two-wheelers", "Tractors", "Auto parts"],
        "major_trading_partners": ["Africa", "Latin America", "Domestic"],
        "business_size_approx": "Mega SEZ hub, housing dozens of massive OEM plants.",
        "major_players": ["Volvo-Eicher (VECV)", "Force Motors", "Mahindra", "Bridgestone", "Bajaj Auto"],
        "cluster_synergies": "Central geographic location makes logistics/distribution to North & South India optimally cheap. SEZ benefits (NATRAX testing track presence).",
        "year_of_existence_origin": "1980s"
    },
    {
        "id": "cluster_038", "name": "Pali & Balotra Textiles Processing",
        "location": {"city": "Pali", "state": "Rajasthan", "approx_lat": 25.7711, "approx_lng": 73.3234},
        "category": "Textiles (Dyeing & Printing)", "products": ["Cotton printed fabrics", "Rubia", "Dress materials"],
        "major_trading_partners": ["African markets (Kangas)", "Domestic (Women's ethnic wear)"],
        "business_size_approx": "Hundreds of dyeing units, multi-thousand crore turnover.",
        "major_players": ["Maharaja Shree Umaid Mills", "Local Processing MSMEs"],
        "cluster_synergies": "Traditionally drawn by the dry weather and Luni river water. Moved heavily into low-cost rotary printing for mass-market apparel. Overturned environmental hurdles slowly.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_039", "name": "Karur Home Textiles Cluster",
        "location": {"city": "Karur", "state": "Tamil Nadu", "approx_lat": 10.9601, "approx_lng": 78.0766},
        "category": "Textiles & Home Furnishing", "products": ["Table linen", "Curtains", "Cushion covers", "Kitchen textiles"],
        "major_trading_partners": ["USA (Target, Walmart)", "EU (IKEA)", "Australia"],
        "business_size_approx": "₹6,000+ Crore exports. Very high export intensity.",
        "major_players": ["Asian Fabricx", "Sree Santhosh Garments", "Hundreds of mid-sized 100% EOUs"],
        "cluster_synergies": "Massive backward integration of handlooms converting to auto-looms. Strong design and sampling labs tailored entirely to Western homeware tastes.",
        "year_of_existence_origin": "Post-1980s (Shifted from domestic weaving to aggressive export)"
    },
    {
        "id": "cluster_040", "name": "Bhubaneswar IT & Seafood Cluster",
        "location": {"city": "Bhubaneswar", "state": "Odisha", "approx_lat": 20.2961, "approx_lng": 85.8245},
        "category": "IT / Food Processing", "products": ["Marine products (Prawns/Shrimp)", "IT Services"],
        "major_trading_partners": ["Japan (Seafood)", "USA (IT & Seafood)", "Europe"],
        "business_size_approx": "Fast-growing hub. Seafood exports alone over ₹3,000 Crores.",
        "major_players": ["Falcon Marine Exports", "TCS/Infosys (IT)"],
        "cluster_synergies": "Abundant aquaculture along the Chilika coast funneled into modern processing/freezing SEZs near the capital.",
        "year_of_existence_origin": "1990s (Modernized heavily in 2000s)"
    },
    {
        "id": "cluster_041", "name": "Solapur Terry Towel Cluster",
        "location": {"city": "Solapur", "state": "Maharashtra", "approx_lat": 17.6599, "approx_lng": 75.9064},
        "category": "Textiles", "products": ["Terry Towels", "Jacquard Chaddars (Blankets)"],
        "major_trading_partners": ["USA", "Europe", "Domestic Hospitality"],
        "business_size_approx": "₹5,000 Crores, India's largest localized towel weaving hub.",
        "major_players": ["Laxmi Vishnu (historic)", "Various local MSME exporters (e.g. Pulgam)"],
        "cluster_synergies": "Powerloom weavers (mostly Padmashali immigrant community from Telangana/Andhra). GI Tag status for the famed Solapur Chaddar.",
        "year_of_existence_origin": "1950s (Post-independence immigrant influx driving weaving)"
    },
    {
        "id": "cluster_042", "name": "Batala Machine Tools & Foundry",
        "location": {"city": "Batala", "state": "Punjab", "approx_lat": 31.8186, "approx_lng": 75.2028},
        "category": "Engineering", "products": ["Lathe machines", "Shapers", "Cast iron agricultural implements", "Chaff cutters"],
        "major_trading_partners": ["Domestic Agriculture", "Nepal", "Bangladesh"],
        "business_size_approx": "Over 1500 MSME units (historical decline, but still a vital agro-engineering base).",
        "major_players": ["Atlas Machines", "Local SME foundries"],
        "cluster_synergies": "Historically driven by local agricultural needs of Punjab/Haryana ('Green Revolution' hardware backbone). Heavy casting expertise passed down locally.",
        "year_of_existence_origin": "1930s (Started with repairing agro-tools)"
    },
    {
        "id": "cluster_043", "name": "Channapatna Toys Cluster",
        "location": {"city": "Channapatna", "state": "Karnataka", "approx_lat": 12.6518, "approx_lng": 77.2089},
        "category": "Handicrafts", "products": ["Wooden toys", "Lacquerware", "Educational puzzles"],
        "major_trading_partners": ["Domestic (E-commerce)", "Europe (Niche Organic/Safe Toys)"],
        "business_size_approx": "Hundreds of artisan families; multi-crore turnover bolstered by GI Tag.",
        "major_players": ["KSHD Corp outlets", "Maya Organic", "Local artisan societies"],
        "cluster_synergies": "Sustainably sourced soft ivory-wood (Aale Mara). Safe organic vegetable dyes used (perfect for child-safety compliance globally).",
        "year_of_existence_origin": "18th Century (Patronized by Tipu Sultan who brought Persian artisans)"
    },
    {
        "id": "cluster_044", "name": "Visakhapatnam Pharma & Steel Hub",
        "location": {"city": "Visakhapatnam", "state": "Andhra Pradesh", "approx_lat": 17.6868, "approx_lng": 83.2185},
        "category": "Heavy Industry & Pharma", "products": ["Steel plates", "APIs (Pharma)", "Marine exports"],
        "major_trading_partners": ["USA", "Europe", "Southeast Asia"],
        "business_size_approx": "Jawaharlal Nehru Pharma City (JNPC) alone houses 100+ pharma units. Multi-billion dollar zone.",
        "major_players": ["RINL (Vizag Steel)", "Aurobindo Pharma", "Divi's Labs", "Eisai"],
        "cluster_synergies": "JNPC provides massive shared affluent treatment systems. Directly adjacent to a deep-water port reducing bulk import/export overheads massively.",
        "year_of_existence_origin": "1970s (Steel plant), 2000s (Pharma City)"
    },
    {
        "id": "cluster_045", "name": "Hyderabad Genome Valley & Pharma Hub",
        "location": {"city": "Hyderabad", "state": "Telangana", "approx_lat": 17.3850, "approx_lng": 78.4867},
        "category": "Pharmaceuticals & Biotech", "products": ["Vaccines", "Bulk Drugs", "Biologics"],
        "major_trading_partners": ["Global (Supplies ~30% of global vaccines)"],
        "business_size_approx": "Mega Cluster, ~$15+ Billion output.",
        "major_players": ["Bharat Biotech", "Dr. Reddy's", "Biological E", "Novartis", "Aurobindo"],
        "cluster_synergies": "Agglomeration of top-tier research talent, global funding, BSL-3 compliant facilities, and massive plug-and-play R&D parks (Genome Valley).",
        "year_of_existence_origin": "1990s (IDPL provided initial ecosystem, boomed in 2000s)"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"

try:
    with open(file_path, "r", encoding="utf-8") as f:
        existing_data = json.load(f)
except FileNotFoundError:
    existing_data = []

existing_data.extend(new_clusters)

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)

print(f"Successfully added {len(new_clusters)} clusters. Total is now {len(existing_data)}.")
