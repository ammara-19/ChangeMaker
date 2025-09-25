class ChangeMaker:
    def __init__(self, charged, given):
        # Input validation
        if not isinstance(charged, int) or not isinstance(given, int):
            raise TypeError("Amounts must be integers (no decimals).")
        if charged < 0 or given < 0:
            raise ValueError("Amounts cannot be negative.")
        if given < charged:
            raise ValueError("Not enough money given!")

        self.charged = charged
        self.given = given
        self.change = given - charged
        self.breakdown = []  # will store tuples (name, count)

        self.values = [5000, 1000, 500, 100, 50, 20, 10, 5, 2, 1]
        self.names = [
            "5000 Rupee Note",
            "1000 Rupee Note",
            "500 Rupee Note",
            "100 Rupee Note",
            "50 Rupee Note",
            "20 Rupee Note",
            "10 Rupee Note",
            "5 Rupee Coin",
            "2 Rupee Coin",
            "1 Rupee Coin",
        ]

        self.make_change()

    def make_change(self):
        remaining = self.change
        for i in range(len(self.values)):
            count = remaining // self.values[i]
            if count > 0:
                self.breakdown.append((self.names[i], int(count)))
                remaining -= count * self.values[i]

    def __str__(self):
        result = [f"Total change: Rs {self.change}", "\nChange breakdown:"]
        for name, count in self.breakdown:
            result.append(f"{name}: {count}")
        return "\n".join(result)
