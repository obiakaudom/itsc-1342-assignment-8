
# [OBIAKA UDOM] - Assignment 8
import json

def analyze_capture_records(records):
    report = {
        "protocols": {},
        "unique_destinations": []
    }

    unique_dsts = set()

    for pkt in records:
        # Safely extract protocol
        proto = pkt.get("proto", "UNKNOWN")

        if not isinstance(proto, str):
            proto = "UNKNOWN"

        proto = proto.upper()

        report["protocols"][proto] = report["protocols"].get(proto, 0) + 1

        # Extract destination
        if "dst" in pkt and isinstance(pkt["dst"], str):
            unique_dsts.add(pkt["dst"])

    # Convert set into sorted list
    report["unique_destinations"] = sorted(list(unique_dsts))

    return report


# Execution on your capture
if __name__ == "__main__":
    with open("capture.json", "r") as f:
        data = json.load(f)

    summary = analyze_capture_records(data)

    print("LIVE CAPTURE SUMMARY:")
    print(json.dumps(summary, indent=4))
