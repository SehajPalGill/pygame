import tkinter
import random

ROWS = 25
COLS = 25
TILE_SIZE = 25
WINDOW_WIDTH = TILE_SIZE * COLS
WINDOW_HEIGHT = TILE_SIZE * ROWS
game_over = False
score = 0
high_score = 0

class Tile:
    def __init__(self,x,y):
        self.x = x
        self.y = y

window = tkinter.Tk()
window.title("Snake")
window.resizable(False, False)

canvas = tkinter.Canvas(window, bg="black", width=WINDOW_WIDTH, height=WINDOW_HEIGHT, borderwidth=0, highlightthickness=0)

canvas.pack()
window.update()

window_width= window.winfo_width()
window_height=window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()
window_x= int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

snake = Tile(5*TILE_SIZE, 5*TILE_SIZE)

food = Tile(10*TILE_SIZE, 10*TILE_SIZE)
snake_body = []
velocityX=0
velocityY=0

def change_direction(e):
    global velocityX, velocityY

    if game_over and e.keysym == "space":
        restart()

    if e.keysym in ("Up", "w") and velocityY != 1:
        velocityX = 0
        velocityY = -1
    elif e.keysym in ("Down", "s") and velocityY != -1:
        velocityX = 0 
        velocityY = 1
    elif e.keysym in ("Right", "d") and velocityX != -1:
        velocityX = 1
        velocityY = 0
    elif e.keysym in ("Left", "a") and velocityX != 1:
        velocityX = -1
        velocityY = 0
def check():
    global game_over
    if snake.x < 0 or snake.x >= WINDOW_WIDTH or snake.y < 0 or snake.y >= WINDOW_HEIGHT or any(snake.x == tile.x and snake.y == tile.y for tile in snake_body):
        game_over = True
    


def move():
    global snake, score, Tile
    if (snake.x == food.x) and (snake.y == food.y):
        snake_body.append(Tile(food.x, food.y))
        score +=1
        food.x = random.randint(0, COLS-1) * TILE_SIZE
        food.y = random.randint(0, ROWS-1) * TILE_SIZE
        while any(food.x == tile.x and food.y == tile.y for tile in snake_body):
            food.x = random.randint(0, COLS-1) * TILE_SIZE
            food.y = random.randint(0, ROWS-1) * TILE_SIZE
    for i in range(len(snake_body)-1, 0, -1):
        snake_body[i].x = snake_body[i-1].x
        snake_body[i].y = snake_body[i-1].y
    if len(snake_body) > 0:
        snake_body[0].x = snake.x
        snake_body[0].y = snake.y
    snake.x += velocityX * TILE_SIZE  
    snake.y += velocityY * TILE_SIZE
    

def draw():
    global snake, score, high_score
    move()
    canvas.delete("all")
    if score > high_score:
        high_score = score
    else:
        high_score = high_score
    check()
    if (game_over):
        canvas.create_text(window_width/2, window_height/2 - 15, text=f"GAME OVER  |  SCORE: {score}", fill="#FFFFFF")
        canvas.create_text(window_width/2, window_height/2 + 10, text=f"HIGH SCORE: {high_score}", fill="#FFD700")
        canvas.create_text(window_width/2, window_height/2 + 35, text="PRESS SPACE TO RESTART", fill="#AAAAAA")
        return
    canvas.create_rectangle(food.x, food.y, food.x+TILE_SIZE, food.y+TILE_SIZE, fill = "#FF0000")
    canvas.create_rectangle(snake.x, snake.y, snake.x+TILE_SIZE, snake.y+TILE_SIZE, fill="#00FF00")
    for tile in snake_body:
        canvas.create_rectangle(tile.x, tile.y, tile.x + TILE_SIZE, tile.y+TILE_SIZE, fill="#00FF00")
    canvas.create_text(1.5*TILE_SIZE, TILE_SIZE, text=f"SCORE: {score}", fill="#FFFFFF")
    canvas.create_text(WINDOW_WIDTH - 3*TILE_SIZE, TILE_SIZE, text=f"BEST: {high_score}", fill="#FFD700")
    window.after(100, draw)

def restart():
    global snake, food, snake_body, velocityX, velocityY, game_over, score, high_score
    snake=Tile(5*TILE_SIZE, 5*TILE_SIZE)
    food=Tile(10*TILE_SIZE, 10*TILE_SIZE)
    game_over = False
    snake_body.clear()
    velocityX = 0
    velocityY = 0
    score = 0
    draw()
    

draw()

window.bind("<KeyRelease>", change_direction)

window.mainloop()