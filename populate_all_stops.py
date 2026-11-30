import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backend", "data", "buspass.db")

ALL_ROUTES_DATA = [
    # APSRTC
    {
        "route_code": "AP-101",
        "route_name": "Vijayawada (PNBS) - Guntur - Ongole Express",
        "corporation": "APSRTC",
        "origin": "Vijayawada PNBS",
        "destination": "Ongole Bus Station",
        "base_fare": 20.0,
        "per_stop_fare": 8.0,
        "distance_km": 148.0,
        "stops": [
            ("Vijayawada PNBS", "విజయవాడ పిఎన్‌బిఎస్", 1, 1, 0.0, 16.5175, 80.6200),
            ("Mangalagiri Bypass", "మంగళగిరి బైపాస్", 2, 1, 14.0, 16.4300, 80.5600),
            ("Guntur NTR Bus Station", "గుంటూరు ఎన్టీఆర్ బస్ స్టేషన్", 3, 2, 34.0, 16.3067, 80.4365),
            ("Chilakaluripet", "చిలకలూరిపేట", 4, 3, 76.0, 16.0892, 80.1672),
            ("Addanki Bypass", "అద్దంకి బైపాస్", 5, 3, 98.0, 15.8115, 79.9734),
            ("Medarametla", "మేదరమెట్ల", 6, 4, 112.0, 15.8200, 80.0100),
            ("Tanguturu", "టంగుటూరు", 7, 4, 132.0, 15.4419, 80.0520),
            ("Ongole Bus Station", "ఒంగోలు బస్ స్టేషన్", 8, 5, 148.0, 15.5057, 80.0499),
        ]
    },
    {
        "route_code": "AP-102",
        "route_name": "Vijayawada (PNBS) - Rajahmundry - Visakhapatnam Coastal Express",
        "corporation": "APSRTC",
        "origin": "Vijayawada PNBS",
        "destination": "Visakhapatnam Dwaraka RTC Complex",
        "base_fare": 30.0,
        "per_stop_fare": 9.0,
        "distance_km": 385.0,
        "stops": [
            ("Vijayawada PNBS", "విజయవాడ పిఎన్‌బిఎస్", 1, 1, 0.0, 16.5175, 80.6200),
            ("Gannavaram Airport", "గన్నవరం ఎయిర్‌పోర్ట్", 2, 1, 20.0, 16.5385, 80.7981),
            ("Hanuman Junction", "హనుమాన్ జంక్షన్", 3, 2, 42.0, 16.6341, 80.9572),
            ("Eluru Old Bus Station", "ఏలూరు బస్ స్టేషన్", 4, 2, 64.0, 16.7107, 81.0952),
            ("Tadepalligudem", "తాడేపల్లిగూడెం", 5, 3, 112.0, 16.8122, 81.5262),
            ("Tanuku", "తణుకు", 6, 3, 134.0, 16.7588, 81.6811),
            ("Ravulapalem", "రావులపాలెం", 7, 3, 156.0, 16.7483, 81.8486),
            ("Rajahmundry RTC Complex", "రాజమండ్రి ఆర్టీసీ కాంప్లెక్స్", 8, 4, 195.0, 17.0005, 81.8040),
            ("Samalkot", "సామర్లకోట", 9, 4, 245.0, 17.0514, 82.1672),
            ("Tuni", "తుని", 10, 5, 298.0, 17.3533, 82.5487),
            ("Anakapalle", "అనకాపల్లి", 11, 5, 350.0, 17.6896, 83.0033),
            ("Visakhapatnam Dwaraka RTC Complex", "విశాఖపట్నం ద్వారకా కాంప్లెక్స్", 12, 6, 385.0, 17.7275, 83.3039),
        ]
    },
    {
        "route_code": "AP-103",
        "route_name": "Vijayawada (PNBS) - Nellore - Tirupati Central (Garuda Express)",
        "corporation": "APSRTC",
        "origin": "Vijayawada PNBS",
        "destination": "Tirupati Central Bus Station",
        "base_fare": 35.0,
        "per_stop_fare": 10.0,
        "distance_km": 435.0,
        "stops": [
            ("Vijayawada PNBS", "విజయవాడ పిఎన్‌బిఎస్", 1, 1, 0.0, 16.5175, 80.6200),
            ("Guntur NTR Bus Station", "గుంటూరు ఎన్టీఆర్ బస్ స్టేషన్", 2, 1, 34.0, 16.3067, 80.4365),
            ("Chilakaluripet", "చిలకలూరిపేట", 3, 2, 76.0, 16.0892, 80.1672),
            ("Ongole Bus Station", "ఒంగోలు బస్ స్టేషన్", 4, 2, 148.0, 15.5057, 80.0499),
            ("Singarayakonda", "సింగరాయకొండ", 5, 3, 178.0, 15.2530, 80.0240),
            ("Kavali", "కావలి", 6, 3, 215.0, 14.9132, 79.9930),
            ("Nellore RTC Bus Stand", "నెల్లూరు ఆర్టీసీ బస్ స్టాండ్", 7, 4, 280.0, 14.4426, 79.9865),
            ("Gudur", "గూడూరు", 8, 4, 318.0, 14.1463, 79.8504),
            ("Naidupeta", "నాయుడుపేట", 9, 5, 352.0, 13.9066, 79.9022),
            ("Srikalahasti", "శ్రీకాళహస్తి", 10, 5, 395.0, 13.7498, 79.6984),
            ("Tirupati Central Bus Station", "తిరుపతి సెంట్రల్ బస్ స్టేషన్", 11, 6, 435.0, 13.6288, 79.4192),
        ]
    },
    {
        "route_code": "AP-104",
        "route_name": "Tirupati Central - Kadapa - Kurnool (Rayalaseema Express)",
        "corporation": "APSRTC",
        "origin": "Tirupati Central Bus Station",
        "destination": "Kurnool RTC Bus Station",
        "base_fare": 25.0,
        "per_stop_fare": 9.0,
        "distance_km": 385.0,
        "stops": [
            ("Tirupati Central Bus Station", "తిరుపతి సెంట్రల్ బస్ స్టేషన్", 1, 1, 0.0, 13.6288, 79.4192),
            ("Chandragiri", "చంద్రగిరి", 2, 1, 14.0, 13.5855, 79.3172),
            ("Pileru", "పీలేరు", 3, 2, 56.0, 13.6934, 78.9431),
            ("Rayachoti", "రాయచోటి", 4, 2, 108.0, 14.0560, 78.7523),
            ("Kadapa Seven Roads", "కడప సెవెన్ రోడ్స్", 5, 3, 158.0, 14.4673, 78.8242),
            ("Yerraguntla", "ఎర్రగుంట్ల", 6, 3, 196.0, 14.6341, 78.5360),
            ("Tadipatri", "తాడిపత్రి", 7, 4, 248.0, 14.9100, 78.0100),
            ("Gooty", "గుత్తి", 8, 4, 298.0, 15.1167, 77.6333),
            ("Dhone", "డోన్", 9, 5, 335.0, 15.4167, 77.8667),
            ("Kurnool RTC Bus Station", "కర్నూలు ఆర్టీసీ బస్ స్టేషన్", 10, 5, 385.0, 15.8281, 78.0373),
        ]
    },
    {
        "route_code": "AP-105",
        "route_name": "Visakhapatnam - Vizianagaram - Srikakulam (North Coastal Express)",
        "corporation": "APSRTC",
        "origin": "Visakhapatnam Dwaraka RTC Complex",
        "destination": "Srikakulam RTC Complex",
        "base_fare": 18.0,
        "per_stop_fare": 7.0,
        "distance_km": 115.0,
        "stops": [
            ("Visakhapatnam Dwaraka RTC Complex", "విశాఖపట్నం ద్వారకా కాంప్లెక్స్", 1, 1, 0.0, 17.7275, 83.3039),
            ("Maddilapalem", "మద్దిలపాలెం", 2, 1, 5.0, 17.7340, 83.3280),
            ("Madhurawada", "మధురవాడ", 3, 1, 16.0, 17.8211, 83.3512),
            ("Anandapuram", "ఆనందపురం", 4, 2, 28.0, 17.9056, 83.3764),
            ("Tagarapuvalasa", "తగరపువలస", 5, 2, 38.0, 17.9350, 83.4350),
            ("Vizianagaram RTC Complex", "విజయనగరం ఆర్టీసీ కాంప్లెక్స్", 6, 3, 65.0, 18.1167, 83.4000),
            ("Ranastalam", "రణస్థలం", 7, 3, 88.0, 18.1800, 83.6500),
            ("Srikakulam RTC Complex", "శ్రీకాకుళం ఆర్టీసీ కాంప్లెక్స్", 8, 4, 115.0, 18.2969, 83.8968),
        ]
    },
    {
        "route_code": "AP-106",
        "route_name": "Kurnool - Nandyal - Markapur - Guntur (Palnadu Express)",
        "corporation": "APSRTC",
        "origin": "Kurnool RTC Bus Station",
        "destination": "Guntur NTR Bus Station",
        "base_fare": 25.0,
        "per_stop_fare": 8.5,
        "distance_km": 340.0,
        "stops": [
            ("Kurnool RTC Bus Station", "కర్నూలు ఆర్టీసీ బస్ స్టేషన్", 1, 1, 0.0, 15.8281, 78.0373),
            ("Orvakal", "ఓర్వకల్", 2, 1, 24.0, 15.6833, 78.2167),
            ("Nandyal Bus Station", "నంద్యాల బస్ స్టేషన్", 3, 2, 72.0, 15.4880, 78.4830),
            ("Giddalur", "గిద్దలూరు", 4, 2, 130.0, 15.3780, 78.9280),
            ("Markapur Bus Station", "మార్కాపురం బస్ స్టేషన్", 5, 3, 188.0, 15.7350, 79.2700),
            ("Vinukonda", "వినుకొండ", 6, 3, 248.0, 16.0500, 79.7400),
            ("Narasaraopet", "నర్సరావుపేట", 7, 4, 290.0, 16.2360, 80.0490),
            ("Guntur NTR Bus Station", "గుంటూరు ఎన్టీఆర్ బస్ స్టేషన్", 8, 4, 340.0, 16.3067, 80.4365),
        ]
    },

    # TGSRTC
    {
        "route_code": "TG-201",
        "route_name": "Hyderabad (MGBS) - Jangaon - Warangal (Kakatiya Express)",
        "corporation": "TGSRTC",
        "origin": "Hyderabad MGBS",
        "destination": "Warangal CBS",
        "base_fare": 25.0,
        "per_stop_fare": 9.0,
        "distance_km": 148.0,
        "stops": [
            ("Hyderabad MGBS", "హైదరాబాద్ ఎంజీబీఎస్", 1, 1, 0.0, 17.3789, 78.4800),
            ("Secunderabad JBS", "సికింద్రాబాద్ జేబీఎస్", 2, 1, 10.5, 17.4450, 78.5020),
            ("Uppal X Roads", "ఉప్పల్ చౌరస్తా", 3, 1, 20.0, 17.4011, 78.5602),
            ("Ghatkesar", "ఘట్కేసర్", 4, 2, 32.0, 17.4520, 78.6850),
            ("Bhongir", "భువనగిరి", 5, 2, 52.0, 17.5110, 78.8890),
            ("Aler", "ఆలేరు", 6, 3, 80.0, 17.6500, 79.0500),
            ("Jangaon", "జనగాం", 7, 3, 100.0, 17.7250, 79.1800),
            ("Station Ghanpur", "స్టేషన్ ఘన్‌పూర్", 8, 4, 122.0, 17.8400, 79.3500),
            ("Kazipet", "కాజీపేట", 9, 4, 138.0, 17.9780, 79.5250),
            ("Warangal CBS", "వరంగల్ సిబిఎస్", 10, 5, 148.0, 17.9950, 79.5950),
        ]
    },
    {
        "route_code": "TG-202",
        "route_name": "Hyderabad (JBS) - Siddipet - Karimnagar - Godavarikhani Express",
        "corporation": "TGSRTC",
        "origin": "Secunderabad JBS",
        "destination": "Godavarikhani Bus Station",
        "base_fare": 25.0,
        "per_stop_fare": 8.5,
        "distance_km": 245.0,
        "stops": [
            ("Secunderabad JBS", "సికింద్రాబాద్ జేబీఎస్", 1, 1, 0.0, 17.4450, 78.5020),
            ("Shamirpet", "శామీర్‌పేట", 2, 1, 22.0, 17.5950, 78.5700),
            ("Pragnapur X Roads", "ప్రజ్ఞాపూర్ చౌరస్తా", 3, 2, 48.0, 17.7600, 78.7800),
            ("Siddipet Bus Station", "సిద్దిపేట బస్ స్టేషన్", 4, 2, 98.0, 18.1018, 78.8521),
            ("Thimmapur", "తిమ్మాపూర్", 5, 3, 135.0, 18.2800, 79.1000),
            ("Karimnagar RTC Complex", "కరీంనగర్ ఆర్టీసీ కాంప్లెక్స్", 6, 3, 162.0, 18.4386, 79.1288),
            ("Sultanabad", "సుల్తానాబాద్", 7, 4, 195.0, 18.6000, 79.3200),
            ("Peddapalli", "పెద్దపల్లి", 8, 4, 212.0, 18.6167, 79.3833),
            ("Godavarikhani Bus Station", "గోదావరిఖని బస్ స్టేషన్", 9, 5, 245.0, 18.7560, 79.5160),
        ]
    },
    {
        "route_code": "TG-203",
        "route_name": "Hyderabad (MGBS) - Jadcherla - Mahabubnagar - Kurnool (Palamuru Express)",
        "corporation": "TGSRTC",
        "origin": "Hyderabad MGBS",
        "destination": "Kurnool RTC Bus Station",
        "base_fare": 22.0,
        "per_stop_fare": 8.0,
        "distance_km": 212.0,
        "stops": [
            ("Hyderabad MGBS", "హైదరాబాద్ ఎంజీబీఎస్", 1, 1, 0.0, 17.3789, 78.4800),
            ("Aramghar X Roads", "ఆరాంఘర్ చౌరస్తా", 2, 1, 14.0, 17.3180, 78.4350),
            ("Shamshabad", "శంషాబాద్", 3, 1, 26.0, 17.2500, 78.4000),
            ("Shadnagar", "షాద్‌నగర్", 4, 2, 52.0, 17.0700, 78.2100),
            ("Balanagar", "బాలానగర్", 5, 2, 74.0, 16.9200, 78.1400),
            ("Jadcherla", "జడ్చర్ల", 6, 3, 88.0, 16.7700, 78.1400),
            ("Mahabubnagar Bus Station", "మహబూబ్‌నగర్ బస్ స్టేషన్", 7, 3, 105.0, 16.7488, 77.9865),
            ("Bhootpur", "భూత్పూర్", 8, 4, 120.0, 16.7000, 78.0200),
            ("Gadwal X Roads", "గద్వాల చౌరస్తా", 9, 4, 165.0, 16.2300, 77.8500),
            ("Kurnool RTC Bus Station", "కర్నూలు ఆర్టీసీ బస్ స్టేషన్", 10, 5, 212.0, 15.8281, 78.0373),
        ]
    },
    {
        "route_code": "TG-204",
        "route_name": "Hyderabad (JBS) - Kamareddy - Nizamabad - Nirmal - Adilabad Express",
        "corporation": "TGSRTC",
        "origin": "Secunderabad JBS",
        "destination": "Adilabad Bus Station",
        "base_fare": 28.0,
        "per_stop_fare": 9.0,
        "distance_km": 305.0,
        "stops": [
            ("Secunderabad JBS", "సికింద్రాబాద్ జేబీఎస్", 1, 1, 0.0, 17.4450, 78.5020),
            ("Medchal", "మేడ్చల్", 2, 1, 28.0, 17.6297, 78.4814),
            ("Tupran", "తూప్రాన్", 3, 2, 50.0, 17.8500, 78.4700),
            ("Kamareddy Bus Station", "కామారెడ్డి బస్ స్టేషన్", 4, 2, 115.0, 18.3200, 78.3400),
            ("Dichpally", "డిచ్‌పల్లి", 5, 3, 152.0, 18.5700, 78.2200),
            ("Nizamabad RTC Complex", "నిజామాబాద్ ఆర్టీసీ కాంప్లెక్స్", 6, 3, 172.0, 18.6725, 78.0941),
            ("Armoor", "ఆర్మూర్", 7, 4, 202.0, 18.7900, 78.2800),
            ("Nirmal RTC Bus Station", "నిర్మల్ ఆర్టీసీ బస్ స్టేషన్", 8, 4, 228.0, 19.0964, 78.3430),
            ("Ichoda", "ఇచ్చోడ", 9, 5, 268.0, 19.4300, 78.4500),
            ("Adilabad Bus Station", "ఆదిలాబాద్ బస్ స్టేషన్", 10, 5, 305.0, 19.6640, 78.5320),
        ]
    },
    {
        "route_code": "TG-205",
        "route_name": "Hyderabad (MGBS) - Choutuppal - Nalgonda - Miryalaguda Express",
        "corporation": "TGSRTC",
        "origin": "Hyderabad MGBS",
        "destination": "Miryalaguda Bus Station",
        "base_fare": 20.0,
        "per_stop_fare": 8.0,
        "distance_km": 148.0,
        "stops": [
            ("Hyderabad MGBS", "హైదరాబాద్ ఎంజీబీఎస్", 1, 1, 0.0, 17.3789, 78.4800),
            ("LB Nagar Ring Road", "ఎల్బీ నగర్ రింగ్ రోడ్", 2, 1, 12.0, 17.3457, 78.5522),
            ("Choutuppal", "చౌటుప్పల్", 3, 2, 54.0, 17.2500, 78.9000),
            ("Chityal", "చిట్యాల", 4, 2, 75.0, 17.2200, 79.1200),
            ("Narkatpally", "నార్కట్పల్లి", 5, 3, 85.0, 17.1950, 79.2000),
            ("Nalgonda Bus Station", "నల్గొండ బస్ స్టేషన్", 6, 3, 108.0, 17.0500, 79.2700),
            ("Thipparthy", "తిప్పర్తి", 7, 4, 128.0, 16.9800, 79.4200),
            ("Miryalaguda Bus Station", "మిర్యాలగూడ బస్ స్టేషన్", 8, 4, 148.0, 16.8700, 79.5600),
        ]
    },
    {
        "route_code": "TG-206",
        "route_name": "Hyderabad City Metro Express (Patancheru - Ameerpet - Koti - LB Nagar)",
        "corporation": "TGSRTC",
        "origin": "Patancheru Bus Station",
        "destination": "LB Nagar Ring Road",
        "base_fare": 15.0,
        "per_stop_fare": 5.0,
        "distance_km": 46.0,
        "stops": [
            ("Patancheru Bus Station", "పటాన్‌చెరు బస్ స్టేషన్", 1, 1, 0.0, 17.5300, 78.2600),
            ("BHEL X Roads", "భెల్ చౌరస్తా", 2, 1, 4.0, 17.5050, 78.2900),
            ("Chandanagar", "చందానగర్", 3, 1, 7.0, 17.4920, 78.3240),
            ("Miyapur Metro Station", "మియాపూర్ మెట్రో స్టేషన్", 4, 2, 11.0, 17.4965, 78.3582),
            ("KPHB Colony", "కెపిహెచ్‌బి కాలనీ", 5, 2, 15.0, 17.4930, 78.3990),
            ("Kukatpally", "కూకట్‌పల్లి", 6, 2, 18.0, 17.4849, 78.4138),
            ("Bharat Nagar", "భరత్ నగర్", 7, 3, 21.0, 17.4650, 78.4300),
            ("SR Nagar", "ఎస్సార్ నగర్", 8, 3, 24.0, 17.4420, 78.4410),
            ("Ameerpet Metro Interchange", "అమీర్‌పేట్ మెట్రో", 9, 3, 26.0, 17.4375, 78.4482),
            ("Punjagutta", "పంజాగుట్ట", 10, 4, 28.0, 17.4260, 78.4520),
            ("Lakdikapul", "లక్డీకాపూల్", 11, 4, 32.0, 17.4050, 78.4630),
            ("Koti Bus Station", "కోటి బస్ స్టేషన్", 12, 5, 36.0, 17.3850, 78.4867),
            ("Dilsukhnagar", "దిల్‌సుఖ్‌నగర్", 13, 5, 41.0, 17.3688, 78.5247),
            ("LB Nagar Ring Road", "ఎల్బీ నగర్ రింగ్ రోడ్", 14, 6, 46.0, 17.3457, 78.5522),
        ]
    },
    {
        "route_code": "TG-207",
        "route_name": "Hyderabad (MGBS) - Suryapet - Khammam - Bhadrachalam Express",
        "corporation": "TGSRTC",
        "origin": "Hyderabad MGBS",
        "destination": "Bhadrachalam Temple Bus Stand",
        "base_fare": 30.0,
        "per_stop_fare": 9.5,
        "distance_km": 315.0,
        "stops": [
            ("Hyderabad MGBS", "హైదరాబాద్ ఎంజీబీఎస్", 1, 1, 0.0, 17.3789, 78.4800),
            ("LB Nagar Ring Road", "ఎల్బీ నగర్ రింగ్ రోడ్", 2, 1, 12.0, 17.3457, 78.5522),
            ("Choutuppal", "చౌటుప్పల్", 3, 2, 54.0, 17.2500, 78.9000),
            ("Suryapet Bus Station", "సూర్యాపేట బస్ స్టేషన్", 4, 2, 134.0, 17.1400, 79.6200),
            ("Nayakangudem", "నాయకన్‌గూడెం", 5, 3, 162.0, 17.1800, 79.9100),
            ("Khammam Old Bus Stand", "ఖమ్మం ఓల్డ్ బస్ స్టాండ్", 6, 3, 195.0, 17.2472, 80.1514),
            ("Wyra", "వైరా", 7, 4, 225.0, 17.1900, 80.3500),
            ("Kothagudem Bus Station", "కొత్తగూడెం బస్ స్టేషన్", 8, 4, 275.0, 17.5500, 80.6200),
            ("Bhadrachalam Temple Bus Stand", "భద్రాచలం బస్ స్టాండ్", 9, 5, 315.0, 17.6688, 80.8936),
        ]
    },

    # INTER-STATE
    {
        "route_code": "HYD-VJA-301",
        "route_name": "Hyderabad (MGBS) - Suryapet - Vijayawada (PNBS) Inter-State",
        "corporation": "TGSRTC",
        "origin": "Hyderabad MGBS",
        "destination": "Vijayawada PNBS",
        "base_fare": 35.0,
        "per_stop_fare": 11.0,
        "distance_km": 272.0,
        "stops": [
            ("Hyderabad MGBS", "హైదరాబాద్ ఎంజీబీఎస్", 1, 1, 0.0, 17.3789, 78.4800),
            ("LB Nagar Ring Road", "ఎల్బీ నగర్ రింగ్ రోడ్", 2, 1, 12.0, 17.3457, 78.5522),
            ("Choutuppal", "చౌటుప్పల్", 3, 2, 54.0, 17.2500, 78.9000),
            ("Narketpally", "నార్కట్పల్లి", 4, 2, 85.0, 17.1950, 79.2000),
            ("Suryapet Bus Station", "సూర్యాపేట బస్ స్టేషన్", 5, 3, 134.0, 17.1400, 79.6200),
            ("Munagala", "మునగాల", 6, 3, 155.0, 17.0600, 79.8000),
            ("Kodad", "కోదాడ", 7, 4, 178.0, 16.9950, 79.9650),
            ("Jaggaiahpet", "జగ్గయ్యపేట", 8, 4, 202.0, 16.8900, 80.0900),
            ("Nandigama", "నందిగామ", 9, 5, 222.0, 16.7750, 80.2950),
            ("Ibrahimpatnam", "ఇబ్రహీంపట్నం", 10, 5, 252.0, 16.5800, 80.5200),
            ("Vijayawada PNBS", "విజయవాడ పిఎన్‌బిఎస్", 11, 6, 272.0, 16.5175, 80.6200),
        ]
    },
    {
        "route_code": "HYD-BLR-302",
        "route_name": "Hyderabad (MGBS) - Kurnool - Anantapur - Bengaluru (Majestic) Inter-State",
        "corporation": "TGSRTC",
        "origin": "Hyderabad MGBS",
        "destination": "Bengaluru Majestic KBS",
        "base_fare": 45.0,
        "per_stop_fare": 14.0,
        "distance_km": 570.0,
        "stops": [
            ("Hyderabad MGBS", "హైదరాబాద్ ఎంజీబీఎస్", 1, 1, 0.0, 17.3789, 78.4800),
            ("Shamshabad Airport X Road", "శంషాబాద్ ఎయిర్‌పోర్ట్", 2, 1, 26.0, 17.2500, 78.4000),
            ("Jadcherla", "జడ్చర్ల", 3, 2, 88.0, 16.7700, 78.1400),
            ("Kurnool RTC Bus Station", "కర్నూలు ఆర్టీసీ బస్ స్టేషన్", 4, 2, 212.0, 15.8281, 78.0373),
            ("Dhone", "డోన్", 5, 3, 262.0, 15.4167, 77.8667),
            ("Gooty", "గుత్తి", 6, 3, 305.0, 15.1167, 77.6333),
            ("Anantapur RTC Complex", "అనంతపురం ఆర్టీసీ కాంప్లెక్స్", 7, 4, 360.0, 14.6819, 77.6006),
            ("Penukonda", "పెనుకొండ", 8, 4, 430.0, 14.0833, 77.5833),
            ("Bagepalli", "బాగేపల్లి", 9, 5, 475.0, 13.7844, 77.7942),
            ("Chikballapur", "చిక్కబళ్లాపూర్", 10, 5, 510.0, 13.4325, 77.7275),
            ("Devanahalli BLR Airport", "దేవనహళ్లి ఎయిర్‌పోర్ట్", 11, 6, 535.0, 13.2484, 77.7126),
            ("Bengaluru Majestic KBS", "బెంగళూరు మెజెస్టిక్ బస్ స్టేషన్", 12, 6, 570.0, 12.9772, 77.5729),
        ]
    },
    {
        "route_code": "VJA-CHE-304",
        "route_name": "Vijayawada (PNBS) - Nellore - Chennai (CMBT Koyambedu) Inter-State",
        "corporation": "APSRTC",
        "origin": "Vijayawada PNBS",
        "destination": "Chennai CMBT Koyambedu",
        "base_fare": 40.0,
        "per_stop_fare": 12.0,
        "distance_km": 450.0,
        "stops": [
            ("Vijayawada PNBS", "విజయవాడ పిఎన్‌బిఎస్", 1, 1, 0.0, 16.5175, 80.6200),
            ("Guntur NTR Bus Station", "గుంటూరు ఎన్టీఆర్ బస్ స్టేషన్", 2, 1, 34.0, 16.3067, 80.4365),
            ("Ongole Bus Station", "ఒంగోలు బస్ స్టేషన్", 3, 2, 148.0, 15.5057, 80.0499),
            ("Kavali", "కావలి", 4, 2, 215.0, 14.9132, 79.9930),
            ("Nellore RTC Bus Stand", "నెల్లూరు ఆర్టీసీ బస్ స్టాండ్", 5, 3, 280.0, 14.4426, 79.9865),
            ("Gudur", "గూడూరు", 6, 3, 318.0, 14.1463, 79.8504),
            ("Naidupeta", "నాయుడుపేట", 7, 4, 352.0, 13.9066, 79.9022),
            ("Sullurpeta", "సూళ్లూరుపేట", 8, 4, 375.0, 13.7000, 80.0200),
            ("Tada", "తడ", 9, 5, 395.0, 13.5800, 80.0300),
            ("Chennai CMBT Koyambedu", "చెన్నై కోయంబేడు బస్ టెర్మినస్", 10, 5, 450.0, 13.0674, 80.1948),
        ]
    },
    {
        "route_code": "HYD-PUN-303",
        "route_name": "Hyderabad (MGBS) - Zaheerabad - Solapur - Pune (Swargate) Inter-State",
        "corporation": "TGSRTC",
        "origin": "Hyderabad MGBS",
        "destination": "Pune Swargate Bus Station",
        "base_fare": 45.0,
        "per_stop_fare": 13.0,
        "distance_km": 560.0,
        "stops": [
            ("Hyderabad MGBS", "హైదరాబాద్ ఎంజీబీఎస్", 1, 1, 0.0, 17.3789, 78.4800),
            ("Miyapur Metro", "మియాపూర్ మెట్రో", 2, 1, 28.0, 17.4965, 78.3582),
            ("Sangareddy", "సంగారెడ్డి", 3, 2, 60.0, 17.6140, 78.0810),
            ("Zaheerabad", "జహీరాబాద్", 4, 2, 110.0, 17.6800, 77.6100),
            ("Humnabad", "హుమ్నాబాద్", 5, 3, 145.0, 17.7700, 77.1400),
            ("Omerga", "ఉమర్గా", 6, 3, 205.0, 17.8400, 76.6200),
            ("Solapur Central Bus Stand", "సోలాపూర్ సెంట్రల్ బస్ స్టాండ్", 7, 4, 305.0, 17.6599, 75.9064),
            ("Indapur", "ఇందాపుర్", 8, 4, 430.0, 18.1150, 75.0250),
            ("Pune Swargate Bus Station", "పూణే స్వర్గేట్ బస్ స్టేషన్", 9, 5, 560.0, 18.5018, 73.8586),
        ]
    },
    {
        "route_code": "BLR-CHE-305",
        "route_name": "Bengaluru (Majestic) - Hosur - Vellore - Chennai (CMBT) Express",
        "corporation": "APSRTC",
        "origin": "Bengaluru Majestic KBS",
        "destination": "Chennai CMBT Koyambedu",
        "base_fare": 35.0,
        "per_stop_fare": 11.0,
        "distance_km": 335.0,
        "stops": [
            ("Bengaluru Majestic KBS", "బెంగళూరు మెజెస్టిక్", 1, 1, 0.0, 12.9772, 77.5729),
            ("Electronic City", "ఎలక్ట్రానిక్ సిటీ", 2, 1, 20.0, 12.8452, 77.6602),
            ("Hosur Bus Stand", "హోసూరు బస్ స్టాండ్", 3, 2, 42.0, 12.7409, 77.8253),
            ("Krishnagiri", "కృష్ణగిరి", 4, 2, 92.0, 12.5266, 78.2144),
            ("Ambur", "ఆంబూర్", 5, 3, 142.0, 12.7904, 78.7166),
            ("Vellore New Bus Stand", "వెల్లూరు న్యూ బస్ స్టాండ్", 6, 3, 195.0, 12.9165, 79.1325),
            ("Sriperumbudur", "శ్రీపెరంబుదూర్", 7, 4, 290.0, 12.9699, 79.9430),
            ("Chennai CMBT Koyambedu", "చెన్నై కోయంబేడు బస్ టెర్మినస్", 8, 4, 335.0, 13.0674, 80.1948),
        ]
    },
    {
        "route_code": "DEL-AGR-306",
        "route_name": "Delhi (ISBT Kashmere Gate) - Noida - Mathura - Agra (ISBT) Express",
        "corporation": "TGSRTC",
        "origin": "Delhi ISBT Kashmere Gate",
        "destination": "Agra ISBT Transport Nagar",
        "base_fare": 30.0,
        "per_stop_fare": 10.0,
        "distance_km": 215.0,
        "stops": [
            ("Delhi ISBT Kashmere Gate", "ఢిల్లీ కాశ్మీరే గేట్", 1, 1, 0.0, 28.6675, 77.2285),
            ("Sarai Kale Khan ISBT", "సరాయ్ కాలే ఖాన్", 2, 1, 14.0, 28.5880, 77.2560),
            ("Noida Pari Chowk", "నోయిడా పరీ చౌక్", 3, 2, 42.0, 28.4682, 77.5097),
            ("Jewar Toll Plaza", "జేవర్ టోల్ ప్లాజా", 4, 2, 85.0, 28.1280, 77.5570),
            ("Mathura ISBT", "మధుర ఐఎస్‌బీటీ", 5, 3, 160.0, 27.4924, 77.6737),
            ("Agra ISBT Transport Nagar", "ఆగ్రా ఐఎస్‌బీటీ", 6, 3, 215.0, 27.2074, 77.9620),
        ]
    },
    {
        "route_code": "MUM-PUN-307",
        "route_name": "Mumbai (Dadar Asiad) - Vashi - Panvel - Lonavala - Pune (Swargate) Express",
        "corporation": "APSRTC",
        "origin": "Mumbai Dadar Asiad Terminal",
        "destination": "Pune Swargate Bus Station",
        "base_fare": 25.0,
        "per_stop_fare": 9.5,
        "distance_km": 165.0,
        "stops": [
            ("Mumbai Dadar Asiad Terminal", "ముంబై దాదర్ ఆసియాడ్", 1, 1, 0.0, 19.0178, 72.8478),
            ("Maitri Park Chembur", "మైత్రి పార్క్ చెంబూర్", 2, 1, 12.0, 19.0550, 72.9050),
            ("Vashi Highway Junction", "వాషి జంక్షన్", 3, 1, 24.0, 19.0770, 72.9980),
            ("Kharghar Three Star", "ఖార్ఘర్", 4, 2, 40.0, 19.0430, 73.0670),
            ("Panvel Bus Station", "పన్వేల్ బస్ స్టేషన్", 5, 2, 52.0, 18.9890, 73.1180),
            ("Lonavala Bus Stand", "లోనావాలా బస్ స్టాండ్", 6, 3, 105.0, 18.7548, 73.4072),
            ("Pune Swargate Bus Station", "పూణే స్వర్గేట్ బస్ స్టేషన్", 7, 3, 165.0, 18.5018, 73.8586),
        ]
    }
]

