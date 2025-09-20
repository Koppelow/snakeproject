import sys, pygame
import time
import json
from gameboard import Gameboard


class Game: 

    BLACK = (0, 0, 0)
    WHITE = (200, 200, 200)
    gameboard = None
    size = width, height = 1280, 720 
    black = 0, 0, 0
    points = 0
    screen = pygame.display.set_mode(size)
    clock = pygame.time.Clock()
    speed = 100
    pygame.mixer.init()
    start_sound = pygame.mixer.Sound("start.mp3")
    bodyicon = pygame.image.load("bodyicon.jpeg")
    headicon = pygame.image.load("headicon.png")
    highscore = 0
    playing_bgm = False


    # initialize game
    def initialize(self): 
        pygame.init()
        pygame.display.set_caption("Snake Ultimate")
        pygame.mixer.init()
        self.display_menu()


    # main menu 
    def display_menu(self):
        BLACK = (0, 0, 0)
        WHITE = (200, 200, 200)
        menu_font = pygame.font.SysFont('Roboto', 45) 
        color_light = (200,200,200) 
        height = self.screen.get_height()
        width = self.screen.get_width()
        menu_buttons = ["Start", "Options", "Quit"]
        selected = 0
        start_text = menu_font.render('Start' , True , BLACK)
        options_text = menu_font.render('Options' , True , WHITE)  
        imp = pygame.image.load("title.png")
        imp2 = pygame.image.load("title2.png")
        imp = pygame.transform.scale(imp, (float(width) * 0.5, float(height) * 0.075))
        imp2 = pygame.transform.scale(imp2, (float(width) * 0.5, float(height) * 0.075))
        menu_character = pygame.image.load("menucharacter.png")
        menu_character2 = pygame.image.load("menucharacter2.png")
        # start menu music
        pygame.mixer.music.load("menuMusic.mp3")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1,0.0)
        animation_time = 0
        current_title_img = imp
        current_char_img = menu_character
        

        while True: 
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_RETURN:
                        if selected == 0:
                            pygame.mixer.music.stop()
                            playing_bgm = False
                            self.screen.fill(BLACK)
                            self.screen.fill(WHITE)
                            self.start_sound.set_volume(0.5)
                            self.start_sound.play()
                            pygame.display.update() 
                            time.sleep(0.5)
                            self.screen.fill(BLACK)
                            self.run()
            self.screen.fill(BLACK) 
            # display title in the middle of the screen
            if animation_time > 200: 
                if current_title_img == imp:
                    current_title_img = imp2
                else: 
                    current_title_img = imp
                if current_char_img == menu_character:
                    current_char_img = menu_character2
                else: 
                    current_char_img = menu_character
                animation_time = 0
            
            self.screen.blit(current_title_img, (int(float(width) * 0.25) , int(float(height) * 0.15)))
            self.screen.blit(current_char_img, (int(float(width) * 0.125) , int(float(height) * 0.50)))
            animation_time += 1
            if selected == 0: 
                pygame.draw.rect(self.screen,(255, 255, 255),[width/1.75,height/2, width/4, height/16]) 
                self.screen.blit(start_text, (width/1.75 + 20, height/2 + height/75)) 
            else: 
                pygame.draw.rect(self.screen,WHITE,[width/1.75,height/2, width/4, height/16]) 
                self.screen.blit(start_text, (width/1.75 + 20, height/2) + height/75) 

            if selected == 1: 
                pygame.draw.rect(self.screen,(255, 255, 255),[width/1.75,height/1.75, width/4, height/16]) 
                self.screen.blit(options_text, (width/1.75 + 20, height/1.75 + height/75)) 
            elif selected == 2: 
                pygame.draw.rect(self.screen, BLACK,[width/1.75,height/1.75, width/4, height/16]) 
                self.screen.blit(options_text, (width/1.75 + 20, height/1.75 + height/75))
            pygame.display.update() 

        
    # starts a snake game
    def run(self): 
        if self.gameboard == None:
            self.setStage(1)
        r = True
        while r:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                if event.type == pygame.KEYDOWN: 
                    if event.key == pygame.K_LEFT: 
                        self.gameboard.changeDirection("left")
                    elif event.key == pygame.K_RIGHT: 
                        self.gameboard.changeDirection("right")
                    elif event.key == pygame.K_UP:
                        self.gameboard.changeDirection("up")
                    elif event.key == pygame.K_DOWN:
                        self.gameboard.changeDirection('down')
                    elif event.key == pygame.K_RETURN: 
                        self.gameboard._playing_bgm = False
                        r = False
            self.update()
        self.screen.fill(self.BLACK)
        pygame.display.update()
        self.display_menu()



    # updates game state and redraws
    def update(self): 
        assert(self.gameboard != None)
        self.screen.fill((0, 0, 0))
        self.gameboard.moveSnake()
        self.drawBoard()
        pygame.time.delay(self.gameboard._speed)
        

    def manageSnakeHeadDirection(self):
        direction = self.gameboard.getDirection()
        rotation = 0
        if direction == "up":
            rotation = 0
        elif direction == "down":
            rotation = 180
        elif direction == "left": 
            rotation = 90
        elif direction == "right":
            rotation = -90
        return pygame.transform.rotate(self.headicon, rotation)
            

        
        

    def setStage(self, stageID): 
        with open("stages.json") as json_file:
            json_data = json.load(json_file)
            
        stageData = json_data["stages"][stageID - 1]
        x = stageData.get("x")
        y = stageData.get("y")
        enemies_enabled = stageData.get("enemies_enabled")
        difficulty = stageData.get("difficulty")
        highscore = stageData.get("highscore")
        speed = stageData.get("speed")
        self.gameboard = Gameboard(x, y, enemies_enabled, difficulty, speed, stageID)




    # draw the game to the screen

    def drawBoard(self): 
        blockSize_x = (self.width / 2) / self.gameboard._x
        blockSize_y = (self.height / 1.125) / self.gameboard._y
        self.bodyicon = pygame.transform.scale(self.bodyicon, (blockSize_x, blockSize_y))
        self.headicon = pygame.transform.scale(self.headicon, (blockSize_x, blockSize_y))
        screen_offset_x = self.width / 6 
        screen_offset_y = blockSize_y
        enemy_field_size = self.gameboard._enemyfield_size
        y_axis = 0
        x_axis = screen_offset_x

        # draw board

        for y in range(0, len(self.gameboard._board[0]) + 2):
            color = (255, 255, 255)
            rect = pygame.Rect(x_axis, y_axis, blockSize_y, blockSize_x)
            pygame.draw.rect(self.screen, color, rect, 1)
            y_axis += blockSize_y

        x_axis += blockSize_x
        y_axis = screen_offset_y
        for x in range(0, len(self.gameboard._board) + 1): 

            if x == len(self.gameboard._board):
                y_axis = 0
                for y in range(0, len(self.gameboard._board[0]) + 2):
                    color = (255, 255, 255)
                    rect = pygame.Rect(x_axis, y_axis, blockSize_x, blockSize_y)
                    pygame.draw.rect(self.screen, color, rect, 1)
                    y_axis += blockSize_y
                break

            for y in range(0, len(self.gameboard._board[x])): 
                if y == 0:
                    y_axis = 0
                    color = (255, 255, 255)
                    rect = pygame.Rect(x_axis, y_axis, blockSize_x, blockSize_y)
                    pygame.draw.rect(self.screen, color, rect, 1)
                    y_axis += blockSize_y
                color = (0, 0, 0)
                rect = pygame.Rect(x_axis, y_axis, blockSize_x, blockSize_y)
                if self.gameboard.isInBody(x, y): 
                    # color = (255, 255, 0)
                    self.screen.blit(self.bodyicon, (x_axis, y_axis))
                if self.gameboard.isHead(x, y):
                    self.screen.blit(self.manageSnakeHeadDirection(), (x_axis, y_axis))
                elif self.gameboard.isInFood(x, y): 
                    color = (255, 255, 255)
                pygame.draw.rect(self.screen, color, rect, 1)
                y_axis += blockSize_y
                if y == len(self.gameboard._board[x]) - 1:
                    color = (255, 255, 255)
                    rect = pygame.Rect(x_axis, y_axis, blockSize_x, blockSize_y)
                    pygame.draw.rect(self.screen, color, rect, 1)
        

            x_axis += blockSize_x
            y_axis = screen_offset_y
            
        bigfont = pygame.font.SysFont("Roboto", 35)
        smallfont = pygame.font.SysFont("Roboto", 24)
        display_score = "Score: " + str(self.gameboard._points)
        display_highscore = "Highscore: " + str(self.highscore)
        displaySpeed = "Speed: " + str(self.gameboard._speed)
        label = bigfont.render(display_score, 1, (255, 255, 255))
        highscoreLabel = bigfont.render(display_highscore, 1, (255, 255, 255))
        self.screen.blit(label, (0, 10))
        self.screen.blit(highscoreLabel, (0, 40))
        self.screen.blit(smallfont.render(displaySpeed, 1, (255, 255, 255)), (0, 120))
        pygame.display.flip()

        print('snake head ' + str(self.gameboard._snake.head._value))



    def setBGM(enabled):
        playing_bgm = enabled


game = Game()
game.initialize()
