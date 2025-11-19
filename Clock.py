import tkinter as tk
import time
import math

# ------------------ Config ------------------
WINDOW_W, WINDOW_H = 600, 600
NEON_BG1 = "#061026"
NEON_BG2 = "#08263a"
NEON_ACCENT = "#00e6ff"
NEON_PINK = "#ff4dd2"
CLOCK_RADIUS = 200
CENTER = (WINDOW_W//2, WINDOW_H//2)
# -------------------------------------------

def hex_interp(c1, c2, t):
    """Linear interpolation between two hex colors"""
    r1, g1, b1 = int(c1[1:3],16), int(c1[3:5],16), int(c1[5:7],16)
    r2, g2, b2 = int(c2[1:3],16), int(c2[3:5],16), int(c2[5:7],16)
    r = int(r1 + (r2 - r1) * t)
    g = int(g1 + (g2 - g1) * t)
    b = int(b1 + (b2 - b1) * t)
    return f"#{r:02x}{g:02x}{b:02x}"

class NeonClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Neon Clock / Calendar")
        self.root.geometry(f"{WINDOW_W}x{WINDOW_H}")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(root, width=WINDOW_W, height=WINDOW_H, bg=NEON_BG1, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.pulse_phase = 0.0
        self.loop()

    def draw_gradient(self):
        self.canvas.delete("gradient")
        steps = WINDOW_H
        for i in range(steps):
            t = i / (steps-1)
            color = hex_interp(NEON_BG1, NEON_BG2, t)
            self.canvas.create_line(0, i, WINDOW_W, i, fill=color, tags="gradient")

    def draw_clock_face(self):
        # Neon pulsing border
        self.pulse_phase += 0.03
        pulse_t = (math.sin(self.pulse_phase)+1)/2
        color = hex_interp(NEON_ACCENT, NEON_PINK, pulse_t)
        x0, y0 = CENTER[0]-CLOCK_RADIUS-10, CENTER[1]-CLOCK_RADIUS-10
        x1, y1 = CENTER[0]+CLOCK_RADIUS+10, CENTER[1]+CLOCK_RADIUS+10
        self.canvas.create_oval(x0, y0, x1, y1, outline=color, width=4, tags="clock")

        # Main clock circle
        x0, y0 = CENTER[0]-CLOCK_RADIUS, CENTER[1]-CLOCK_RADIUS
        x1, y1 = CENTER[0]+CLOCK_RADIUS, CENTER[1]+CLOCK_RADIUS
        self.canvas.create_oval(x0, y0, x1, y1, outline=NEON_ACCENT, width=2, tags="clock")

        # Hour markers
        for i in range(12):
            angle = math.radians(i*30)
            x_inner = CENTER[0] + math.sin(angle)*(CLOCK_RADIUS-20)
            y_inner = CENTER[1] - math.cos(angle)*(CLOCK_RADIUS-20)
            x_outer = CENTER[0] + math.sin(angle)*CLOCK_RADIUS
            y_outer = CENTER[1] - math.cos(angle)*CLOCK_RADIUS
            self.canvas.create_line(x_inner, y_inner, x_outer, y_outer, fill=NEON_PINK, width=3, tags="clock")

    def draw_hands(self):
        now = time.localtime()
        sec = now.tm_sec
        min_ = now.tm_min
        hr = now.tm_hour % 12

        # Second hand
        angle = math.radians(sec*6)
        x = CENTER[0] + math.sin(angle)*(CLOCK_RADIUS-20)
        y = CENTER[1] - math.cos(angle)*(CLOCK_RADIUS-20)
        self.canvas.create_line(CENTER[0], CENTER[1], x, y, fill="#00ffff", width=2, tags="hands")

        # Minute hand
        angle = math.radians(min_*6 + sec*0.1)
        x = CENTER[0] + math.sin(angle)*(CLOCK_RADIUS-40)
        y = CENTER[1] - math.cos(angle)*(CLOCK_RADIUS-40)
        self.canvas.create_line(CENTER[0], CENTER[1], x, y, fill="#ff4dd2", width=4, tags="hands")

        # Hour hand
        angle = math.radians(hr*30 + min_*0.5)
        x = CENTER[0] + math.sin(angle)*(CLOCK_RADIUS-80)
        y = CENTER[1] - math.cos(angle)*(CLOCK_RADIUS-80)
        self.canvas.create_line(CENTER[0], CENTER[1], x, y, fill="#00ff99", width=6, tags="hands")

        # Center dot
        self.canvas.create_oval(CENTER[0]-6, CENTER[1]-6, CENTER[0]+6, CENTER[1]+6, fill=NEON_ACCENT, outline="", tags="hands")

    def draw_digital_time(self):
        now = time.localtime()
        time_str = time.strftime("%H:%M:%S", now)
        self.canvas.create_text(CENTER[0], CENTER[1]+CLOCK_RADIUS+40, text=time_str, font=("Segoe UI", 24, "bold"),
                                fill=NEON_ACCENT, tags="digital")

    def draw_calendar(self):
        now = time.localtime()
        date_str = time.strftime("%A, %d %B %Y", now)
        self.canvas.create_text(CENTER[0], CENTER[1]+CLOCK_RADIUS+80, text=date_str,
                                font=("Segoe UI", 16), fill=NEON_PINK, tags="calendar")

    def loop(self):
        self.draw_gradient()
        self.canvas.delete("clock")
        self.canvas.delete("hands")
        self.canvas.delete("digital")
        self.canvas.delete("calendar")

        self.draw_clock_face()
        self.draw_hands()
        self.draw_digital_time()
        self.draw_calendar()

        self.root.after(1000//30, self.loop)  # ~30 FPS smooth animation

# ------------------ Run App ------------------
def main():
    root = tk.Tk()
    app = NeonClock(root)
    root.mainloop()

if __name__ == "__main__":
    main()