ALL_BUSES_DATA = [
    ("APSRTC-101", "AP-16-Z-1011", "APSRTC", 45, "Amaravati Garuda Plus AC"),
    ("APSRTC-102", "AP-07-TJ-2044", "APSRTC", 50, "Super Luxury 2+2 Air Suspension"),
    ("APSRTC-103", "AP-39-Y-5012", "APSRTC", 36, "Vennela Multi-Axle AC Sleeper"),
    ("APSRTC-104", "AP-26-W-6078", "APSRTC", 52, "Ultra Deluxe Express"),
    ("APSRTC-105", "AP-31-TA-7788", "APSRTC", 40, "Star Liner Non-AC Sleeper"),
    ("TGSRTC-201", "TS-09-Z-3055", "TGSRTC", 45, "Rajadhani AC Coach"),
    ("TGSRTC-202", "TS-08-UA-4066", "TGSRTC", 52, "Deluxe Metro Feeder EV"),
    ("TGSRTC-203", "TS-10-UB-5120", "TGSRTC", 38, "Lahari AC Sleeper Cum Seater"),
    ("TGSRTC-204", "TS-07-UC-9911", "TGSRTC", 48, "Garuda Plus Volvo B11R Multi-Axle"),
    ("TGSRTC-205", "TS-15-TA-8822", "TGSRTC", 55, "Super Luxury Intercity Express"),
]

