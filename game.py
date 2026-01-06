# Derek Liu anf9kj
# Max Shavers gdn9hc


#Description: Street fighter style-esque like game where two plays fight each other.
#Basic Features:
#1 user input: user can move fighter around and control actions such as punch/block
#2 Game Over: Once a user's health bar is depleted, the game is over and the other player will win
#3 Graphics/Images: Implement background images for setting and graphics for different actions along with images for power ups
#Additional Features:
#1 restart from game over: user can play the game again once they are defeated or have won
#2 sprite animations: animations included for actions such as walking and punching/blocking
#3 Two players simultaneously: There will be two characters for two people to control
#4 health bar: health bar will be on top of the screen of each user to show how close they are to winning/losing.

#Checkpoint2 changes:
#everything from import uvage to uvage.timer_loop
import uvage
health1 = 700
health2 = 700
score = 0
camera = uvage.Camera(800, 600)

game_on=True
def setup():
    global camera, character1, character2, facing_right1, facing_left1, m_character1, r_character1, r_character2, frame, m_character2, a_character1, a_character2, p_frame, health1, health2, healthbar1, healthbar2, random_x, player1, player2, KO
    character1 = uvage.from_image(50, 425, "c1rest.png")
    character2 = uvage.from_image(750,425, "c2rest.png")
    character1.scale_by(0.8)
    character2.flip()
    facing_right1 = True
    facing_left1 = True
    r_character1 = uvage.load_sprite_sheet("c1rest.png", 1, 1)
    r_character2 = uvage.load_sprite_sheet("c2rest.png", 1, 1)
    m_character1 = uvage.load_sprite_sheet("c1moving.png", rows=2, columns=9)
    m_character2 = uvage.load_sprite_sheet("c2moving.png", rows=2, columns=9)
    a_character1 = uvage.load_sprite_sheet("c1action.png",2, 9)
    a_character2 = uvage.load_sprite_sheet("c2action.png", 2, 9)
    healthbar1 = uvage.from_color(0, 80, "red", health1, 50)
    healthbar2 = uvage.from_color(800, 80, "red", health2, 50)
    frame = 0
    p_frame = 0
    player1 = uvage.from_text(60, 25, "Player 1", 40, "white")
    player2 = uvage.from_text(740, 25, "Player 2", 40, "white")
    KO = uvage.from_text(400, 80, "K.O", 40, "yellow", bold = True)


def display():
    global camera, character1, character2, healthbar1, healthbar2, player1,player2, KO
    camera.clear("black")
    background = uvage.from_image(400, 300, 'fbackground.gif')

    background.scale_by(1.15)
    camera.draw(background)
    camera.draw(character1)
    camera.draw(character2)
    camera.draw(healthbar1)
    camera.draw(healthbar2)
    camera.draw(player1)
    camera.draw(player2)
    camera.draw(KO)

def x_movement():
    global facing_right1, frame, facing_left1,is_moving1, is_moving2, game_on
    if game_on == True:
        #character 1 movement
        is_moving2 = False
        is_moving1 = False
        if uvage.is_pressing("d"):
            if not facing_right1:
                facing_right1 = True
                character1.flip()
            is_moving1 = True
            character1.x += 8
        if uvage.is_pressing("a"):
            if facing_right1:
                facing_right1 = False
                character1.flip()
            is_moving1 = True
            character1.x -= 8
        if is_moving1 == False:
            character1.image = r_character1[0]
        else:
            frame += .3
            if frame >= 12:
                frame = 0
            character1.image = m_character1[int(frame)]
        #character 2 movement

        if uvage.is_pressing("right arrow"):
            if facing_left1:
                facing_left1 = False
                character2.flip()
            is_moving2 = True
            character2.x += 8
        if uvage.is_pressing("left arrow"):
            if not facing_left1:
                facing_left1 = True
                character2.flip()
            is_moving2 = True
            character2.x -= 8
        if is_moving2 == False:
            character2.image = r_character2[0]
        else:
            frame += .3
            if frame >= 12:
                frame = 0
            character2.image = m_character2[int(frame)]
    if character1.x < 0:
        character1.x = 0
    if character1.x > 800:
        character1.x = 800
    if character2.x < 0:
        character2.x = 0
    if character2.x > 800:
        character2.x = 800
def punch():
    global p_frame, health1, health2,game_on
    if game_on:
        if uvage.is_pressing("s"):
            p_frame += 0.3
            if p_frame >= 3:
                p_frame = 0
            character1.image = a_character1[int(p_frame)+7]
            if character1.touches(character2):
                health2 -= 20
                healthbar2.size = [health2, 50]


        if uvage.is_pressing("down arrow"):
            p_frame += 0.3
            if p_frame >= 3:
                p_frame = 0
            character2.image = a_character2[int(p_frame) + 7]
            if character2.touches(character1):
                health1 -= 20
                healthbar1.size = [health1, 50]


def y_movement():
   global character1, character2, floor, game_on,game_over
   floor = uvage.from_color(400, 470, "Green", 900, 0)

   if game_on == True:
       character1.yspeed += 1
       character2.yspeed += 1
       if character1.bottom_touches(floor):
           character1.yspeed = 0
           if uvage.is_pressing("w"):
               character1.yspeed = - 22
       if character2.bottom_touches(floor):
           character2.yspeed = 0
           if uvage.is_pressing("up arrow"):
               character2.yspeed = - 22

def game():
    global game_on, health1, health2,game_over, is_moving1, is_moving2, character1, character2
    if health1 >= 0 and health2 >= 0:
        game_on = True
    if game_on == True:
        game_over=False
        character1.move_speed()
        character2.move_speed()
    if health1 <= 0 or health2 <= 0:
        game_on = False
        game_over= True
        character1.x = character1.x
        character2.x = character2.x
        camera.draw(uvage.from_text(400, 200, "Game Over", 40, "Red", bold=False))
        camera.draw(uvage.from_text(400, 300, "Press R to Restart Game", 40, "Red", bold=False))
        if health1 <= 0 and health2 <= 0 and game_over ==True:
            camera.draw(uvage.from_text(400, 250, "TIE", 40, "Red", bold=False))
        elif health1 <= 0 and game_over == True:
            camera.draw(uvage.from_text(400, 250, "Player 2 Wins", 40, "Red", bold=False))
        elif health2 <= 0 and game_over == True:
            camera.draw(uvage.from_text(400, 250, "Player 1 Wins", 40, "Red", bold=False))

    if uvage.is_pressing("r"):
        game_over = False
        game_on = True
        health1 = 700
        health2 = 700
        setup()


def tick():
    global health1, health2
    display()
    x_movement()
    punch()
    y_movement()
    game()
    camera.display()




setup()
ticks_per_second = 30
uvage.timer_loop(ticks_per_second, tick)