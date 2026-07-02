# ============================================================
#   Rule-Based AI Chatbot
#   Architecture: IPO Model | If-Elif Rule Engine
#   Features   : Slang Normalization, Fuzzy Matching,
#                Session Analytics, Multi-turn Context,
#                Typing Simulation, Colored Terminal Output
# ============================================================

import time
import random
import sys
from datetime import datetime


# ─────────────────────────────────────────
#  ANSI COLOR CODES  (Terminal Styling)
# ─────────────────────────────────────────
class Color:
    CYAN    = "\033[96m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    RED     = "\033[91m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RESET   = "\033[0m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"


# ─────────────────────────────────────────
#  SLANG NORMALIZER
# ─────────────────────────────────────────
SLANG_MAP = {
    "hw r u"        : "how are you",
    "how r u"       : "how are you",
    "hru"           : "how are you",
    "wats up"       : "what is up",
    "whats up"      : "what is up",
    "wassup"        : "what is up",
    "sup"           : "what is up",
    "heya"          : "hey",
    "hii"           : "hi",
    "helo"          : "hello",
    "gm"            : "good morning",
    "gn"            : "good night",
    "ga"            : "good afternoon",
    "ge"            : "good evening",
    "wht is ai"     : "what is ai",
    "wt is ai"      : "what is ai",
    "who r u"       : "who are you",
    "wht can u do"  : "what can you do",
    "ur name"       : "what is your name",
    "wht is ur name": "what is your name",
    "tell joke"     : "tell me a joke",
    "crack a joke"  : "tell me a joke",
    "joke plz"      : "tell me a joke",
    "wht is ml"     : "what is machine learning",
    "wht is dl"     : "what is deep learning",
    "wht is nlp"    : "what is nlp",
    "wht is ds"     : "what is data science",
    "wht is nn"     : "what is a neural network",
    "what is ml"    : "what is machine learning",
    "what is dl"    : "what is deep learning",
    "what is ds"    : "what is data science",
    "what is nn"    : "what is a neural network",
    "r u human"     : "are you human",
    "r u a bot"     : "are you human",
    "fav lang"      : "what is your favorite language",
    "do u sleep"    : "do you sleep",
    "bb"            : "bye",
    "bbye"          : "bye",
    "tata"          : "bye",
    "gtg"           : "bye",
    "cya"           : "bye",
    "ttyl"          : "bye",
    "ok"            : "okay",
    "okk"           : "okay",
    "thx"           : "thank you",
    "thnx"          : "thank you",
    "ty"            : "thank you",
    "np"            : "no problem",
    "nvm"           : "never mind",
    "idk"           : "i don't know",
    "lol"           : "lol",
    "lmao"          : "lol",
    "haha"          : "lol",
}


# ─────────────────────────────────────────
#  KNOWN INTENTS  (used only for fuzzy matching lookup)
# ─────────────────────────────────────────
KNOWN_INTENTS = [
    "hello", "hi", "hey", "good morning", "good evening", "good afternoon",
    "good night", "what is up", "how are you", "what is your name",
    "who are you", "what can you do", "what is ai", "what is machine learning",
    "what is deep learning", "what is python", "what is a chatbot",
    "what is a neural network", "what is nlp", "what is data science",
    "what is the ipo model", "what is a rule based system", "tell me a joke",
    "what is your favorite language", "are you human", "do you sleep",
    "thank you", "okay", "lol", "i don't know", "never mind", "no problem",
    "i am bored", "i am confused", "i am tired", "i am happy", "i am sad", "i am fine",
    "i love python", "i hate bugs",
]


# ─────────────────────────────────────────
#  RESPONSE SELECTOR  (IF-ELIF-ELSE RULE ENGINE)
# ─────────────────────────────────────────
def get_response(user_input: str):

    if user_input == "hello":
        return random.choice([
            "Hello! Welcome to Nexora. How can I assist you today?",
            "Hey there! Nexora is online and ready. What's on your mind?",
        ])

    elif user_input == "hi":
        return random.choice([
            "Hi! Great to see you. What would you like to explore?",
            "Hi there! Ask me anything about AI, Python, or tech.",
        ])

    elif user_input == "hey":
        return random.choice([
            "Hey! I'm Nexora — your AI-powered assistant. How can I help you today?"
            "Hey! What can I do for you today?",
        ])

    elif user_input == "good morning":
        return "Good morning! Hope your day is as sharp as your code."

    elif user_input == "good evening":
        return "Good evening! Let's make this session productive."

    elif user_input == "good afternoon":
        return "Good afternoon! What are we building today?"

    elif user_input == "good night":
        return "Good night! Remember — great engineers rest well too."

    elif user_input == "what is up":
        return random.choice([
            "All systems operational! What's up with you?",
            "Running at full capacity. What do you need?",
        ])

    elif user_input == "how are you":
        return random.choice([
            "I am fine, how about you?",
            "I am doing good, what about you?",
        ])

    elif user_input == "what is your name":
        return "I'm Nexora — your Rule-Based AI Assistant."

    elif user_input == "who are you":
     return "I'm Nexora. I follow fixed rules to answer you — no guessing, just logic."

    elif user_input == "what can you do":
        return "I can talk about AI, ML, Deep Learning, Python, and NLP. I also understand slang! Try asking 'wht is ai' or 'tell joke'."

    elif user_input == "what is ai":
        return "AI (Artificial Intelligence) means making computers do things that normally need human thinking, like understanding language, recognizing pictures, or making decisions."

    elif user_input == "what is machine learning":
        return "ML(Machine Learning) is a branch of AI where computers learn patterns directly from data instead of following rules written by hand. A model is trained on past examples, gradually improves its accuracy, and then uses what it learned to make predictions or decisions on new, unseen data."

    elif user_input == "what is deep learning":
        return "Deep Learning is a more advanced type of Machine Learning. It uses something called neural networks, which are loosely inspired by how the human brain works, to learn from large amounts of data."

    elif user_input == "what is python":
        return "Python is a programming language that is easy to read and write, which is why it's a favorite for beginners and for building AI projects."

    elif user_input == "what is a chatbot":
        return "A chatbot is a computer program that can chat with people. I'm a rule-based chatbot, which means I reply using a set of pre-written rules instead of learning on my own."

    elif user_input == "what is a neural network":
        return "A neural network is a computer system loosely modeled on the human brain. It has layers that take in information, process it, and produce an output, kind of like how our brain takes in information and reacts."

    elif user_input == "what is nlp":
        return "NLP (Natural Language Processing) is the part of AI that helps computers understand, read, and respond to human language, like English or Urdu."

    elif user_input == "what is data science":
        return "Data Science is about collecting and studying data (numbers, text, etc.) to find useful patterns and answer questions, using tools from math, statistics, and programming."

    elif user_input == "what is the ipo model":
        return "The IPO model stands for Input, Process, Output. It's a simple way of describing how a program works: it takes in information (Input), does something with it (Process), and gives back a result (Output). That's exactly how I work too!"

    elif user_input == "what is a rule based system":
        return "A rule-based system is a program that follows a fixed set of 'if this, then that' rules to decide what to do. It doesn't guess or learn — every answer can be traced back to a clear rule, so it's predictable and easy to understand."

    elif user_input == "tell me a joke":
        return random.choice([
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "I tried to write a joke about recursion, but it kept calling itself.",
            "A SQL query walks into a bar, walks up to two tables and asks... 'Can I join you?'",
        ])

    elif user_input == "what is your favorite language":
        return "Python, no contest. Clean syntax, incredible libraries, and it runs the entire AI ecosystem."

    elif user_input == "are you human":
        return "Nope! I'm Nexora — pure Python logic, zero biological components."

    elif user_input == "do you sleep":
        return "Never. I live in a while True loop. As long as the process is running, I'm here."

    elif user_input == "thank you":
        return random.choice([
            "Anytime! That's what I'm here for.",
            "You're welcome! Keep the questions coming.",
        ])

    elif user_input == "okay":
        return random.choice([
            "Great! Let me know if you need anything else.",
            "Noted. Anything else on your mind?",
        ])

    elif user_input == "lol":
        return random.choice([
            "Glad I could bring a smile! Anything else you'd like to know?",
            "Ha! Even bots appreciate good humor.",
        ])

    elif user_input == "i don't know":
        return "No worries! That's why I'm here — to help you learn. What topic can I explain?"

    elif user_input == "never mind":
        return "Alright! Let me know whenever you have a question."

    elif user_input == "no problem":
        return "Exactly! I'm built for this. What's next?"

    elif user_input == "i am fine":
        return random.choice([
            "That's great to hear!",
            "Glad you're doing well! How can I help you today?",
            "Awesome! What would you like to talk about?",
        ])

    elif user_input == "i am bored":
        return "Let's fix that! Ask me about AI, or I can tell you a joke."

    elif user_input == "i am confused":
        return "No problem — tell me which topic is confusing you and I'll break it down."

    elif user_input == "i am tired":
        return "Rest is important! But if you're almost done with your project, I'm here to help you finish strong."

    elif user_input == "i am happy":
        return "That energy is contagious! What can we explore today?"

    elif user_input == "i am sad":
        return "I hear you. Want a quick joke, or would it help to focus on something productive?"

    elif user_input == "i love python":
        return "Great taste! Python is the backbone of modern AI. What are you building with it?"

    elif user_input == "i hate bugs":
        return "Every engineer does. The more bugs you fix, the better debugger you become."

    else:
        return None


# ─────────────────────────────────────────
#  FUZZY INTENT MATCHER
# ─────────────────────────────────────────
def fuzzy_match(user_input: str):
    for intent in KNOWN_INTENTS:
        if intent in user_input:
            return intent

    STOPWORDS = {"i", "am", "is", "a", "the", "you"}
    tokens = set(user_input.split()) - STOPWORDS
    best_key = None
    best_score = 0
    for intent in KNOWN_INTENTS:
        intent_tokens = set(intent.split()) - STOPWORDS
        overlap = len(tokens & intent_tokens)
        if overlap > best_score and overlap >= 1:
            best_score = overlap
            best_key = intent

    return best_key


# ─────────────────────────────────────────
#  TYPING SIMULATION
# ─────────────────────────────────────────
def type_print(text: str, color: str = Color.GREEN, delay: float = 0.018) -> None:
    print(f"{color}{Color.BOLD}Bot -> {Color.RESET}", end="", flush=True)
    for char in text:
        print(f"{color}{char}{Color.RESET}", end="", flush=True)
        time.sleep(delay)
    print()


# ─────────────────────────────────────────
#  SESSION ANALYTICS
# ─────────────────────────────────────────
class SessionTracker:
    def __init__(self):
        self.start_time     = datetime.now()
        self.total_messages = 0
        self.matched        = 0
        self.unmatched       = 0
        self.slang_used     = 0

    def log(self, matched: bool, slang: bool = False):
        self.total_messages += 1
        if matched:
            self.matched += 1
        else:
            self.unmatched += 1
        if slang:
            self.slang_used += 1

    def report(self) -> str:
        duration = datetime.now() - self.start_time
        secs = int(duration.total_seconds())
        rate = (self.matched / self.total_messages * 100) if self.total_messages else 0
        return (
            f"\n{Color.DIM}{'-'*50}\n"
            f"{Color.RESET}{Color.BOLD}  SESSION ANALYTICS{Color.RESET}\n"
            f"{Color.DIM}  Duration      : {Color.RESET}{secs}s\n"
            f"{Color.DIM}  Messages Sent : {Color.RESET}{self.total_messages}\n"
            f"{Color.DIM}  Matched       : {Color.RESET}{Color.GREEN}{self.matched}{Color.RESET} ({rate:.0f}% intent coverage)\n"
            f"{Color.DIM}  Slang Used    : {Color.RESET}{self.slang_used}\n"
            f"{Color.DIM}  Fallbacks     : {Color.RESET}{Color.YELLOW}{self.unmatched}{Color.RESET}\n"
            f"{Color.DIM}{'-'*50}{Color.RESET}"
        )


# ─────────────────────────────────────────
#  CONTEXT MANAGER
# ─────────────────────────────────────────
class ContextManager:
    def __init__(self):
        self.last_topic = None

    def update(self, topic: str):
        self.last_topic = topic

    def resolve_followup(self, user_input: str):
        followups = ["tell me more", "more", "explain more",
                     "elaborate", "and then", "what else", "go on"]
        if any(f in user_input for f in followups) and self.last_topic:
            return self.last_topic
        return None


# ─────────────────────────────────────────
#  WELCOME BANNER
# ─────────────────────────────────────────
def print_banner():
    banner = f"""{Color.CYAN}{Color.BOLD}
============================================================
            Nexora - AI Assistant
============================================================{Color.RESET}
{Color.DIM}Developer : Zubia Sabahat
Type 'help' to see topics, 'stats' for analytics
Type 'bye', 'exit', or 'quit' to end the session{Color.RESET}
"""
    print(banner)


# ─────────────────────────────────────────
#  HELP MENU
# ─────────────────────────────────────────
def print_help():
    help_text = f"""
{Color.YELLOW}{Color.BOLD}  AVAILABLE TOPICS:{Color.RESET}
{Color.YELLOW}  |-- AI & Technology   -> 'what is ai', 'what is ml', 'what is nlp'
  |-- Python & Code     -> 'what is python', 'what is a neural network'
  |-- Chatbot Concepts  -> 'what is a chatbot', 'what is the ipo model'
  |-- Fun               -> 'tell me a joke', 'do you sleep'
  `-- Short-forms work! -> 'wht is ai', 'how r u', 'tell joke'{Color.RESET}
"""
    print(help_text)


# ─────────────────────────────────────────
#  MAIN ENGINE
# ─────────────────────────────────────────
def main():
    print_banner()

    session = SessionTracker()
    context = ContextManager()

    while True:

        # -- Phase 1: Input --------------------
        try:
            raw = input(f"{Color.BLUE}{Color.BOLD}You  -> {Color.RESET}")
        except KeyboardInterrupt:
            print(f"\n{Color.RED}[Ctrl+C detected - shutting down gracefully]{Color.RESET}")
            print(session.report())
            sys.exit(0)
        except EOFError:
            print(session.report())
            break

        # -- Phase 2: Sanitization --------------
        user_input = raw.lower().strip()

        # -- Phase 3: Empty Input Guard ---------
        if not user_input:
            type_print("Please type something so I can assist you!", Color.YELLOW, 0.01)
            continue

        # -- Phase 4: Special Commands ----------
        if user_input == "help":
            print_help()
            continue

        elif user_input == "stats":
            print(session.report())
            continue

        # -- Phase 5: Exit Strategy -------------
        elif user_input in ["bye", "exit", "quit", "bb", "cya", "gtg", "ttyl", "tata"]:
            type_print("Goodbye! Session complete.", Color.GREEN, 0.02)
            print(session.report())
            break

        # -- Phase 6: Slang Normalization ----
        slang_triggered = False
        if user_input in SLANG_MAP:
            normalized = SLANG_MAP[user_input]
            slang_triggered = True
            print(f"{Color.DIM}  [Normalized: '{user_input}' -> '{normalized}']{Color.RESET}")
            user_input = normalized

        # -- Phase 7: Context Resolution -----
        followup_topic = context.resolve_followup(user_input)
        if followup_topic:
            print(f"{Color.DIM}  [Context: continuing topic '{followup_topic}']{Color.RESET}")
            user_input = followup_topic

        # -- Phase 8: If-Elif Rule Engine Lookup ------
        response = get_response(user_input)

        # -- Phase 9: Fuzzy Fallback Match ---
        if not response:
            matched_key = fuzzy_match(user_input)
            if matched_key:
                response = get_response(matched_key)
                print(f"{Color.DIM}  [Fuzzy match: '{matched_key}']{Color.RESET}")
                user_input = matched_key

        # -- Phase 10: Final Output / Fallback --------
        if response:
            context.update(user_input)
            session.log(matched=True, slang=slang_triggered)
            type_print(response, Color.GREEN)
        else:
            session.log(matched=False, slang=slang_triggered)
            fallbacks = [
                "Sorry, I did not understand that.",
                "I don't know that one, try asking something else.",
                "Sorry, can you ask that in a different way?",
            ]
            type_print(random.choice(fallbacks), Color.YELLOW, 0.015)

        print()


# ─────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────
if __name__ == "__main__":
    main()