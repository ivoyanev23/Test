import tkinter as tk
import random

class FallingBallsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Falling Balls")
        self.root.geometry("400x500")

        # Canvas for drawing balls
        self.canvas = tk.Canvas(self.root, bg="white", width=400, height=400)
        self.canvas.pack(pady=10)

        # Button to spawn balls
        self.spawn_button = tk.Button(self.root, text="Click for Falling Balls!", command=self.spawn_ball, font=("Arial", 12))
        self.spawn_button.pack(pady=10)

        self.balls = []  # List to store ball data: {'id': canvas_id, 'vy': velocity_y}
        self.gravity = 0.5
        
        # Start the animation loop
        self.animate()

    def spawn_ball(self):
        # Random position and color
        x = random.randint(20, 380)
        y = 0
        radius = 15
        color = random.choice(["red", "blue", "green", "orange", "purple", "cyan"])
        
        # Draw ball
        ball_id = self.canvas.create_oval(x - radius, y - radius, x + radius, y + radius, fill=color, outline="black")
        
        # Add to list with initial velocity
        self.balls.append({'id': ball_id, 'vy': 0})

    def animate(self):
        for ball in self.balls[:]:  # Iterate over a copy to allow removal
            # Update velocity and position
            ball['vy'] += self.gravity
            self.canvas.move(ball['id'], 0, ball['vy'])
            
            # Check if ball is out of bounds
            pos = self.canvas.coords(ball['id'])
            if pos[3] > 400:  # If bottom y > canvas height
                self.canvas.delete(ball['id'])
                self.balls.remove(ball)

        # Schedule next frame (approx 60 FPS)
        self.root.after(16, self.animate)

if __name__ == "__main__":
    root = tk.Tk()
    app = FallingBallsApp(root)
    root.mainloop()
