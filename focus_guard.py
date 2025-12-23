import time
import json
import os
import sys
from datetime import datetime
from plyer import notification
import pygetwindow as gw

# --- LOCKED CONFIGURATION ---
# These are the rules you've set for him.
STUDY_MINS = 55
BREAK_MINS = 5
TOTAL_CYCLES = 4

# Blacklist: Games and Time-wasters
DISTRACTING_APPS = ["minecraft", "roblox", "youtube", "discord", "netflix", "steam", "fortnite", "valorant"]

# Whitelist: Educational exceptions
WHITELIST_KEYWORDS = ["magnet brains", "physics wallah", "pw", "khan academy", "math", "physics", "python", "tutorial", "wikipedia"]

class FocusGuard:
    def __init__(self):
        self.cycle = 1
        self.distractions = 0
        self.total_study_seconds = 0
        # This ensures the log file stays in the same folder as the .exe
        self.base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
        self.log_file = os.path.join(os.path.dirname(sys.executable), "focus_history.json")

    def notify(self, title, message):
        try:
            notification.notify(title=title, message=message, app_name="Focus Guard", timeout=7)
        except:
            pass

    def check_focus(self):
        try:
            active_window = gw.getActiveWindowTitle()
            if not active_window:
                return True, None

            title = active_window.lower()
            is_distracted = any(app in title for app in DISTRACTING_APPS)
            
            if is_distracted:
                is_educational = any(edu in title for edu in WHITELIST_KEYWORDS)
                if is_educational:
                    return True, f"Educational Content ({active_window})"
                else:
                    return False, active_window
            return True, None
        except:
            return True, None

    def run_timer(self, minutes, mode):
        seconds = minutes * 60
        label = "STUDY MODE" if mode == "study" else "BREAK TIME"
        
        while seconds > 0:
            mins, secs = divmod(seconds, 60)
            timer_text = f"{mins:02d}:{secs:02d}"
            
            if mode == "study" and seconds % 5 == 0:
                focused, app = self.check_focus()
                if not focused:
                    self.distractions += 1
                    print(f"\n[!] ALERT: Distraction detected -> {app}")
                    self.notify("STAY FOCUSED!", f"I see you opened {app}. Back to work!")
            
            print(f"[{label}] Cycle {self.cycle}/{TOTAL_CYCLES} | Time: {timer_text} | Violations: {self.distractions}", end="\r")
            
            time.sleep(1)
            seconds -= 1
            if mode == "study": self.total_study_seconds += 1
        print("\n" + "="*50)

    def finish(self):
        target = STUDY_MINS * TOTAL_CYCLES * 60
        efficiency = (self.total_study_seconds / target) * 100
        score = max(0, efficiency - (self.distractions * 2))
        
        print("\n" + "!"*20 + " SESSION COMPLETE " + "!"*20)
        print(f"Total Study Time: {self.total_study_seconds // 60} minutes")
        print(f"Distractions Caught: {self.distractions}")
        print(f"FINAL FOCUS SCORE: {score:.1f}%")
        
        # Save results
        data = {"date": str(datetime.now().strftime("%Y-%m-%d %H:%M")), "score": round(score, 1), "distractions": self.distractions}
        try:
            logs = []
            if os.path.exists(self.log_file):
                with open(self.log_file, "r") as f: logs = json.load(f)
            logs.append(data)
            with open(self.log_file, "w") as f: json.dump(logs, f, indent=4)
        except: pass

        print("\nYour focus data has been logged.")
        input("\nPress Enter to close Focus Guard...")

    def start(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print("🛡️  FOCUS GUARD v1.0 - Active Monitoring Enabled")
        print(f"Target: {TOTAL_CYCLES} cycles of {STUDY_MINS}m focus.")
        print("-" * 50)
        
        try:
            for i in range(TOTAL_CYCLES):
                self.cycle = i + 1
                self.run_timer(STUDY_MINS, "study")
                if self.cycle < TOTAL_CYCLES:
                    self.notify("Take a break!", "5 minute break starts now.")
                    self.run_timer(BREAK_MINS, "break")
                    self.notify("Break Over", "Ready for the next cycle?")
                    input("\nPress Enter to start next Study Cycle...")
            self.finish()
        except KeyboardInterrupt:
            print("\n\nGuard stopped by user.")
            self.finish()

if __name__ == "__main__":
    app = FocusGuard()
    app.start()