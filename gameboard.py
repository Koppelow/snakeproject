import pygame
from square import Square
from snake import Snake
from enemyfield import Enemyfield
import time
import random
import json

class Gameboard: 

    def __init__(self, x, y, enemies_enabled, difficulty, speed, stageID) -> None:
        # default size 16x16
        self._x = x
        self._y = y
        self._snake = Snake() 
        self._board = []
        self._food = []
        self.initialize()
        self._direction = None
        self._speed = speed
        self.createSnake(5)
        self.makeFood()
        self._points = 0
        pygame.mixer.init()
        self._sound_effects_death = [pygame.mixer.Sound("bruh.wav"), pygame.mixer.Sound("deathsound.mp3")]
        self._eat = pygame.mixer.Sound("eat.wav")
        self._playing_bgm = False
        self._enemyfield_size = 3 #int(self._x * 0.2)
        self._enemies_enabled = enemies_enabled
        self._difficulty = True
        self._stageID = stageID
        


    def initialize(self): 
        for i in range(0, self._y): 
            self._board.append(self.createRow(i))


    def createRow(self, y): 
        row = []
        for i in range(0, self._x): 
            square = Square(i, y)
            row.append(square)
        return row


    def moveSnake(self): 
        # if the movement is not initiated at the beginning of the game
        if self._direction == None: 
            print("Movement not initiated...")
            return
        if self._playing_bgm == False: 
            pygame.mixer.music.load("bgm.mp3")
            pygame.mixer.music.play(-1,0.0)
            self._playing_bgm = True;

        # Finds the current head position
        currentSquare = self._snake.head._value
        current_x = currentSquare._x
        current_y = currentSquare._y

        # Find the next Square
        nextSquare = None
        if self._direction == 'left': 
            nextSquare = self._board[current_y][current_x - 1]
        elif self._direction == 'right': 
            if current_x == len(self._board[current_y]) - 1: 
                nextSquare = self._board[current_y][0]
            else: 
                nextSquare = self._board[current_y][current_x + 1]
        elif self._direction == 'up': 
            nextSquare = self._board[current_y - 1][current_x]
        elif self._direction == 'down': 
            if current_y == len(self._board) - 1: 
                nextSquare = self._board[0][current_x]
            else: 
                nextSquare = self._board[current_y + 1][current_x]
        if nextSquare == None: 
            return

        if self.isInSnake(nextSquare._x, nextSquare._y): 
            self.killSnake()

        elif self.isInFood(nextSquare._x, nextSquare._y): 
            self._eat.play()
            self._food.pop()
            self.makeFood()
            self._points += 1
            self.appendSnake()
            

        # Walks to the next square and removes the last one from the trail
        self._snake.add(nextSquare)
        self._snake.remove()
    


        
    def changeDirection(self, direction):
        if self._direction == 'up' and direction == 'down': 
            return 
        if self._direction == 'down' and direction == 'up': 
            return 
        if self._direction == 'right' and direction == 'left': 
            return 
        if self._direction == 'left' and direction == 'right': 
            return
        self._direction = direction



    def isInSnake(self, x, y): 
        square = self._board[y][x]
        if square == None: 
            return False
        return self._snake.find(square)
    
    def isInBody(self, x, y): 
        square = self._board[y][x]
        if square == None: 
            return False
        return self._snake.findInBody(square)

    def isHead(self, x, y):
        square = self._board[y][x]
        if square == None: 
            return False
        return self._snake.squareIsHead(square)

    def isInFood(self, x, y): 
        square = self._board[y][x]
        if square == None: 
            return False
        return square in self._food

    
    def createSnake(self, length): 
        self._snake.add(self._board[5][5])
        for i in range(0, length - 1): 
            self.appendSnake()
        self._snake.printSnake()
        print("Snakesize = " + str(self._snake._length))
        self.appendSnake()


    def appendSnake(self): 
        # Finds the current head position
        currentSquare = self._snake.head._value
        current_x = currentSquare._x
        current_y = currentSquare._y

        # Find the next Square
        nextSquare = None
        if self._direction == 'left': 
            nextSquare = self._board[current_y][current_x - 1]
        elif self._direction == 'right': 
            if current_x == len(self._board[current_y]) - 1: 
                nextSquare = self._board[current_y][0]
            else: 
                nextSquare = self._board[current_y][current_x + 1]
        elif self._direction == 'up': 
            nextSquare = self._board[current_y - 1][current_x]
        elif self._direction == 'down': 
            if current_y == len(self._board) - 1: 
                nextSquare = self._board[0][current_x]
            else: 
                nextSquare = self._board[current_y + 1][current_x]
        elif self._direction == None: 
            nextSquare = currentSquare

        if nextSquare == None: 
            return

        # adds a new square
        self._snake.add(nextSquare)

    
    def killSnake(self): 
        pygame.mixer.music.stop()
        self._playing_bgm = False;
        ran = random.randint(0,1)
        self._sound_effects_death[ran].set_volume(100)
        self._sound_effects_death[ran].play()
        time.sleep(1)
        self._snake = Snake()
        self._direction = None
        self.highscoreManager(self._points)
        self._points = 0
        


    def highscoreManager(self, score): 
        file = open("highscore.txt", "r")
        highscore = int(file.read())
        if score > highscore: 
            file = open("highscore.txt", "w")
            file.write(str(score))
        
        

    def makeFood(self): 
        randx = random.randint(0, self._x - 1)
        randy = random.randint(0, self._y - 1)
        sq = self._board[randy][randx]
        self._food.append(sq)


    def getDirection(self): 
        return self._direction