import json
import os

new_clusters = [
    {
        "id": "cluster_071", "name": "Ichalkaranji Powerloom Cluster",
        "location": {"city": "Ichalkaranji", "state": "Maharashtra", "approx_lat": 16.6921, "approx_lng": 74.4590},
        "category": "Textiles", "products": ["Cotton & polyester grey fabric", "Saree fabrics", "Dress materials"],
        "major_trading_partners": ["Domestic (Maharashtra, UP, AP)", "Middle East"],
        "business_size_approx": "₹10,000+ Crores. 4th largest powerloom cluster in India, ~1.5 lakh looms",
        "major_players": ["ICL (Ichalkaranji Textiles)", "Local MSME weavers"],
        "cluster_synergies": "Labour-intensive weaving supported by Kolhapur & Sangli ancillary industries. Historically strong cooperative structure.",
        "year_of_existence_origin": "1950s"
    },
    {
        "id": "cluster_072", "name": "Erode Turmeric & Textile Cluster",
        "location": {"city": "Erode", "state": "Tamil Nadu", "approx_lat": 11.3410, "approx_lng": 77.7172},
        "category": "Agri-Commodities & Textiles", "products": ["Turmeric (raw & processed)", "Cotton yarn", "Fabrics"],
        "major_trading_partners": ["Middle East", "USA", "Europe (Turmeric)", "Domestic"],
        "business_size_approx": "Asia's largest turmeric trading center. ₹3,000+ Crores.",
        "major_players": ["NCDEX (commodity exchange linked trading)", "Local yarn mills"],
        "cluster_synergies": "Erode district's red laterite soil uniquely suited to high-curcumin turmeric. Spot and futures market co-located.",
        "year_of_existence_origin": "Pre-independence (turmeric), post-1970s (textiles)"
    },
    {
        "id": "cluster_073", "name": "Surat Diamond Polishing Tools Sub-Cluster",
        "location": {"city": "Surat", "state": "Gujarat", "approx_lat": 21.2370, "approx_lng": 72.8325},
        "category": "Precision Tools", "products": ["Diamond polishing scaifes", "Bruting wheels", "Diamond tools"],
        "major_trading_partners": ["Belgium", "Israel", "Hong Kong"],
        "business_size_approx": "₹500 Crores MSME sub-cluster supporting the main diamond sector.",
        "major_players": ["Local ancillary tool companies in Surat's New Textile Market area"],
        "cluster_synergies": "Organic offshoot of the diamond industry. Cannot exist without the parent cluster proximity.",
        "year_of_existence_origin": "1980s"
    },
    {
        "id": "cluster_074", "name": "Bhuj Handicrafts & Kutch Embroidery Cluster",
        "location": {"city": "Bhuj", "state": "Gujarat", "approx_lat": 23.2420, "approx_lng": 69.6669},
        "category": "Handicrafts", "products": ["Kutch embroidery", "Block print textiles", "Ajrakh", "Bandhani"],
        "major_trading_partners": ["USA", "Europe", "Domestic (Fashion & Design Industry)"],
        "business_size_approx": "₹2,000+ Crores post-earthquake recovery. ~1 lakh artisans.",
        "major_players": ["Kala Raksha (NGO-supported cooperative)", "Shrujan", "Local Master Craftswomen"],
        "cluster_synergies": "Post-2001 earthquake, the Kutch craft cluster became a global model for artisan-led revival. Multiple GI Tags.",
        "year_of_existence_origin": "Centuries old. Revitalized post-2001."
    },
    {
        "id": "cluster_075", "name": "Rajkot Engineering & Jewelry Cluster",
        "location": {"city": "Rajkot", "state": "Gujarat", "approx_lat": 22.3039, "approx_lng": 70.8022},
        "category": "Jewellery & Engineering", "products": ["Gold jewellery", "Lathe machines", "Agricultural pumps"],
        "major_trading_partners": ["Domestic jewellery market", "Middle East", "Africa (engineering)"],
        "business_size_approx": "Rajkot is one of India's 5 top jewellery markets. 600+ jewellery showrooms.",
        "major_players": ["P.N. Gadgil", "Local Soni Community traders", "Rajkot Saraf Association"],
        "cluster_synergies": "Engineering & jewellery historically exist side-by-side, both drawing on Rajkot's strong MSME entrepreneurial culture.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_076", "name": "Guntur Chilli Cluster",
        "location": {"city": "Guntur", "state": "Andhra Pradesh", "approx_lat": 16.3067, "approx_lng": 80.4365},
        "category": "Agri-Processing", "products": ["Red chillies (Teja variety)", "Chilli powder", "Oleoresin", "Paprika"],
        "major_trading_partners": ["USA", "Europe", "China", "Sri Lanka", "Middle East"],
        "business_size_approx": "World's largest chilli market. ₹10,000+ Crores traded annually.",
        "major_players": ["Guntur Mirchi Yard (Govt)", "Local traders and processors"],
        "cluster_synergies": "Unique local agro-climatic conditions for Teja variety (high capsaicin). Oleoresin extraction units benefit from volume concentration.",
        "year_of_existence_origin": "Pre-independence (market formalized in 1930s)"
    },
    {
        "id": "cluster_077", "name": "Lunavada Pharmaceutical Cluster",
        "location": {"city": "Lunavada", "state": "Gujarat", "approx_lat": 23.1307, "approx_lng": 73.6152},
        "category": "Pharmaceuticals", "products": ["Generic tablets", "Capsules", "OTC medicines"],
        "major_trading_partners": ["Africa", "Southeast Asia", "Domestic"],
        "business_size_approx": "₹2,000+ Crores. Emerging pharma cluster in Panchmahal district",
        "major_players": ["Various WHO-GMP compliant local units"],
        "cluster_synergies": "Gujarati pharma entrepreneurship culture spilling beyond Ankleshwar/Vadodara hubs. State government GIDC support.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_078", "name": "Malegaon Powerloom Cluster",
        "location": {"city": "Malegaon", "state": "Maharashtra", "approx_lat": 20.5579, "approx_lng": 74.5089},
        "category": "Textiles", "products": ["Sarees", "Dress material", "Grey fabric"],
        "major_trading_partners": ["Domestic (particularly Rajasthan & UP rural markets)"],
        "business_size_approx": "₹5,000+ Crores. 3 lakh+ workers, 2nd largest powerloom centre in Maharashtra",
        "major_players": ["Local Muslim weaving families (Ansari/Momin community)"],
        "cluster_synergies": "Highly cost-efficient production targeting mass rural consumer market. Unique social fabric where whole mohallas operate as industrial units.",
        "year_of_existence_origin": "1950s"
    },
    {
        "id": "cluster_079", "name": "Palakkad Steel & Rice Cluster",
        "location": {"city": "Palakkad", "state": "Kerala", "approx_lat": 10.7867, "approx_lng": 76.6548},
        "category": "Steel & Agri-Processing", "products": ["Steel (re-rolling)", "Rice milling"],
        "major_trading_partners": ["Domestic (Kerala construction)"],
        "business_size_approx": "₹3,000+ Crores combined. Palakkad Gap enables easy raw material transport.",
        "major_players": ["SAIL downstream units", "Kerala Agro Machinery Corp (KAMCO)"],
        "cluster_synergies": "The Palakkad Gap (mountain pass) makes this Kerala's gateway for raw materials from Tamil Nadu. Historical granary of Kerala.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_080", "name": "Jalna Steel & Seeds Cluster",
        "location": {"city": "Jalna", "state": "Maharashtra", "approx_lat": 19.8347, "approx_lng": 75.8816},
        "category": "Steel & Agri-Seeds", "products": ["Sponge iron", "Steel billets", "Hybrid seeds"],
        "major_trading_partners": ["Domestic (Seeds: Pan-India)", "Middle East (Steel)"],
        "business_size_approx": "Seeds capital: ₹5,000 Crores. Steel: ₹3,000 Crores",
        "major_players": ["Mahyco (seed company)", "Rasi Seeds", "Local steel MSMEs"],
        "cluster_synergies": "Jalna produces ~40% of Maharashtra's hybrid seeds (cotton, soybean). Agri-wealth funds steel industry growth through Marwari and Jain capital.",
        "year_of_existence_origin": "Seeds: 1960s. Steel: 1990s."
    },
    {
        "id": "cluster_081", "name": "Shivamogga Iron & Forest Products Cluster",
        "location": {"city": "Shivamogga", "state": "Karnataka", "approx_lat": 13.9294, "approx_lng": 75.5681},
        "category": "Steel & Forest Products", "products": ["Pig iron", "Timber furniture", "Areca products"],
        "major_trading_partners": ["Domestic"],
        "business_size_approx": "₹2,000 Crores across sectors",
        "major_players": ["Jayaswal Neco", "Local Areca cooperatives"],
        "cluster_synergies": "Western Ghat forest produce diversified over decades into small manufacturing. Areca plate making is a growing eco-product vertical.",
        "year_of_existence_origin": "1970s"
    },
    {
        "id": "cluster_082", "name": "Nagercoil Cashew Processing Cluster",
        "location": {"city": "Nagercoil", "state": "Tamil Nadu", "approx_lat": 8.1833, "approx_lng": 77.4119},
        "category": "Agri-Processing", "products": ["Processed cashew nuts", "Cashew shell liquid (CNSL)"],
        "major_trading_partners": ["USA", "Europe", "Middle East"],
        "business_size_approx": "₹3,000 Crores. One of India's major cashew processing belts.",
        "major_players": ["Olam (processing vendor)", "Local cooperatives", "K. Jayachandran & Co"],
        "cluster_synergies": "Proximity to raw cashew supply from Kerala and the Kanyakumari coast. Female-dominated cottage processing workforce.",
        "year_of_existence_origin": "1950s"
    },
    {
        "id": "cluster_083", "name": "Hyderabad Pearls Cluster",
        "location": {"city": "Hyderabad", "state": "Telangana", "approx_lat": 17.3850, "approx_lng": 78.4867},
        "category": "Gems & Jewellery", "products": ["Natural & cultured pearls", "Pearl jewellery", "Pearl art"],
        "major_trading_partners": ["Middle East", "Japan", "USA"],
        "business_size_approx": "₹2,500 Crores. Hyderabad is globally synonymous with pearls.",
        "major_players": ["Mangatrai Pearls", "Meena Bazaar (Pathar Gatti)"],
        "cluster_synergies": "Historic trading routes through Hyderabad into Basra/Gulf pearl trade. Nizam era patronage cemented expertise in drilling and stringing.",
        "year_of_existence_origin": "15th Century (Qutb Shahi era)"
    },
    {
        "id": "cluster_084", "name": "Hubballi-Dharwad Cotton Cluster",
        "location": {"city": "Hubballi", "state": "Karnataka", "approx_lat": 15.3647, "approx_lng": 75.1240},
        "category": "Agri-Processing & Textiles", "products": ["Ginned cotton", "Cotton yarn", "Readymade garments"],
        "major_trading_partners": ["Domestic textile mills", "South East Asia (Yarn)"],
        "business_size_approx": "₹4,000 Crores. North Karnataka cotton belt hub.",
        "major_players": ["Hubballi-Dharwad Cooperative Ginning Units"],
        "cluster_synergies": "Situated in the heart of Karnataka's rain-shadow cotton-growing belt. Rail hub connects to Bombay cotton mills.",
        "year_of_existence_origin": "Pre-independence"
    },
    {
        "id": "cluster_085", "name": "Mangalore Cashew & Tile Cluster",
        "location": {"city": "Mangaluru", "state": "Karnataka", "approx_lat": 12.9141, "approx_lng": 74.8560},
        "category": "Agri & Construction", "products": ["Cashew nuts", "Mangalore tiles (terracotta roofing)"],
        "major_trading_partners": ["USA/Europe (Cashew)", "Domestic (Tiles)"],
        "business_size_approx": "₹5,000+ Crores combined. Mangalore tile is exported globally.",
        "major_players": ["CAMPCO (cashew cooperative)", "Pema Tile Factory (historically)"],
        "cluster_synergies": "Port city enables direct cashew exports. Clay from Netravathi river historically fed the tiles industry.",
        "year_of_existence_origin": "Tiles: 1865 (Introduced by Basel Mission); Cashew: 1920s"
    },
    {
        "id": "cluster_086", "name": "Salem Steel & Textiles Cluster",
        "location": {"city": "Salem", "state": "Tamil Nadu", "approx_lat": 11.6643, "approx_lng": 78.1460},
        "category": "Steel & Textiles", "products": ["Stainless steel", "Steel pipes", "Silk textiles"],
        "major_trading_partners": ["Domestic", "Middle East"],
        "business_size_approx": "Salem Steel Plant is India's only stainless steel flat products plant. ₹6,000 Crores.",
        "major_players": ["SAIL (Salem Steel Plant)", "Local MSME re-rollers", "Salem Silk Weavers"],
        "cluster_synergies": "SAIL's Salem plant provides the mother sheet for hundreds of downstream cutting/slitting MSMEs. Salem silk is GI-tagged.",
        "year_of_existence_origin": "Steel: 1981. Silk: centuries old."
    },
    {
        "id": "cluster_087", "name": "Kolhapur Sugar Cooperatives Cluster",
        "location": {"city": "Kolhapur", "state": "Maharashtra", "approx_lat": 16.7050, "approx_lng": 74.2433},
        "category": "Sugar & Food Processing", "products": ["Sugar", "Ethanol", "Jaggery (Gul)"],
        "major_trading_partners": ["Domestic", "Middle East (Jaggery)"],
        "business_size_approx": "Maharashtra is largest sugar producer, Kolhapur leads cooperatives. ₹20,000 Crores.",
        "major_players": ["Datta Shetkari Cooperative", "Shahu SSK", "Rajaram Bapu SSK"],
        "cluster_synergies": "Political-cooperative model of Western Maharashtra: democratically run sugar factories also supply to ethanol blending program now.",
        "year_of_existence_origin": "1940s-50s"
    },
    {
        "id": "cluster_088", "name": "Jetpur Textile Printing Cluster",
        "location": {"city": "Jetpur", "state": "Gujarat", "approx_lat": 21.7558, "approx_lng": 70.6197},
        "category": "Textiles", "products": ["Printed sarees", "Dress materials", "Duppattas"],
        "major_trading_partners": ["Africa", "Domestic (Rural & Semi-Urban markets)"],
        "business_size_approx": "₹8,000 Crores. Largest printed textile hub in India.",
        "major_players": ["Hundreds of local Master Printers in the Rotary/screen print hub"],
        "cluster_synergies": "One of largest shared effluent treatment infrastructure in textile sector. 90% of African sarees pass through Jetpur for printing.",
        "year_of_existence_origin": "1960s"
    },
    {
        "id": "cluster_089", "name": "Amritsar Woollen & Carpet Cluster",
        "location": {"city": "Amritsar", "state": "Punjab", "approx_lat": 31.6340, "approx_lng": 74.8723},
        "category": "Textiles & Carpets", "products": ["Woolen shawls", "Hand-knotted carpets", "Phulkari embroidery"],
        "major_trading_partners": ["USA", "Europe", "Middle East"],
        "business_size_approx": "₹3,000 Crores. Amritsar is globally known for its woolen shawls.",
        "major_players": ["Amritsar Shawl Industry Association members"],
        "cluster_synergies": "Proximity to Himachal wool supply. Highly skilled Kashmiri migrant artisans post-1990s conflict adding further technical depth.",
        "year_of_existence_origin": "Early 20th Century"
    },
    {
        "id": "cluster_090", "name": "Indore IT & Pharma Cluster",
        "location": {"city": "Indore", "state": "Madhya Pradesh", "approx_lat": 22.7196, "approx_lng": 75.8577},
        "category": "IT & Pharma", "products": ["IT/BPO services", "Generic medicines", "Pharma packaging"],
        "major_trading_partners": ["USA (IT)", "Africa/Asia (Pharma)"],
        "business_size_approx": "₹8,000+ Crores across both sectors. MP's largest IT hub.",
        "major_players": ["Infibeam", "KPIT", "Cipla (plant)", "Ipca Laboratories"],
        "cluster_synergies": "Indore Smart City initiative and DAVV talent pool driving IT. Pithampur proximity enabling pharma reverse-logistics.",
        "year_of_existence_origin": "2000s"
    },
    {
        "id": "cluster_091", "name": "Imphal Bamboo & Handicraft Cluster",
        "location": {"city": "Imphal", "state": "Manipur", "approx_lat": 24.8170, "approx_lng": 93.9368},
        "category": "Handicrafts & Natural Products", "products": ["Bamboo products", "Handloom textiles (Moirangphee)", "Pottery"],
        "major_trading_partners": ["Southeast Asia (via border trade)", "Domestic"],
        "business_size_approx": "Niche cottage industry. ₹500 Crores. SFURTI supported.",
        "major_players": ["Manipur Handloom & Handicrafts Development"],
        "cluster_synergies": "Abundant natural bamboo resources. Moreh border trade window to Myanmar/ASEAN markets. GI tags for Moirangphee weave.",
        "year_of_existence_origin": "Centuries old (Commercialized post-1980s)"
    },
    {
        "id": "cluster_092", "name": "Aizawl Bamboo & Forest Products Cluster",
        "location": {"city": "Aizawl", "state": "Mizoram", "approx_lat": 23.7307, "approx_lng": 92.7173},
        "category": "Natural Products & Handicrafts", "products": ["Bamboo furniture", "Woven handicrafts", "Organic honey"],
        "major_trading_partners": ["Domestic", "Southeast Asia"],
        "business_size_approx": "Small-scale, ₹300 Crores. State-supported SFURTI.",
        "major_players": ["Mizoram Bamboo Development Agency"],
        "cluster_synergies": "70%+ of Mizoram is forest cover. National Bamboo Mission targeting this cluster with processing infrastructure.",
        "year_of_existence_origin": "Traditional; modern push since 2010s"
    },
    {
        "id": "cluster_093", "name": "Dibrugarh Tea Cluster",
        "location": {"city": "Dibrugarh", "state": "Assam", "approx_lat": 27.4728, "approx_lng": 94.9120},
        "category": "Agri-Processing", "products": ["CTC tea", "Orthodox tea", "Green tea"],
        "major_trading_partners": ["UK", "Russia", "Middle East", "USA"],
        "business_size_approx": "Assam produces ~50% of India's tea. ₹15,000 Crores.",
        "major_players": ["Tata Tea (Tata Consumer)", "Williamson Magor", "Assam Company India"],
        "cluster_synergies": "Brahmaputra alluvial soil and tropical climate uniquely suited. Guwahati Tea Auction Centre (GTAC) is Asia's largest tea auction.",
        "year_of_existence_origin": "1840 (British planters established first estates)"
    },
    {
        "id": "cluster_094", "name": "Darjeeling Tea Cluster",
        "location": {"city": "Darjeeling", "state": "West Bengal", "approx_lat": 27.0360, "approx_lng": 88.2627},
        "category": "Agri-Processing", "products": ["Darjeeling First Flush Tea", "Orthodox tea", "Tea tourism"],
        "major_trading_partners": ["Germany", "Japan", "UK", "Russia"],
        "business_size_approx": "Premium niche: ₹3,000 Crores though tiny volumes. Darjeeling tea commands 5-10x premium.",
        "major_players": ["Goodricke Group", "Ambootia Tea", "Makaibari Estate"],
        "cluster_synergies": "Unique high-altitude muscatel flavour impossible to replicate. GI-protected globally. DARJEELING is one of the world's most recognizable tea GI tags.",
        "year_of_existence_origin": "1841"
    },
    {
        "id": "cluster_095", "name": "Jorhat Silk Cluster",
        "location": {"city": "Jorhat", "state": "Assam", "approx_lat": 26.7509, "approx_lng": 94.2037},
        "category": "Handlooms", "products": ["Muga silk", "Eri silk", "Pat silk products"],
        "major_trading_partners": ["Domestic", "Europe (Niche luxury)"],
        "business_size_approx": "₹1,500 Crores. Assam is global monopoly for Muga silk.",
        "major_players": ["Central Silk Board supported weavers", "Assam Silk clusters"],
        "cluster_synergies": "Muga silk (produced by Som silkworm) is biologically unique to the Brahmaputra Valley. GI protected, cannot be produced elsewhere.",
        "year_of_existence_origin": "Antiquity"
    }
]

file_path = "/Users/saras/Desktop/mapping industrial cluster/clusters.json"
with open(file_path, "r", encoding="utf-8") as f:
    existing_data = json.load(f)
existing_data.extend(new_clusters)
with open(file_path, "w", encoding="utf-8") as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)
print(f"Added {len(new_clusters)}. Total now: {len(existing_data)}.")
