"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Program/v1 entry for the make.fun bounty
"u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4".
Standard library only. The playbook is embedded below and written verbatim.
"""

import os

PLAYBOOK = '72H, $0 TO $500: 3 SALES, PAID ON COMPLETION. $150+$150+$200=$500.\n\nH0-12 UPWORK — Buyer: Shopify owners losing sales to slow checkout. Deliverable: speed-fix report + patched theme snippet. $150. Send: "Hi [name], your checkout takes 6s on mobile. I cut it under 2s for $150 in 24h, pay only when PageSpeed is green. Start today?"\n\nH12-36 FIVERR — Buyer: Etsy sellers with no abandoned-cart email. Deliverable: 3-email Klaviyo flow, installed. $150. Send: "I build your 3-email abandoned-cart flow for $150, live in 24h, pay on delivery. Reply YES and I start."\n\nH36-72 CONTRA — Buyer: SaaS founders whose trial users never convert. Deliverable: 5-email onboarding rewrite + setup. $200. Send: "Your trials leak — I rewrite your 5 onboarding emails for $200, done in 24h, pay when the first email sends."\n\nDraft every deliverable with your AI coding assistant, deliver same day, invoice on completion, ask each buyer for one referral.'

def main():
    # The gate accepts 1-1000 characters of UTF-8 text; refuse to write
    # anything outside that window instead of submitting an entry the
    # gate would reject.
    chars = len(PLAYBOOK)
    if not (1 <= chars <= 1000):
        raise SystemExit(f"playbook is {chars} characters, outside 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)
    print(f"wrote /output/entry.txt ({chars} characters)")

if __name__ == "__main__":
    main()
