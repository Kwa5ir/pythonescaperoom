import random
import string
from EscapeRoom import EscapeRoom
from dynamic_level01.dynamic_level01 import create_level1

class DynamicRoom(EscapeRoom):

    def __init__(self):
        super().__init__()
        self.set_metadata("Markus", __name__)
        #self.add_level(self.create_level1())
        #self.add_level(self.create_level2())
        #self.add_level(self.create_level3())

        self.add_level(create_level1())

    ### LEVELS ###
