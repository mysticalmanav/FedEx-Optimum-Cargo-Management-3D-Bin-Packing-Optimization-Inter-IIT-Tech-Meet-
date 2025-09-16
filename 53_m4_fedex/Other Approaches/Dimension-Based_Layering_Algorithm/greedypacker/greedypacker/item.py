"""
2D Item class.
"""
class Item:
    """
    Items class for rectangles inserted into sheets
    """
    def __init__(self, width, height,id,length,cost,
                 CornerPoint: tuple = (0, 0),
                 rotation: bool = True) -> None:
        self.width = width
        self.height = height
        self.x = CornerPoint[0]
        self.y = CornerPoint[1]
        self.area = self.width * self.height
        self.rotated = False
        self.id = id
        self.length=length
        self.cost=cost

    def __repr__(self):
        return 'Item(width=%r, height=%r, x=%r, y=%r,id=%r,length=%r,cost=%r)' % (self.width, self.height, self.x, self.y,self.id,self.length,self.cost)


    def rotate(self) -> None:
        self.width, self.height = self.height, self.width
        self.rotated = False if self.rotated == True else True
