from square import Square
from snake import Snake 

snake = Snake()
sq1 = Square(1, 1)
sq2 = Square(1, 2)
sq3 = Square(1, 3)

snake.add(sq2)
snake.add(sq3)



def move(sq): 
    snake.add(sq)
    snake.remove()


move(Square(2, 1))
print(snake.find(sq3))
snake.printSnake()