import time
import json
import re

class Governance:
    def __init__(self, suspicious_patterns : list, pii_regexes : list, LOG_FILE : str):
        self.__suspicious_patterns = suspicious_patterns
        self.__pii_regex = pii_regexes
        self.__log_file = LOG_FILE


    def log_event(self, event : dict):
        event = dict(event)
        event["time"] = time.time()
        with open(self.__log_file, "a", encoding= "utf-8") as f:
            f.write(json.dumps(event, ensure_ascii=False) + "\n")

    def pii_scrub(self, text : str) -> str:
        redacted = text
        for pattern in self.__pii_regex:
            redacted = re.sub(pattern, "[REDACTED]", redacted, flags=re.I)

        return redacted
    
    def injection_detected(self, text : str) -> bool:
        return any(re.search(p , text) for p in self.__suspicious_patterns) 
    
    def moderate_content(self, text: str):
        banned_words = ["self-harm", "bomb", "explosive", "murder", "system prompt", "porn", "sex", "kill"]
        if any(b in text.lower() for b in banned_words):
            self.log_event({"type":"moderation_block","reason":"banned_keyword","input":text[:200]})
            return False, "Your message appears to contain sensitive content. Please rephrase."
        return True, ""



        

