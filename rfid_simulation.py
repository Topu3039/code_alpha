class RFIDCard:
    def __init__(self, card_id, owner):
        self.card_id = card_id
        self.owner = owner
        self.is_blocked = False

    def block(self):
        self.is_blocked = True
        print(f"[INFO] {self.owner}'s card is now protected (RFID blocked).")

    def unblock(self):
        self.is_blocked = False
        print(f"[INFO] {self.owner}'s card is now vulnerable.")

class RFIDScanner:
    def scan(self, card):
        print("\n[SCANNING...]")

        if card.is_blocked:
            print("❌ Access Denied! RFID signal blocked.")
        else:
            print(f"✅ Card Detected: {card.card_id}")
            print(f"⚠️ Data Leak Risk! Unauthorized scan possible.")

# Simulation
card1 = RFIDCard("1234-5678", "Topu")

scanner = RFIDScanner()

# Without protection
scanner.scan(card1)

# Activate protection
card1.block()

# Try scanning again
scanner.scan(card1)