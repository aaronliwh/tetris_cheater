from random import Random
from tkinter import Tk
from time import sleep
from detect import get_next_piece as get_next_piece
from detect_current import get_next_piece as get_next_piece_current
from .te_settings import Direction, MAXCOL, MAXROW, DEFAULT_AUTOPLAY, DISABLE_DISPLAY
from .te_model import Model
from .te_gamestate import GameState
from .te_view import View
import pyautogui

class Controller:
    def __init__(self):
        if not DISABLE_DISPLAY:
            self.__root = Tk()
            self.__windowsystem = self.__root.call("tk", "windowingsystem")
            self.__root.bind_all("<Key>", self.key)
        self.total_blocks = 0
        self.block_list = []
        self.block_list.append(get_next_piece_current())
        self.block_list.append(get_next_piece())
        self.__running = True
        self.__score = -1
        self.__autoplay = DEFAULT_AUTOPLAY
        self.__gen_random()
        self.__model = Model(self)
        self.__gamestate_api = GameState(self.__model)
        if not DISABLE_DISPLAY:
            self.__view = View(self.__root, self)
        self.__blockfield = self.__model.blockfield
        self.__lost = False
        self.__model.start()
        self.__model.enable_autoplay(self.__autoplay)
        
        

    def __gen_random(self):
        self.__rand = Random()
        self.__rand.seed(42)
        self.rand_ix = 0
        self.maxrand = 100000
        maxblocktype = 6  # there are 7 different block types, indexed 0 to 6
        self.randlist = []
        
        for _i in range(self.maxrand):
            self.randlist.append(self.__rand.randint(0, maxblocktype))
    
    def get_next_block_type(self, hard_drop=False):
        # self.total_blocks += 1
        # if(self.total_blocks == 3):
        #     print("Fired")
        if hard_drop:
            pyautogui.press('space')
        if len(self.block_list) > 0:
            block_type = self.block_list.pop(0)
            self.block_list.append(get_next_piece())
            if(block_type != '?'):
                return block_type
        
        return "I"

    def register_block(self, block):
        if not DISABLE_DISPLAY:
            self.__view.register_block(block)

    def unregister_block(self, block):
        if not DISABLE_DISPLAY:
            self.__view.unregister_block(block)

    def update_blockfield(self, blockfield):
        # we keep a reference to the blockfield in case we need to add
        # any views later
        self.__blockfield = blockfield
        if not DISABLE_DISPLAY:
            self.__view.update_blockfield(blockfield)

    # some helper functions to hide the controller implementation from
    # the model and the controller
    def update_score(self, score):
        self.__score = score

    @property
    def score(self):
        return self.__score

    def game_over(self):
        self.__lost = True
        if DISABLE_DISPLAY:
            print("Score: ", self.__score)
            self.__running = False
        else:
            self.__view.game_over()

    def key(self, event):
        return

    def run(self, autoplayer):
        dropped = False
        landed = False
        while self.__running:
            if not self.__lost:
                if(landed):
                    print("Next move")
                if dropped and self.__autoplay:   
                    self.__model.reset_counts()
                    autoplayer.next_move(self.__gamestate_api)        
                (dropped, landed) = self.__model.update()
                
            if not DISABLE_DISPLAY:
                self.__view.update()
                self.__root.update()
        if not DISABLE_DISPLAY:
            self.__root.destroy()
