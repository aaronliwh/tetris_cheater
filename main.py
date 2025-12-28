from time import sleep
from autoplayer.src.te_autoplayer import AutoPlayer
from autoplayer.src.te_controller import Controller


sleep(5)

controller = Controller()
autoplayer = AutoPlayer(controller)
controller.run(autoplayer)
    

    
    
        




    
    

