
import os

class Piece:
    
    
    def __init__(self, color, name, value, texture = None, texture_rect = None):
        self.name = name
        self.color = color
        value_sign = 1 if color == 'white' else -1
        self.value = value * value_sign
        self.moves = []
        self.moved = False
        self.texture = texture
        self.set_texture()
        self.texture_rect = texture_rect
        
    def set_texture(self, size=80):
        self.texture = os.path.join(f'chess pieces/imgs-{size}px/{self.color}_{self.name}.png')
        
    def add_moves(self,move):
        self.moves.append(move)   
            
        
class Pawn(Piece):    #inheritance of class Pawn from class Piece.And furthermore all the pieces classe are inherited from Piece class 
    
    def __init__(self, color):
        self.dir= -1 if color == 'white' else 1
        super().__init__( 'pawn', color, 1.0)
        

class Knight(Piece):
    
    def __init__(self, color):
        super().__init__('knight', color, 3.0)

class Bishop(Piece):
    
    def __init__(self, color):
        super().__init__('bishop', color, 3.001)   # the value of bishoop is slightly higher than knight so as to tell interpretor that it is more imp. than rook. 

class Rook(Piece):
    
    def __init__(self, color):
        super().__init__('rook', color, 5.0)

class Queen(Piece):
    
    def __init__(self, color):
        super().__init__('queen', color, 9.0)
        
class King(Piece):
    
    def __init__(self, color):
        super().__init__('king', color, 10000.0)                              