def run_migration():
    if not os.path.exists(DB_PATH):
        print(f"Database file not found at {DB_PATH}")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    print("[BusPass] Updating buses...")
    for b_num, reg_num, corp, cap, model in ALL_BUSES_DATA:
        cursor.execute("SELECT id FROM buses WHERE bus_number = ?", (b_num,))
        if not cursor.fetchone():
            cursor.execute("""
                INSERT INTO buses (bus_number, reg_number, corporation, capacity, model, is_active)
                VALUES (?, ?, ?, ?, ?, 1)
            """, (b_num, reg_num, corp, cap, model))
    conn.commit()

    routes_added = 0
    stops_added = 0

    print("[BusPass] Updating routes & stops...")
    for r in ALL_ROUTES_DATA:
        cursor.execute("SELECT id FROM routes WHERE route_code = ?", (r["route_code"],))
        row = cursor.fetchone()
        if not row:
            cursor.execute("""
                INSERT INTO routes (route_code, route_name, corporation, origin, destination, base_fare, per_stop_fare, distance_km, is_active)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)
            """, (r["route_code"], r["route_name"], r["corporation"], r["origin"], r["destination"], r["base_fare"], r["per_stop_fare"], r["distance_km"]))
            route_id = cursor.lastrowid
            routes_added += 1
        else:
            route_id = row[0]

        # Get existing stops for this route
        cursor.execute("SELECT LOWER(stop_name) FROM stops WHERE route_id = ?", (route_id,))
        existing_stops = {s[0] for s in cursor.fetchall()}

        for en_name, te_name, order, stage, dist, lat, lng in r["stops"]:
            if en_name.strip().lower() not in existing_stops:
                cursor.execute("""
                    INSERT INTO stops (route_id, stop_name, stop_name_te, stop_order, stage_number, distance_km, latitude, longitude)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (route_id, en_name, te_name, order, stage, dist, lat, lng))
                stops_added += 1

    conn.commit()
    conn.close()
    print(f"[BusPass] Migration successful! Added {routes_added} routes and {stops_added} bus stops.")

if __name__ == "__main__":
    run_migration()
