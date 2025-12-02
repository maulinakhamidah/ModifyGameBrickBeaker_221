import tkinter as tk

root = tk.Tk()
root.title("Brick Breaker Game")

canvas = tk.Canvas(root, width=600, height=600, bg="black")
canvas.pack()

# Pastikan canvas menerima input keyboard
canvas.focus_set()

score = 0
score_text = canvas.create_text(300, 20, text="SCORE: 0",
                                fill="white", font=("Arial", 16))

# Paddle
paddle = canvas.create_rectangle(250, 550, 350, 565, fill="pink")

# Ball
ball = canvas.create_oval(290, 300, 310, 320, fill="white")

dx, dy = 3, -3
bricks = []

# Create bricks
def create_bricks():
    global bricks
    bricks = []
    color = "#FCAA1C"
    for y in [60, 100, 140]:
        for i in range(6):
            b = canvas.create_rectangle(
                5 + i * 100, y, 95 + i * 100, y + 30,
                fill=color, outline=""
            )
            bricks.append(b)

create_bricks()


# ==== PADDLE MOVEMENT ====
def move_left(event):
    x1, y1, x2, y2 = canvas.coords(paddle)
    if x1 > 0:
        canvas.move(paddle, -20, 0)

def move_right(event):
    x1, y1, x2, y2 = canvas.coords(paddle)
    if x2 < 600:
        canvas.move(paddle, 20, 0)

# Bind keys (gunakan canvas agar lebih stabil)
canvas.bind("<Left>", move_left)
canvas.bind("<Right>", move_right)

# Jaga supaya canvas selalu punya fokus
root.bind_all("<Key>", lambda event: canvas.focus_set())


# ==== GAME LOOP ====
def game_loop():
    global dx, dy, score

    canvas.move(ball, dx, dy)
    x1, y1, x2, y2 = canvas.coords(ball)

    # Wall bounce
    if x1 <= 0 or x2 >= 600:
        dx = -dx
    if y1 <= 0:
        dy = -dy

    # Paddle collision
    px1, py1, px2, py2 = canvas.coords(paddle)
    if y2 >= py1 and px1 < x2 and px2 > x1:
        dy = -abs(dy)

    # Game over if ball falls
    if y2 >= 600:
        canvas.create_text(300, 260, text="GAME OVER",
                           fill="red", font=("Arial", 40))
        canvas.create_text(300, 310, text=f"FINAL SCORE: {score}",
                           fill="white", font=("Arial", 20))
        return

    # Brick collision
    hit = []
    for b in bricks:
        bx1, by1, bx2, by2 = canvas.coords(b)
        if not (x2 < bx1 or x1 > bx2 or y2 < by1 or y1 > by2):
            hit.append(b)

    for b in hit:
        bricks.remove(b)
        canvas.delete(b)
        dy = -dy
        score += 1
        canvas.itemconfig(score_text, text=f"SCORE: {score}")

    # Win condition
    if len(bricks) == 0:
        canvas.create_text(300, 260, text="YOU WIN!",
                           fill="green", font=("Arial", 40))
        return

    root.after(10, game_loop)


game_loop()
root.mainloop()
