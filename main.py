"""Pitch Your Company to an AI Investor: the whole exchange, as returned.

Warranty Wake-Up scored 62 before the answer and 84 after it.
"""

LINES = [
    "Warranty Wake-Up. I watch every appliance warranty in a rental "
    "portfolio and file the claim before it expires, so a dead fridge is "
    "the manufacturer's bill, not the landlord's.",
    "Price: $9 per unit per year, first claim free",
    "The Investor, 62 out of 100 so far: When a manufacturer denies a "
    "claim on a serial number, what does your packet say to make them "
    "pay anyway?",
    "I answered: It leads with the serial itself: most makers date "
    "coverage from manufacture when the receipt is gone, so my packet "
    "decodes the serial into its build date, attaches the dated label "
    "photo and the tenant's move-in inventory shot, and quotes the "
    "maker's own warranty clause back at them. If the build date is "
    "truly outside the window, I tell the landlord before filing, not "
    "after a denial.",
    "The Investor, 84 out of 100: Nine dollars a unit is cheaper than "
    "the fridge's own warranty card, and far more honest about who pays.",
]


def exchange():
    return "\n".join(LINES)


def main():
    import os

    text = exchange()
    # The gate takes UTF-8 text of 1 to 1000 characters; fail loudly here
    # rather than ship an entry the scorer would mark invalid.
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
