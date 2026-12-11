
import re
import getpass
COMMON_PASSWORDS = {"password","123456","123456789","qwerty","12345678","12345","1234567","111111","123123","abc123","password1","admin","letmein","welcome","monkey"}
class PasswordChecker:
    def __init__(self, password):
        self.password = password
        self.score = 0
        self.feedback = []
    def _check_length(self):
        length = len(self.password)
        if length >= 16: self.score += 3
        elif length >= 12: self.score += 2
        elif length >= 8:
            self.score += 1
            self.feedback.append("Use at least 12 characters")
        else: self.feedback.append("Password is too short (Min 8)")
    def _check_variety(self):
        checks = {"lowercase (a-z)": r"[a-z]", "uppercase (A-Z)": r"[A-Z]", "digit (0-9)": r"[0-9]", "symbol (@#$)": r"[!@#$%^&*]"}
        for label, pattern in checks.items():
            if re.search(pattern, self.password): self.score += 1
            else: self.feedback.append(f"Missing {label}")
    def _check_common(self):
        if self.password.lower() in COMMON_PASSWORDS:
            self.feedback.append("This is a very common password!")
            return True
        return False
    def _check_patterns(self):
        if re.search(r"(.)\1{2,}", self.password):
            self.feedback.append("Avoid repeated like 'aaa'")
            self.score -= 1
        if re.search(r"(abc|123|qwe|xyz)", self.password.lower()):
            self.feedback.append("Avoid sequential like '123'")
            self.score -= 1
    def evaluate(self):
        if self._check_common(): return "WEAK", self.feedback, 0
        self._check_length()
        self._check_variety()
        self._check_patterns()
        if self.score >= 6: return "STRONG", self.feedback, self.score
        elif self.score >= 4: return "MEDIUM", self.feedback, self.score
        else: return "WEAK", self.feedback, self.score
def main():
    print("=" * 45)
    print("   PASSWORD STRENGTH CHECKER")
    print("=" * 45)
    password = input("Enter your password: ")
    if not password:
        print("Password cannot be empty.")
        return
    checker = PasswordChecker(password)
    strength, feedback, score = checker.evaluate()
    print("-" * 45)
    print(f"RESULT : {strength}")
    print(f"SCORE  : {score} / 7")
    print("-" * 45)
    if feedback:
        print("Recommendations:")
        for tip in feedback: print(f"  - {tip}")
    else: print("Excellent! Strong password!")
    print("Check completed.")
if __name__ == "__main__":
    main()