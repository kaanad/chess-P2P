
class Square:
    
    def __init__(self, row, col, piece= None):
        self.row = row
        self.col = col
        self.piece = piece
    
    def has_piece(self):
        return self.piece != None  #if square has piece it return true if not then false