def generate_alerts(predictions):
    print("\n🔹 Checking for Threats...\n")

    attack_count = 0

    for i, pred in enumerate(predictions):
        if pred != 0:  # assuming 0 = normal
            print(f"⚠️ ALERT: Threat detected at index {i}")
            attack_count += 1

    print(f"\nTotal Threats Detected: {attack_count}")