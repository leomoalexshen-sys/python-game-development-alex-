import pgzrun

WIDTH = 1000
HEIGHT = 659

qnum = 0
time_left = 10
count = 0

q = []

gameover = False

message = "Welcome to the Quiz Game! You are on question " + str(qnum) + " out of 10."

mbox = Rect(0, 0, 1000, 130)

qbox = Rect(30, 140, 760, 140)
tbox = Rect(810, 140, 160, 140)

abox1 = Rect(30, 310, 365, 140)
abox2 = Rect(425, 310, 365, 140)
abox3 = Rect(30, 480, 365, 140)
abox4 = Rect(425, 480, 365, 140)

abox = [abox1, abox2, abox3, abox4]

sbox = Rect(810, 310, 160, 310)

def timer():
    global time_left
    if time_left:
        time_left -= 1
    else:
        game_over()

def draw():
    screen.blit("background", (0, 0))
    screen.draw.textbox(message, mbox, color="white")
    screen.draw.rect(qbox, color="yellow")
    screen.draw.rect(tbox, color="red")
    for box in abox:
        screen.draw.rect(box, color="green")
    screen.draw.rect(sbox, color="orange")
    screen.draw.textbox(str(time_left), tbox, color="red")
    screen.draw.textbox("SKIP", sbox, color="orange")
    screen.draw.textbox(question[0].strip(), qbox, color = "yellow")
    daoption = 1
    for b in abox:
        screen.draw.textbox(question[daoption].strip(), b, color = "green")
        daoption += 1

def read():
    global count, q
    abc = open("q.txt", "r")
    for a in abc:
        q.append(a.strip())
        count += 1
    abc.close()

def read_next():
    global qnum
    qnum += 1
    return q.pop(0).split(";")

def game_over():
    global gameover, time_left, message
    time_left = 0
    if qnum == 10:
        message = "WOW YOU COMPLETED THE QUIZ! WELL DONE!!!"
    else:
        message = "Game Over! You finished question " + str(qnum) + " out of 10. Better luck next time!"
    gameover = True

def game_completed():
    global gameover, time_left, message
    time_left = 0
    message = "WOW YOU COMPLETED THE QUIZ! WELL DONE!!!"
    gameover = True

def next_level():
    global time_left, message, question
    if q and not gameover:
        time_left = 10
        message = "Welcome to the Quiz Game! You are on question " + str(qnum) + " out of 10."
        question = read_next()
    else:
        game_over()

def on_mouse_down(pos):
    theoption = 1
    for c in abox:
        if c.collidepoint(pos):
            if theoption == int(question[5]):
                if qnum == 10:
                    game_completed()
                else:
                    next_level()
            else:
                game_over()
        theoption += 1
    if sbox.collidepoint(pos):
        game_over()

read()
question = read_next()
clock.schedule_interval(timer, 1.0)
pgzrun.go()