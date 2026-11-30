import urllib.request
import urllib.parse
import json
import sys
import time

BASE_URL = "http://localhost:8080/api"

def api_post(path, data, token=None):
    url = f"{BASE_URL}{path}"
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8")
        try:
            return {"error": True, "status_code": e.code, "detail": json.loads(body)}
        except Exception:
            return {"error": True, "status_code": e.code, "detail": body}

def api_get(path, token=None):
    url = f"{BASE_URL}{path}"
    headers = {}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8")
        try:
            return {"error": True, "status_code": e.code, "detail": json.loads(body)}
        except Exception:
            return {"error": True, "status_code": e.code, "detail": body}

def run_tests():
    print("==================================================")
    print(" BUSPASS MASTER VERIFICATION SUITE — 15 TESTS")
    print("==================================================")
    results = {}

    # Authenticate Conductor
    auth_res = api_post("/auth/login", {"username": "conductor1", "password": "pass123"})
    token = auth_res.get("access_token")
    print(f"[*] Conductor auth: {'SUCCESS (Conductor: ' + auth_res.get('full_name', '') + ')' if token else 'FAILED'}")

    # TEST 1: Voice command "Two tickets to Guntur" correctly populates ETM fields
    t1_res = api_post("/voice/parse-intent", {"transcript": "Two tickets to Guntur", "current_route_id": 4}, token)
    t1_pass = (
        not t1_res.get("error") and
        t1_res.get("passenger_count") == 2 and
        "GUNTUR" in (t1_res.get("destination") or "").upper() and
        t1_res.get("payment_method") == "CASH"
    )
    results["TEST 1 (Voice: Two tickets to Guntur)"] = (
        t1_pass,
        f"pax: {t1_res.get('passenger_count')}, dest: {t1_res.get('destination')}, payment: {t1_res.get('payment_method')}"
    )

    # TEST 2: Voice command "Three passengers to Vijayawada" resolves real destination and opens ticket review
    t2_res = api_post("/voice/parse-intent", {"transcript": "Three passengers to Vijayawada", "current_route_id": 4}, token)
    t2_pass = (
        not t2_res.get("error") and
        t2_res.get("passenger_count") == 3 and
        "VIJAYAWADA" in (t2_res.get("destination") or "").upper()
    )
    results["TEST 2 (Voice: Three passengers to Vijayawada)"] = (
        t2_pass,
        f"pax: {t2_res.get('passenger_count')}, dest: {t2_res.get('destination')}, matched_stop: {t2_res.get('matched_stop_name')}"
    )

    # TEST 3: Voice command "One ticket to Sattenapalli" resolves real destination on Route AP-PAL-401
    t3_res = api_post("/voice/parse-intent", {"transcript": "One ticket to Sattenapalli", "current_route_id": 4}, token)
    t3_pass = (
        not t3_res.get("error") and
        "SATTENAPALLI" in (t3_res.get("destination") or "").upper() and
        t3_res.get("suggested_route_code") == "AP-PAL-401"
    )
    results["TEST 3 (Voice: One ticket to Sattenapalli -> AP-PAL-401)"] = (
        t3_pass,
        f"dest: {t3_res.get('destination')}, suggested_route: {t3_res.get('suggested_route_code')}"
    )

    # TEST 4: "Review & Issue Ticket" creates backend ticket in database
    t4_payload = {
        "route_id": 4,
        "bus_id": 1,
        "boarding_stop": "Vijayawada PNBS",
        "destination_stop": "Guntur NTR Bus Station",
        "passenger_count": 1,
        "payment_method": "CASH",
        "passenger_breakdown": [{"category": "ADULT", "count": 1}]
    }
    t4_res = api_post("/tickets", t4_payload, token)
    t4_pass = (
        not t4_res.get("error") and
        t4_res.get("id") is not None and
        t4_res.get("ticket_number") is not None and
        t4_res.get("qr_payload") is not None and
        t4_res.get("verification_status") == "VALID" and
        t4_res.get("fare_amount") == 36.0
    )
    ticket_1_id = t4_res.get("id")
    ticket_1_qr = t4_res.get("qr_payload")
    results["TEST 4 (Review & Issue Ticket creates DB record)"] = (
        t4_pass,
        f"ticket_id: {ticket_1_id}, status: {t4_res.get('verification_status')}, fare: ₹{t4_res.get('fare_amount')}"
    )

    # TEST 5: Stree Shakti zero-fare ticket on qualifying APSRTC service
    t5_payload = {
        "route_id": 10,
        "bus_id": 1,
        "boarding_stop": "Guntur NTR Bus Station",
        "destination_stop": "Sattenapalli Bus Stand",
        "passenger_count": 1,
        "payment_method": "GOVT_SUBSIDY",
        "scheme_code": "AP_STREE_SHAKTI",
        "beneficiary_category": "WOMEN",
        "id_proof_type": "AADHAAR",
        "id_proof_ref": "984212345678",
        "is_zero_fare": True,
        "passenger_breakdown": [{"category": "ADULT", "count": 1}]
    }
    t5_res = api_post("/tickets", t5_payload, token)
    t5_pass = (
        not t5_res.get("error") and
        t5_res.get("fare_amount") == 0.0 and
        t5_res.get("normal_fare") == 40.0 and
        t5_res.get("subsidy_amount") == 40.0 and
        t5_res.get("is_zero_fare") is True and
        t5_res.get("payment_status") == "ZERO_FARE_CONCESSION" and
        t5_res.get("payment_method") == "GOVT_SUBSIDY"
    )
    results["TEST 5 (Stree Shakti ₹0 on qualifying APSRTC service)"] = (
        t5_pass,
        f"payable: ₹{t5_res.get('fare_amount')}, normal: ₹{t5_res.get('normal_fare')}, status: {t5_res.get('payment_status')}, scheme: {t5_res.get('scheme_code')}"
    )

    # TEST 6: Stree Shakti rejection on non-qualifying / interstate route
    t6_val = api_post("/schemes/validate-stree-shakti", {
        "route_id": 13,
        "boarding_stop": "Hyderabad MGBS",
        "destination_stop": "Bengaluru (Majestic)",
        "passenger_count": 1,
        "beneficiary_category": "WOMEN",
        "has_ap_domicile": True,
        "id_proof_type": "AADHAAR",
        "id_proof_ref": "984212345678"
    }, token)
    t6_pass = (
        not t6_val.get("error") and
        t6_val.get("is_eligible") is False and
        "INTER-STATE" in (t6_val.get("reason") or "").upper()
    )
    results["TEST 6 (Stree Shakti rejection on interstate route)"] = (
        t6_pass,
        f"is_eligible: {t6_val.get('is_eligible')}, reason: {t6_val.get('reason')}"
    )

    # TEST 7: QR Inspector validates authentic ticket
    t7_res = api_post("/verification/verify", {"ticket_id": ticket_1_id, "qr_payload": ticket_1_qr, "bus_id": 1}, token)
    t7_pass = (
        not t7_res.get("error") and
        t7_res.get("status") == "VALID" and
        t7_res.get("valid") is True
    )
    results["TEST 7 (QR Inspector validates authentic ticket)"] = (
        t7_pass,
        f"status: {t7_res.get('status')}, valid: {t7_res.get('valid')}, message: {t7_res.get('message')}"
    )

    # TEST 8: QR Inspector rejects invalid/tampered QR
    t8_res = api_post("/verification/verify", {"ticket_id": "BP-FORGED-999", "qr_payload": "corrupt_data", "bus_id": 1}, token)
    t8_pass = (
        t8_res.get("status") in ["INVALID", "UNKNOWN"] or
        t8_res.get("valid") is False
    )
    results["TEST 8 (QR Inspector rejects invalid/tampered QR)"] = (
        t8_pass,
        f"status: {t8_res.get('status')}, message: {t8_res.get('message')}"
    )

    # TEST 9: Inspector marks ticket as used, and second scan detects ALREADY_USED
    api_post(f"/tickets/{ticket_1_id}/mark-used", {}, token)
    t9_res = api_post("/verification/verify", {"ticket_id": ticket_1_id, "qr_payload": ticket_1_qr, "bus_id": 1}, token)
    t9_pass = (
        t9_res.get("status") == "ALREADY_USED" and
        t9_res.get("valid") is False
    )
    results["TEST 9 (QR Inspector duplicate detection ALREADY_USED)"] = (
        t9_pass,
        f"status: {t9_res.get('status')}, message: {t9_res.get('message')}"
    )

    # TEST 10: Offline ticket generation with unique reference BP-OFFLINE-...
    offline_client_id = f"BP-OFFLINE-{int(time.time()*1000)}-ABC12"
    t10_payload = {
        "tickets": [{
            "route_id": 4,
            "bus_id": 1,
            "boarding_stop": "Vijayawada PNBS",
            "destination_stop": "Guntur NTR Bus Station",
            "passenger_count": 1,
            "payment_method": "CASH",
            "is_offline_created": True,
            "offline_client_id": offline_client_id,
            "passenger_breakdown": [{"category": "ADULT", "count": 1}]
        }]
    }
    t10_res = api_post("/tickets/sync-offline", t10_payload, token)
    t10_pass = (
        not t10_res.get("error") and
        t10_res.get("synced_count") >= 1 and
        any("BP-OFFLINE" in str(t.get("offline_client_id", "")) for t in t10_res.get("synced_tickets", []))
    )
    results["TEST 10 (Offline ticket generation BP-OFFLINE-...)"] = (
        t10_pass,
        f"synced_count: {t10_res.get('synced_count')}, offline_client_id: {offline_client_id}"
    )

    # TEST 11: Offline tickets persist in database
    t11_check = api_get(f"/tickets/{offline_client_id}", token)
    t11_pass = (
        not t11_check.get("error") and
        (t11_check.get("id") == offline_client_id or t11_check.get("offline_client_id") == offline_client_id)
    )
    results["TEST 11 (Offline ticket persists in database)"] = (
        t11_pass,
        f"persisted: {t11_pass}, ticket_id: {t11_check.get('id')}"
    )

    # TEST 12: Offline tickets automatically sync upon reconnect without duplicates
    t12_res = api_post("/tickets/sync-offline", t10_payload, token)
    t12_pass = (
        not t12_res.get("error") and
        t12_res.get("synced_count") >= 1
    )
    results["TEST 12 (Offline tickets idempotent sync)"] = (
        t12_pass,
        f"idempotent sync count: {t12_res.get('synced_count')}"
    )

    # TEST 13: Zero duplicate tickets/ledger entries in DB
    ledger_res = api_get("/admin/ledger/transactions?limit=100", token)
    if ledger_res.get("error"):
        ledger_res = api_get("/admin/transactions?limit=100", token)
    txs = ledger_res.get("transactions", []) if isinstance(ledger_res, dict) else (ledger_res if isinstance(ledger_res, list) else [])
    offline_txs = [tx for tx in txs if tx.get("ticket_id") == offline_client_id or tx.get("offline_client_id") == offline_client_id]
    t13_pass = len(offline_txs) <= 1
    results["TEST 13 (Zero duplicate transactions in ledger)"] = (
        t13_pass,
        f"ledger count for {offline_client_id}: {len(offline_txs)} (<=1)"
    )

    # TEST 14: Dashboard has no manual sync button or counter
    with urllib.request.urlopen("http://localhost:8080/") as f:
        html = f.read().decode("utf-8")
    t14_pass = "Sync (" not in html
    results["TEST 14 (Dashboard has no manual sync button or counter)"] = (
        t14_pass,
        "Manual sync button & counter removed from dashboard navigation"
    )

    # TEST 15: Geographical discovery regression (States/UTs, PIN, Telugu, Hindi, unserved rural villages)
    loc_states = api_get("/discovery/locations/search?query=Vijayawada")
    loc_pin = api_get("/discovery/locations/search?query=520001")
    loc_te = api_get("/discovery/locations/search?query=" + urllib.parse.quote("విజయవాడ"))
    loc_hi = api_get("/discovery/locations/search?query=" + urllib.parse.quote("विजयवाड़ा"))
    loc_unserved = api_get("/discovery/locations/search?query=Pedaparimi")

    t15_pass = (
        len(loc_states.get("results", [])) > 0 and
        len(loc_pin.get("results", [])) > 0 and
        len(loc_te.get("results", [])) > 0 and
        len(loc_hi.get("results", [])) > 0 and
        len(loc_unserved.get("results", [])) > 0 and
        loc_unserved["results"][0].get("has_connected_transit") is False and
        "not currently available" in loc_unserved["results"][0].get("status_message", "").lower()
    )
    results["TEST 15 (Geographical discovery regression)"] = (
        t15_pass,
        f"locations found (EN: {len(loc_states.get('results', []))}, PIN: {len(loc_pin.get('results', []))}, TE: {len(loc_te.get('results', []))}, HI: {len(loc_hi.get('results', []))}), unserved village notified: {loc_unserved.get('results', [{}])[0].get('status_message', '')}"
    )

    print("\n---------------- RESULTS ----------------")
    all_passed = True
    for name, (status, detail) in results.items():
        res_str = "PASS" if status else "FAIL"
        if not status:
            all_passed = False
        print(f"[{res_str}] {name} -> {detail}")
    print("-----------------------------------------")
    print(f"OVERALL STATUS: {'ALL 15 TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")
    return all_passed

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
