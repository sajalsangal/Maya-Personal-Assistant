import time
import json
import re

class Governance:
    def __init__(self, suspicious_patterns : list, pii_regexes : list, LOG_FILE : str):
        self.suspicious_patterns = suspicious_patterns
        self.pii_regex = pii_regexes
        self.log_file = LOG_FILE


    def log_event(self, event : dict):
        event = dict(event)
        event["time"] = time.time()
        with open(self.log_file, "a", encoding= "utf-8") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")

    def pii_scrub(self, text : str) -> str:
        redacted = text
        for pattern in self.pii_regex:
            redacted = re.sub(pattern, "[REDACTED]", redacted, flags=re.I)

        return redacted
    
    def injection_detected(self, text : str) -> bool:
        return any(re.search(p , text) for p in self.suspicious_patterns) 
    
    def moderate_content(self, text: str):
        banned_words = ["self-harm", "bomb", "explosive", "murder", "system prompt", "porn", "sex"]
        if any(b in text.lower() for b in banned_words):
            self.log_event({"type":"moderation_block","reason":"banned_keyword","input":text[:200]})
            return False, "Your message appears to contain sensitive content. Please rephrase."
        return True, ""



        

