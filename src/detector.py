import re

# Each rule: (name, regex pattern, risk points). Points add up to a score.
RULES = [
    ("asks for PIN/OTP", r"\b(send|share|give|confirm|enter)\b.{0,30}\b(pin|otp|password)\b", 40),
    ("sent-by-mistake / reversal", r"\b(sent (you )?(money )?by mistake|reversal|refund)\b", 30),
    ("urgency", r"\b(urgent\w*|immediately|act now|expires? today)\b", 15),
    ("prize / lottery", r"\b(you (have )?won|winner|lottery|claim your)\b", 25),
    ("contains a link", r"https?://\S+|\bbit\.ly/\S+", 15),
    ('account threat', r'\b(account|sim|line)\b.{0,40}\b(blocked|deactivated|closed|withheld)\b',30),
]

def analyze(message: str) -> dict:
    text = message.lower()
    # Honest warnings like "never share your PIN" must not count as scams,
    # so we cut those sentences out before checking the rules.
    text = re.sub(r"\b(never|do not|don't)\s+(share|give|send)\b[^.]*", "", text)

    score, reasons = 0, []
    for name, pattern, points in RULES:
        if re.search(pattern, text):   # each rule counts once
            score += points
            reasons.append(name)

    score = min(score, 100)
    verdict = "HIGH RISK" if score >= 60 else "SUSPICIOUS" if score >= 30 else "LOW RISK"
    return {"score": score, "verdict": verdict, "reasons": reasons}