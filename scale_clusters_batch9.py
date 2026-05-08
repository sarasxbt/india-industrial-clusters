import json

new_clusters = [
    {
        "id": "cluster_211", "name": "Amritsar Textiles & Food Cluster",
        "location": {"city": "Amritsar", "state": "Punjab", "approx_lat": 31.6340, "approx_lng": 74.8723},
        "category": "Textiles & Food Processing", "products": ["Woolen shawls", "Phulkari embroidery", "Amritsari Papad & Wadian", "Textiles"],
        "major_trading_partners": ["UK", "USA", "Middle East (food)", "Domestic"],
        "business_size_approx": "₹5,000+ Crores combined. Major NRI export market for Punjabi food.",
        "major_players": ["OSM Shawls", "Local Phulkari cooperatives", "Vakil Sons (food)"],
        "cluster_synergies": "Golden Temple drives massive pilgrimage economy (langar needs). NRI diaspora demand for authentic Punjabi foods creates strong food processing ecosystem. Wagah border proximity.",
        "year_of_existence_origin": "16th Century (Founded by Guru Ram Das)"
    },
    {
        "id": "cluster_212", "name": "Mohali IT & Pharma Cluster",
        "location": {"city": "Mohali (SAS Nagar)", "state": "Punjab", "approx_lat": 30.7046, "approx_lng": 76.7179},
        "category": "IT & Pharmaceuticals", "products": ["IT services", "Pharma formulations", "Biotech"],
        "major_trading_partners": ["Global (IT)", "USA/Europe (pharma)"],
        "business_size_approx": "₹15,000+ Crores. Chandigarh-Mohali is Punjab's fastest growing IT hub.",
        "major_players": ["Infosys BPO", "Quark Media", "Panacea Biotec", "Sun Pharma (R&D)"],
        "cluster_synergies": "Planned industrial city adjacent to Chandigarh. PSIEC and PSEZ industrial estates. Punjab's first IT Park. Panjab University talent pool. Dense pharma corridor towards Baddi.",
        "year_of_existence_origin": "1990s (IT Park). Pharma: 1980s."
    },
    {
        "id": "cluster_213", "name": "Patiala Pharma & Tractor Cluster",
        "location": {"city": "Patiala", "state": "Punjab", "approx_lat": 30.3398, "approx_lng": 76.3869},
        "category": "Pharmaceuticals & Engineering", "products": ["Pharma formulations", "Tractors", "Agricultural machinery"],
        "major_trading_partners": ["Africa (pharma)", "Domestic agriculture (tractors)"],
        "business_size_approx": "₹10,000+ Crores.",
        "major_players": ["EICHER (tractor plant historical)", "SML Isuzu (Ropar nearby)", "Various pharma MSME units"],
        "cluster_synergies": "Punjab's agricultural engineering needs drove heavy investment in tractor/farm machinery. PSIEC industrial estates. Thapar Group (Patiala-origin) industrial legacy in engineering.",
        "year_of_existence_origin": "1940s"
    },
    {
        "id": "cluster_214", "name": "Moga Dairy & Food Processing Cluster",
        "location": {"city": "Moga", "state": "Punjab", "approx_lat": 30.8197, "approx_lng": 75.1732},
        "category": "Dairy & Food Processing", "products": ["Milk powder", "Butter", "Cheese", "Infant formula"],
        "major_trading_partners": ["Global (infant formula)", "Domestic (dairy products)"],
        "business_size_approx": "₹8,000+ Crores. Nestle Moga is India's largest dairy factory.",
        "major_players": ["Nestle India (Moga plant — LARGEST single food factory in India)", "Punjab Milk Fed (Verka)"],
        "cluster_synergies": "Punjab's Green Revolution-era dairy expansion. Moga was chosen by Nestle in 1961 for its milk surplus. Nestle Moga processes 1M litres milk/day. Punjab's Verka cooperative complements.",
        "year_of_existence_origin": "1961 (Nestle established)"
    },
    {
        "id": "cluster_215", "name": "Hoshiarpur Furniture & Footwear Cluster",
        "location": {"city": "Hoshiarpur", "state": "Punjab", "approx_lat": 31.5344, "approx_lng": 75.9117},
        "category": "Furniture & Leather", "products": ["Wooden furniture", "Sports shoes", "Leather footwear"],
        "major_trading_partners": ["Domestic", "Middle East", "Domestic NCR market"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["Local MSME woodcraft units", "Phoenix (footwear)"],
        "cluster_synergies": "Sub-mountain Shivalik zone provides Sheesham timber access. Traditional woodworking community. Growing footwear cluster from Ludhiana spillover.",
        "year_of_existence_origin": "1950s"
    },
    {
        "id": "cluster_216", "name": "Kapurthala Railway Wagon Cluster",
        "location": {"city": "Kapurthala", "state": "Punjab", "approx_lat": 31.3780, "approx_lng": 75.3800},
        "category": "Railway Equipment", "products": ["Railway passenger coaches", "Wagons", "Rail components"],
        "major_trading_partners": ["Indian Railways (domestic)"],
        "business_size_approx": "₹8,000+ Crores. Rail Coach Factory Kapurthala is India's largest coach factory.",
        "major_players": ["Rail Coach Factory (RCF) Kapurthala", "Ancillary MSMEs"],
        "cluster_synergies": "RCF Kapurthala produces 2,000+ coaches/year. Entire ancillary ecosystem of seating, glass, AC, upholstery MSMEs clustered around RCF. Key feeder for Indian Railways modernization.",
        "year_of_existence_origin": "1986 (RCF established)"
    },
    {
        "id": "cluster_217", "name": "Patan Patola Silk Cluster",
        "location": {"city": "Patan", "state": "Gujarat", "approx_lat": 23.8493, "approx_lng": 72.1266},
        "category": "Premium Handloom Textiles", "products": ["Patola double-ikat silk sarees"],
        "major_trading_partners": ["Indonesia (royal families)", "Japan", "USA", "Europe (high-end collectors)"],
        "business_size_approx": "₹200 Crores. Niche ultra-premium — one saree costs ₹1-15 lakhs.",
        "major_players": ["Salvi family (one of last 3 master families)", "Patan Patola Heritage (museum)"],
        "cluster_synergies": "Double ikat (warp + weft pre-dyed before weaving) — world's most complex weaving technique. Takes 6 months–1 year per saree. Only 3 master artisan families in the world maintain this skill.",
        "year_of_existence_origin": "12th Century (Solanki dynasty patronage)"
    },
    {
        "id": "cluster_218", "name": "Kutch Handicrafts & Rann Tourism Cluster",
        "location": {"city": "Bhuj/Kutch", "state": "Gujarat", "approx_lat": 23.2420, "approx_lng": 69.6669},
        "category": "Handicrafts & Tourism", "products": ["Kutchi embroidery", "Ajrakh block print", "Rogan art", "Rann Utsav tourism"],
        "major_trading_partners": ["USA", "Europe", "Japan", "Domestic high-end buyers"],
        "business_size_approx": "₹3,000 Crores. Rann Utsav contributes ₹500+ Crores/season.",
        "major_players": ["Kala Raksha Vidhyalay", "Shrujan Trust", "Kutch Craft Cooperatives"],
        "cluster_synergies": "30+ distinct craft traditions survive in Kutch (Banni embroidery, Rogan, weaving). Post-2001 earthquake reconstruction paradoxically boosted craft identity and institutional support.",
        "year_of_existence_origin": "3rd Millennium BC (Harappan). Tourism: 2005."
    },
    {
        "id": "cluster_219", "name": "Bharuch-Dahej Petrochemical Cluster",
        "location": {"city": "Dahej/Bharuch", "state": "Gujarat", "approx_lat": 21.7051, "approx_lng": 72.5551},
        "category": "Petrochemicals & Chemicals", "products": ["Ethylene", "Propylene", "PVC", "MEG", "LNG", "LPG"],
        "major_trading_partners": ["Middle East (LNG imports)", "Global chemical buyers"],
        "business_size_approx": "₹1,00,000+ Crores investment zone. India's largest petrochemical hub.",
        "major_players": ["ONGC Petro additions (OPaL)", "GAIL (LNG terminal)", "BASF India", "INEOS Styrolution", "IOCL"],
        "cluster_synergies": "Dahej LNG terminal (India's 2nd largest) feeds the entire Gujarat-Rajasthan-MP gas grid. OPaL (India's largest petrochemical complex) integrated with ONGC's C2-C3 feedstock. PCPIR Dahej designated under national petrochemical policy.",
        "year_of_existence_origin": "2000s (PCPIR Dahej)"
    },
    {
        "id": "cluster_220", "name": "Mehsana Dairy & Pharma Cluster",
        "location": {"city": "Mehsana", "state": "Gujarat", "approx_lat": 23.5979, "approx_lng": 72.3714},
        "category": "Dairy & Pharmaceuticals", "products": ["Milk powder", "Butter", "Cheese", "Generic pharma"],
        "major_trading_partners": ["Global dairy buyers", "USA/EU (pharma)"],
        "business_size_approx": "₹15,000+ Crores. GCMMF (Amul) Mehsana is Amul's largest dairy plant.",
        "major_players": ["GCMMF (Amul) Mehsana plant", "Cadila Pharma (Zydus Lifesciences, Moraiya nearby)", "Sun Pharma (units)"],
        "cluster_synergies": "Mehsana's milk cooperatives feed Amul's largest processing facility. White Revolution epicenter. GIDC Kadi (nearby) pharma estate with 100+ drug manufacturers.",
        "year_of_existence_origin": "1965 (GCMMF-Amul expansion)"
    },
    {
        "id": "cluster_221", "name": "Junagadh Groundnut & Agro Cluster",
        "location": {"city": "Junagadh", "state": "Gujarat", "approx_lat": 21.5222, "approx_lng": 70.4580},
        "category": "Agri-Processing", "products": ["Groundnut (peanuts)", "Groundnut oil", "Groundnut cake", "Mango (Kesar/GIR)"],
        "major_trading_partners": ["China (groundnut cake)", "Europe (groundnut oil)", "Middle East"],
        "business_size_approx": "₹5,000+ Crores. Saurashtra is India's largest groundnut growing region.",
        "major_players": ["Adani Wilmar (Fortune Oil - sourcing)", "Local solvent extraction plants"],
        "cluster_synergies": "Saurashtra's unique sandy soil produces Bold groundnut variety (premium globally). GIR Kesar mango has GI tag. Junagadh Agriculture University drives seed innovation.",
        "year_of_existence_origin": "1920s"
    },
    {
        "id": "cluster_222", "name": "Porbandar Cement & Marine Cluster",
        "location": {"city": "Porbandar", "state": "Gujarat", "approx_lat": 21.6417, "approx_lng": 69.6293},
        "category": "Cement & Marine Products", "products": ["White cement", "Grey cement", "Fish meal", "Sea cucumber"],
        "major_trading_partners": ["Middle East (white cement)", "Southeast Asia (marine)"],
        "business_size_approx": "₹3,000 Crores.",
        "major_players": ["JK White Cement (Gotan/Porbandar)", "Local fishing cooperatives"],
        "cluster_synergies": "Saurashtra coast limestone suitable for white cement (scarce globally). Port access for limestone and clinker export. Arabian Sea fish stock creates marine processing cluster.",
        "year_of_existence_origin": "1970s (cement)"
    },
    {
        "id": "cluster_223", "name": "Surendranagar Cotton & Salt Cluster",
        "location": {"city": "Surendranagar", "state": "Gujarat", "approx_lat": 22.7272, "approx_lng": 71.6479},
        "category": "Cotton & Salt", "products": ["Cotton (Sankar-6 variety)", "Industrial salt", "Kani cotton fabrics"],
        "major_trading_partners": ["China (raw cotton)", "Domestic (salt to chlor-alkali industry)"],
        "business_size_approx": "₹8,000 Crores combined.",
        "major_players": ["Local ginning/pressing units", "Tata Chemicals (Mithapur salt downstream)"],
        "cluster_synergies": "Halvad-Wadhwan salt flats of Little Rann. Sankar-6 extra-long staple cotton commands premium. Proximity to Surat diamond and Bhilwara textile markets for raw cotton supply.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_224", "name": "Bhavnagar Ship Recycling & Engineering",
        "location": {"city": "Bhavnagar", "state": "Gujarat", "approx_lat": 21.7645, "approx_lng": 72.1519},
        "category": "Ship Recycling & Engineering", "products": ["Scrap steel/iron", "Marine equipment (reclaimed)", "Forgings"],
        "major_trading_partners": ["Domestic re-rolling mills", "Global ship owners (for recycling)"],
        "business_size_approx": "₹25,000 Crores. Alang-Sosiya is world's largest shipbreaking cluster.",
        "major_players": ["Shree Ram Group", "Priya Blue Industries", "HRK Metal Industries"],
        "cluster_synergies": "Unique 10-meter tidal range on Bhavnagar coast allows ships to beach naturally. IHM (Institute of Hotel Management) overlap with port hospitality. RE-rolling mills in Bhavnagar city consume Alang scrap.",
        "year_of_existence_origin": "1982 (After first ship beached at Alang accidentally)"
    },
    {
        "id": "cluster_225", "name": "Sabarkantha Ceramic & Pharma Cluster",
        "location": {"city": "Himmatnagar/Sabarkantha", "state": "Gujarat", "approx_lat": 23.5996, "approx_lng": 72.9660},
        "category": "Ceramics & Pharmaceuticals", "products": ["Vitrified tiles", "Pharma intermediates", "Rubber goods"],
        "major_trading_partners": ["Domestic (tiles)", "USA/EU (pharma intermediates)"],
        "business_size_approx": "₹5,000+ Crores.",
        "major_players": ["Orient Bell (plant)", "Aarti Industries (units)", "Local GIDC pharma MSMEs"],
        "cluster_synergies": "GIDC Umargam and Dediyapada estates. NH-48 corridor to Ahmedabad-Vadodara expressway reduces logistics cost. Proximity to Vadodara chemical cluster creates raw material synergy.",
        "year_of_existence_origin": "1980s"
    },
    {
        "id": "cluster_226", "name": "Anand Dairy & Agri-Biotech Cluster",
        "location": {"city": "Anand", "state": "Gujarat", "approx_lat": 22.5645, "approx_lng": 72.9289},
        "category": "Dairy & Agriculture", "products": ["Milk & milk products", "Agricultural seeds", "Veterinary medicines"],
        "major_trading_partners": ["Global (Amul brand)", "Domestic"],
        "business_size_approx": "₹80,000+ Crores (Amul network). India's 'Milk Capital'.",
        "major_players": ["GCMMF (Amul HQ)", "NDDB (National Dairy Development Board)", "AAU (Anand Agriculture University)"],
        "cluster_synergies": "Anand is birthplace of India's 'White Revolution' (Dr Verghese Kurien). NDDB headquartered here replicates cooperative model. AAU drives agri-biotech research. Amul's HQ creates global supply chain.",
        "year_of_existence_origin": "1946 (Kaira District Cooperative Milk Producers' Union)"
    },
    {
        "id": "cluster_227", "name": "Gurugram IT, Auto & Aviation Cluster",
        "location": {"city": "Gurugram", "state": "Haryana", "approx_lat": 28.4595, "approx_lng": 77.0266},
        "category": "IT, Automotive & Aviation", "products": ["IT/BPO services", "Passenger cars", "Aviation services (IGI Airport hub)"],
        "major_trading_partners": ["Global (IT/BPO)", "Domestic/Global (Maruti)"],
        "business_size_approx": "₹3,00,000+ Crores IT economy. Maruti Suzuki alone ~₹1,00,000 Crores turnover.",
        "major_players": ["Maruti Suzuki (Manesar)", "DLF", "Genpact (HQ)", "American Express India", "IndiGo Airlines (HQ)"],
        "cluster_synergies": "IGI Airport proximity for aviation and IT exports. Manesar SEZ hosts Maruti's largest plant (world's largest car factory). DLF-developed corporate campuses created Asia's largest office space concentration.",
        "year_of_existence_origin": "1990s (IT). 1983 (Maruti Suzuki Manesar plant)."
    },
    {
        "id": "cluster_228", "name": "Manesar Auto & Electronics Cluster",
        "location": {"city": "Manesar", "state": "Haryana", "approx_lat": 28.3592, "approx_lng": 76.9395},
        "category": "Automotive & Electronics", "products": ["Passenger cars", "Two-wheelers", "Electronic components"],
        "major_trading_partners": ["Global (Maruti Suzuki)", "Domestic"],
        "business_size_approx": "₹80,000+ Crores. India's largest single-location car manufacturing hub.",
        "major_players": ["Maruti Suzuki (India's largest car factory)", "Hero MotoCorp (R&D)", "Harley Davidson India"],
        "cluster_synergies": "IMT Manesar (Investment Manufacturing Township) planned industrial zone. Maruti's 900,000 cars/year from Manesar plant. Dense Tier 1/2 suppliers co-located in HSIIDC estates.",
        "year_of_existence_origin": "2006 (IMT Manesar)"
    },
    {
        "id": "cluster_229", "name": "Karnal Basmati Rice & Dairy Cluster",
        "location": {"city": "Karnal", "state": "Haryana", "approx_lat": 29.6857, "approx_lng": 76.9905},
        "category": "Agri-Processing", "products": ["Basmati rice (1121 variety)", "Milk & dairy products", "Wheat flour"],
        "major_trading_partners": ["Middle East (Basmati)", "Iran", "Saudi Arabia", "EU"],
        "business_size_approx": "₹20,000+ Crores. Karnal is world's Basmati rice export capital.",
        "major_players": ["KRBL (India Gate Basmati — world's largest basmati company)", "LT Foods", "National Dairy Research Institute (NDRI, HQ Karnal)"],
        "cluster_synergies": "Haryana-Punjab Basmati belt exports to Middle East. NDRI (India's premier dairy R&D institute) anchors dairy innovation. 1121 Pusa Basmati (longest grain variety) developed at KARNAL's research station.",
        "year_of_existence_origin": "Pre-independence (Basmati). NDRI: 1955."
    },
    {
        "id": "cluster_230", "name": "Yamunanagar Paper & Plywood Cluster",
        "location": {"city": "Yamunanagar", "state": "Haryana", "approx_lat": 30.1290, "approx_lng": 77.2674},
        "category": "Paper & Wood Products", "products": ["Newsprint", "Writing paper", "Plywood", "Sugar"],
        "major_trading_partners": ["Domestic (paper & plywood)", "Middle East (sugar)"],
        "business_size_approx": "₹6,000 Crores. India's largest plywood manufacturing hub.",
        "major_players": ["Hindustan Paper Corp", "Century Plyboards", "Greenply (units)"],
        "cluster_synergies": "Yamuna River provides abundant paper mill process water. Timber from UP Terai zone. 60%+ of India's plywood is manufactured in Yamunanagar-Ambala corridor.",
        "year_of_existence_origin": "1947 (post-partition industrial zone)"
    },
    {
        "id": "cluster_231", "name": "Rewari-Dharuhera Auto Components Cluster",
        "location": {"city": "Rewari", "state": "Haryana", "approx_lat": 28.1960, "approx_lng": 76.6178},
        "category": "Automotive Components", "products": ["Two-wheeler frames", "Metal stampings", "Brake assemblies"],
        "major_trading_partners": ["Hero MotoCorp", "Honda Motorcycles", "Maruti Suzuki"],
        "business_size_approx": "₹10,000+ Crores.",
        "major_players": ["Hero MotoCorp (Dharuhera — largest two-wheeler plant in world)", "Rockman Industries", "JBM Group"],
        "cluster_synergies": "Hero MotoCorp's Dharuhera plant builds 6,000 motorcycles/day — world's highest volume two-wheeler plant. NH-48 connects to Delhi and Jaipur for quick Tier 1/2 delivery.",
        "year_of_existence_origin": "1983 (Hero-Honda establishment)"
    },
    {
        "id": "cluster_232", "name": "Sonipat Tractor & FMCG Cluster",
        "location": {"city": "Sonipat", "state": "Haryana", "approx_lat": 28.9931, "approx_lng": 77.0151},
        "category": "Engineering & FMCG", "products": ["Tractors", "Auto parts", "Ketchup/sauces", "FMCG goods"],
        "major_trading_partners": ["Domestic (tractors)", "Middle East (FMCG)"],
        "business_size_approx": "₹12,000+ Crores combined.",
        "major_players": ["Escorts Kubota (Faridabad-Sonipat)", "Nestle (Murthal plant)", "HUL (plant)"],
        "cluster_synergies": "NH-44 (Delhi-Chandigarh highway) corridor drives FMCG distribution. Industrial Model Township (IMT) Sonipat. HSIIDC estates attract FMCG and auto co-location.",
        "year_of_existence_origin": "1990s"
    },
    {
        "id": "cluster_233", "name": "Ludhiana Hosiery & Knitwear Deep Cluster",
        "location": {"city": "Ludhiana", "state": "Punjab", "approx_lat": 30.9010, "approx_lng": 75.8523},
        "category": "Textiles & Knitwear", "products": ["Woolen knitwear", "Acrylic sweaters", "Thermal wear"],
        "major_trading_partners": ["Middle East", "Russia", "Domestic (all India)"],
        "business_size_approx": "₹15,000 Crores. Produces 95% of India's knitwear.",
        "major_players": ["Monte Carlo Fashions", "Vardhman Textiles", "Nahar Industrial Enterprises"],
        "cluster_synergies": "Ludhiana's 'Sweater City' identity — covers 3 sq km of dense dyeing, knitting, linking, and finishing units. Cold weather demand drives production from Aug-Jan. New machines (Shima Seiki) improving automation.",
        "year_of_existence_origin": "1920s"
    },
    {
        "id": "cluster_234", "name": "Pithampur SEZ Auto Deep Cluster",
        "location": {"city": "Pithampur", "state": "Madhya Pradesh", "approx_lat": 22.6133, "approx_lng": 75.6738},
        "category": "Automotive Engineering", "products": ["Heavy trucks", "Light vehicles", "Tyres", "Transmission systems"],
        "major_trading_partners": ["Africa", "Latin America", "Middle East (heavy trucks)"],
        "business_size_approx": "₹30,000 Crores. 'Detroit of Central India'.",
        "major_players": ["VECV (Volvo-Eicher)", "Force Motors", "Bridgestone Tyres", "Exide Industries"],
        "cluster_synergies": "Pithampur-Mhow-Indore industrial triangle. NATRAX (National Automotive Test Tracks) facility. Central India's geographic advantage minimizes per-unit road distribution cost. IIM Indore management talent.",
        "year_of_existence_origin": "1983 (Force Motors established here)"
    },
    {
        "id": "cluster_235", "name": "Kolhapur Sugar & Jaggery Cluster",
        "location": {"city": "Kolhapur", "state": "Maharashtra", "approx_lat": 16.7050, "approx_lng": 74.2433},
        "category": "Agri-Processing", "products": ["Sugar", "Organic jaggery", "Ethanol"],
        "major_trading_partners": ["Domestic (jaggery)", "Middle East & Asia (organic jaggery export)"],
        "business_size_approx": "₹10,000+ Crores. Maharashtra is India's 2nd largest sugar producer.",
        "major_players": ["Shahu SSK Cooperative Sugar Factory", "Datta Sugar Factory", "Warana Cooperative"],
        "cluster_synergies": "Krishna-Panchganga irrigation system enables two sugarcane crops. Cooperative sugar mills model (some 100+ years old). Kolhapuri 'gurr' (jaggery) has unique flavor, commanding organic export premium.",
        "year_of_existence_origin": "1912 (First cooperative sugar factory)"
    },
    {
        "id": "cluster_236", "name": "Nashik Pharmaceutical Cluster",
        "location": {"city": "Nashik", "state": "Maharashtra", "approx_lat": 19.9975, "approx_lng": 73.7898},
        "category": "Pharmaceuticals", "products": ["Bulk drugs (APIs)", "Formulations", "Contract manufacturing"],
        "major_trading_partners": ["USA", "EU", "Africa", "Latin America"],
        "business_size_approx": "₹15,000+ Crores. One of Maharashtra's leading pharma clusters.",
        "major_players": ["Amrutanjan Health Care", "Cipla (units)", "Glenmark Pharma (HQ nearby)", "Lupin units"],
        "cluster_synergies": "MIDC Satpur/Ambad industrial estates. Nashik's MIDC is one of Maharashtra's largest. Nashik-Pune Expressway. Godavari river provides pharma process water.",
        "year_of_existence_origin": "1990s (MIDC expansion)"
    },
    {
        "id": "cluster_237", "name": "Raigad-Thane Chemical Cluster",
        "location": {"city": "Raigad/Taloja", "state": "Maharashtra", "approx_lat": 19.0167, "approx_lng": 73.1333},
        "category": "Chemicals & Petrochemicals", "products": ["Specialty chemicals", "Agrochemicals", "Polymers", "Adhesives"],
        "major_trading_partners": ["Global chemical buyers", "Domestic industrial market"],
        "business_size_approx": "₹30,000+ Crores. MIDC Taloja one of Asia's largest chemical estates.",
        "major_players": ["Pidilite Industries (Fevicol - HQ in Mumbai)", "Aarti Industries", "Supreme Petrochem", "HOCL"],
        "cluster_synergies": "Taloja MIDC adjacent to Nhava Sheva/JNPT port for import/export. Proximity to Mumbai financial market for capital access. Dense specialty chemical ecosystem.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_238", "name": "Amravati Cotton & Soybean Cluster",
        "location": {"city": "Amravati", "state": "Maharashtra", "approx_lat": 20.9320, "approx_lng": 77.7523},
        "category": "Agri-Processing", "products": ["Cotton lint", "Soybean oil", "Soya meal"],
        "major_trading_partners": ["China (cotton)", "Southeast Asia (soya)", "Domestic textile mills"],
        "business_size_approx": "₹8,000+ Crores. Vidharbha cotton belt.",
        "major_players": ["Ruchi Soya (now Patanjali Foods)", "Local ginning press operators", "Maharashtra Cotton Federation"],
        "cluster_synergies": "Vidharbha's black cotton soil (regur) produces world-class Bt cotton. Soybean crop rotation drives solvent extraction plants. One of India's most distressed yet productive agricultural clusters (farmer challenge).",
        "year_of_existence_origin": "Pre-independence (cotton). Soya: 1990s."
    },
    {
        "id": "cluster_239", "name": "Sri City Multi-Product Industrial Cluster (AP)",
        "location": {"city": "Chittoor/Sri City", "state": "Andhra Pradesh", "approx_lat": 13.4200, "approx_lng": 79.8000},
        "category": "Multi-Product Industrial Zone", "products": ["Electric vehicles", "Consumer durables", "Pharma", "FMCG", "IT"],
        "major_trading_partners": ["USA", "Japan", "Europe (global MNC supply chains)"],
        "business_size_approx": "₹30,000+ Crores investment committed. 200+ global MNC tenants.",
        "major_players": ["Kia Motors India", "Colgate-Palmolive", "PepsiCo", "Isuzu Motors", "Cadbury (Mondelez)"],
        "cluster_synergies": "400-km² planned industrial township between Chennai and Bengaluru. Equidistant from Bengaluru Airport and Chennai Port. Single-window clearance model attracted marquee global MNCs.",
        "year_of_existence_origin": "2008"
    },
    {
        "id": "cluster_240", "name": "Krishnapatnam Port Industrial Cluster (AP)",
        "location": {"city": "Krishnapatnam/Nellore", "state": "Andhra Pradesh", "approx_lat": 14.2612, "approx_lng": 80.1156},
        "category": "Port & Industrial", "products": ["Thermal power", "Iron ore handling", "Fertilizers", "Bulk cargo"],
        "major_trading_partners": ["Australia (coal)", "Global dry bulk shippers"],
        "business_size_approx": "₹20,000+ Crores. One of India's largest private ports.",
        "major_players": ["Adani Krishnapatnam Port", "Thermal Power Corp (APGENCO)", "NSPCL"],
        "cluster_synergies": "Dedicated 4-lane corridor to NH-16. Deepwater port handles cape-size vessels. Proximity to Nellore shrimp SEZ creates food-port synergy. AP power plants co-located for direct coal import.",
        "year_of_existence_origin": "2008"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
