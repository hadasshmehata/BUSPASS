# BUSPASS — Voice-First Intelligent Hybrid ETM
## Scaler Hackathon Round 2 | APSRTC & TGSRTC Hybrid Transit System

> **Tagline:** *Faster Ticketing. Inclusive Travel. Less Paper.*  
> **Conductor-First Electronic Ticket Machine (ETM) Prototype**  
> **Passenger Independence:** Passengers do NOT require a smartphone, internet access, an account, or any installed application. The conductor operates BusPass directly through the touch-friendly ETM terminal.

---

## 1. Quick Start — Unified Single-Port Application

The entire application runs as a unified web application through a single browser address on port **8080**:

```bash
docker compose up
```

### Access Endpoint:
- **Unified Web Application (Frontend & Backend):** [http://localhost:8080](http://localhost:8080)
- **API Documentation (Swagger UI):** [http://localhost:8080/docs](http://localhost:8080/docs)
- **Health Check Endpoint:** [http://localhost:8080/health](http://localhost:8080/health)

> **Architecture:** A built-in Nginx reverse proxy serves the React dashboard from `/` and forwards all `/api/...` calls to the FastAPI backend over Docker's internal container network. Users interact with a single origin without opening separate ports.

To view running containers:
```bash
docker compose ps
```

To stop containers:
```bash
docker compose down
```

---

## 2. Demonstration Credentials

Pre-seeded bootstrap accounts for hackathon evaluation:

| Role | Corporation | Username | Password | Full Name | Badge / Duty |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Conductor** | **APSRTC** | `conductor1` | `pass123` | Rajesh Kumar | `AP-COND-401` · Vijayawada-Ongole Express |
| **Conductor** | **TGSRTC** | `conductor2` | `pass123` | Srinivas Rao | `TG-COND-402` · Hyderabad-Warangal Express |
| **Administrator** | **State Transit** | `admin` | `admin123` | Transit Operations Director | `ADM-001` · Cross-Network Oversight |

> **Pro Tip:** In the frontend, clicking the **"Demo Sign-In"** button in the top navigation reveals **1-Click Login** buttons for all accounts.

---

## 2.1 Transit Network & Bus Stop Coverage (17 Routes · 169+ Stops)

BusPass features an extensive transit network spanning **APSRTC**, **TGSRTC**, and **National Inter-State Corridors** with **169 mapped bus stops**, bilingual stop definitions (English + Telugu for multilingual voice recognition), GPS coordinates for proximity chimes, and stage-wise fare tariffs:

- **APSRTC Corridors:**
  - `AP-101`: Vijayawada (PNBS) - Guntur - Ongole Express (8 stops)
  - `AP-102`: Vijayawada (PNBS) - Rajahmundry - Visakhapatnam Coastal Express (12 stops)
  - `AP-103`: Vijayawada (PNBS) - Nellore - Tirupati Central (Garuda Express) (11 stops)
  - `AP-104`: Tirupati Central - Kadapa - Kurnool (Rayalaseema Express) (10 stops)
  - `AP-105`: Visakhapatnam - Vizianagaram - Srikakulam (North Coastal Express) (8 stops)
  - `AP-106`: Kurnool - Nandyal - Markapur - Guntur (Palnadu Express) (8 stops)
- **TGSRTC Corridors:**
  - `TG-201`: Hyderabad (MGBS) - Jangaon - Warangal (Kakatiya Express) (10 stops)
  - `TG-202`: Hyderabad (JBS) - Siddipet - Karimnagar - Godavarikhani Express (9 stops)
  - `TG-203`: Hyderabad (MGBS) - Jadcherla - Mahabubnagar - Kurnool (Palamuru Express) (10 stops)
  - `TG-204`: Hyderabad (JBS) - Kamareddy - Nizamabad - Nirmal - Adilabad Express (10 stops)
  - `TG-205`: Hyderabad (MGBS) - Choutuppal - Nalgonda - Miryalaguda Express (8 stops)
  - `TG-206`: Hyderabad City Metro Express (Patancheru - Ameerpet - Koti - LB Nagar) (14 stops)
  - `TG-207`: Hyderabad (MGBS) - Suryapet - Khammam - Bhadrachalam Express (9 stops)
- **Inter-State & National Express Corridors:**
  - `HYD-VJA-301`: Hyderabad (MGBS) - Suryapet - Vijayawada (PNBS) Inter-State (11 stops)
  - `HYD-BLR-302`: Hyderabad (MGBS) - Kurnool - Anantapur - Bengaluru (Majestic) (12 stops)
  - `VJA-CHE-304`: Vijayawada (PNBS) - Nellore - Chennai (CMBT Koyambedu) (10 stops)
  - `HYD-PUN-303`: Hyderabad (MGBS) - Zaheerabad - Solapur - Pune (Swargate) (9 stops)
  - `BLR-CHE-305`: Bengaluru (Majestic) - Hosur - Vellore - Chennai (CMBT) (8 stops)
  - `DEL-AGR-306`: Delhi (ISBT Kashmere Gate) - Noida - Mathura - Agra (ISBT) (6 stops)
  - `MUM-PUN-307`: Mumbai (Dadar Asiad) - Vashi - Panvel - Lonavala - Pune (Swargate) (7 stops)

---

## 3. Core Architecture & Implemented Priorities

### Priority 1: Voice-First Ticketing (Main Innovation)
- **Web Speech API:** No paid AI API keys required.
- **Multilingual Support:** English (`en-IN`), Telugu (`te-IN`), and Hindi (`hi-IN`) with instant language selector.
- **Natural Language Parsing Engine:** Extracts destination, passenger counts (digits, English words, Telugu: *ఒకటి*, *రెండు*, *మూడు*, *నలుగురు*, *ఐదు*, Hindi: *एक*, *दो*, *तीन*, *चार*, *पांच*), ticket type, and payment mode.
- **Ambiguous Destination Handling:** If a command matches multiple stops (e.g. *Guntur*, *Hyderabad*), the ETM prompts the conductor to choose from matching candidate stops.
- **Mandatory Conductor Confirmation Dialog:** Before any ticket is issued, destination, passenger count, and itemized fare are displayed in a confirmation modal. The ticket is created **only after conductor confirmation**.
- **Manual Ticket Entry Fallback:** Accessible at any moment via search/dropdown if mic is unavailable or in noisy environments.

### Priority 2: Real Ticketing Engine
- **Individual & Group Tickets:** When issuing a group ticket (e.g., 3 passengers), the backend creates **one parent transaction ID** and **separate individual ticket records** (`BP-YYYYMMDD-XXXXXX-1`, `BP-YYYYMMDD-XXXXXX-2`, ...).
- **Separate QR Codes:** Each traveler gets an individual QR code with their own category and fare.
- **Fare Tariff Engine:** Base fare + per-stop stage tariffs with concessions: Adult (100%), Child (50% off), Student (50% off), Senior (40% off).
- **Payment Recording:** Cash with auto-change calculation, simulated UPI QR, and simulated Transit SmartCard.
- **Cancellation & Refunds:** Real-time cancellation invalidates the QR code and records a refund transaction.

### Priority 3: QR Ticketing & Verification
- **High-Density SVG/Canvas QR:** Contains only signed verification tokens, never private banking or payment data.
- **Verification Terminal:**
  - **First Scan:** Validates authenticity, updates SQLite status to `USED`, logs verifier badge and UTC timestamp.
  - **Second Scan (Duplicate Prevention):** Immediately blocks duplicate boarding with `ALREADY_USED` rejection.
  - **Cancelled / Forged:** Detects refunded passes and forged signatures.
- **Offline Limitation Transparency:** Offline validation verifies cryptographic signatures; multi-device duplicate protection settles upon central sync.

### Priority 4: APSRTC + TGSRTC Live Transport Feeds
- **Real-Time GTFS-RT Proxy:**
  - **APSRTC:** `https://maps.reclaim.city/apsrtc/rt/vehicle_positions.json`, `trip_updates.json`, `status.json`
  - **TGSRTC:** `https://maps.reclaim.city/tgsrtc/rt/vehicle_positions.json`, `trip_updates.json`, `status.json`
- **Telemetry Display:** Real latitude, longitude, bearing, speed (km/h), and route identifiers.
- **Feed Freshness:** `LIVE` / `STALE` / `UNAVAILABLE` status indicators with 20s auto-refresh.
- **Attribution:** Clearly attributed as *Reclaim.city Open Transit GTFS-RT Mirror (independent community source; not an official government API)*.

### Priority 5: GPS Destination Alerts
- **Hardware GPS Geolocation:** Uses conductor device GPS (`navigator.geolocation.watchPosition`) when permitted.
- **Proximity Alerts & Chimes:** Calculates distance to upcoming stops via Haversine formula. Plays an audio chime when within 1.5 km of an upcoming stop to alert disembarking travelers.
- **Manual Progression Fallback:** Full manual step progression if GPS is disabled or unavailable indoors.

### Priority 6: Offline-First Operation
- **Local IndexedDB Persistence (`BusPassOfflineDB`):** Conductor can issue tickets without internet connectivity.
- **Sync Dispatcher:** Caches tickets locally, tracks pending count, and flushes to `/api/tickets/sync-offline` upon reconnection without data loss across browser refreshes.

### Priority 7 & 8: Conductor ETM & Admin Dashboard
- **Touch-Friendly ETM Layout:** Minimal taps, fast route/corporation switching (APSRTC / TGSRTC), quick tickets.
- **Admin Fleet & Financial Oversight:** Database-backed KPIs, APSRTC vs TGSRTC comparison, hourly throughput trend (Chart.js), payment method revenue share, and live QR verification audit trail.

---

## 4. Status of External Integrations

| Service / Integration | Status | Implementation Details |
| :--- | :--- | :--- |
| **APSRTC Live GTFS-RT** | **Fully Implemented** | Proxied from reclaim.city mirror with gzip decompression and 20s auto-refresh. |
| **TGSRTC Live GTFS-RT** | **Fully Implemented** | Proxied from reclaim.city mirror with live telemetry tracking. |
| **Web Speech API** | **Fully Implemented** | Browser native speech recognition in English, Telugu, and Hindi without third-party API keys. |
| **Device Hardware GPS** | **Fully Implemented** | Browser `navigator.geolocation` with proximity chime and manual fallback. |
| **Offline Storage (IndexedDB)** | **Fully Implemented** | Local pending queue with automated batch synchronization. |
| **QR Code Verification** | **Fully Implemented** | Cryptographic verification with strict single-use duplicate protection. |
| **Razorpay / Live Bank Gateways**| **Simulated Gateway** | Mock payment gateway references used to enable complete evaluation without real merchant credentials. |
| **Official Government APIs** | **Independent Mirror** | Independent open-data mirror (`reclaim.city`) used with explicit source attribution. |

---

## 5. End-to-End Test Execution Summary

The test suite was executed against the live Docker containers:
1. `GET /health` &rarr; `status: healthy`, `database: connected`
2. `POST /api/auth/login` &rarr; Authenticated Rajesh Kumar (APSRTC) and Srinivas Rao (TGSRTC)
3. `POST /api/routes/calculate-fare` &rarr; Calculated Vijayawada-Ongole fare with Senior concession
4. `POST /api/tickets/group` &rarr; Issued 3 individual tickets with separate IDs (`BP-...-1`, `BP-...-2`, `BP-...-3`) linked to 1 parent group transaction
5. `POST /api/tickets/verify` (First scan) &rarr; `Status: VALID` (Marked `USED`)
6. `POST /api/tickets/verify` (Second scan) &rarr; `Status: ALREADY_USED` (**Duplicate boarding strictly blocked**)
7. `GET /api/transit/live/status` &rarr; Confirmed `LIVE` feeds for both APSRTC and TGSRTC
8. `GET /api/transit/live/APSRTC/vehicles` &rarr; Streamed real vehicle coordinates and velocities
9. `POST /api/tickets/sync-offline` &rarr; Synced offline-created ticket to central SQLite database
10. `GET /api/admin/corporation-comparison` &rarr; Reported live revenue split across APSRTC and TGSRTC
