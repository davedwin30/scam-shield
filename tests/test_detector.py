import unittest
from src.detector import analyze

class TestDetector(unittest.TestCase):
    def test_scam_asking_for_pin(self):
        r = analyze("I sent you money by mistake. Share your PIN to confirm urgently")
        self.assertEqual(r["verdict"], "HIGH RISK")

    def test_real_warning_is_not_flagged(self):
        r = analyze("Reminder: never share your PIN with anyone, even our staff.")
        self.assertEqual(r["verdict"], "LOW RISK")

    def test_prize_with_link_is_not_low(self):
        r = analyze("You have won 5,000,000 UGX! Claim at http://bit.ly/x")
        self.assertNotEqual(r["verdict"], "LOW RISK")

    def test_account_blocked_threat(self):
        r = analyze('Your MTN account will be blocked today, call this number urgently to verify')
        self.assertNotEqual(r['verdict'], 'LOW RISK')

if __name__ == "__main__":
    unittest.main()