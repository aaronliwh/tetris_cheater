from autoplayer.src.te_model import Model
from autoplayer.src.te_gamestate import GameState
from autoplayer.src.te_autoplayer import AutoPlayer


class DummyController:
    def get_random_blocknum(self):
        import random
        return random.randint(0, 6)

    def register_block(self, block):
        pass

    def unregister_block(self, block):
        pass

    def update_blockfield(self, blockfield):
        pass

    def update_score(self, score):
        self.score = score

    def game_over(self):
        self.lost = True



def simulate_game(max_pieces=1000):
    controller = DummyController()
    controller.lost = False
    controller.score = 0

    model = Model(controller)
    model.start()

    gamestate = GameState(model)
    autoplayer = AutoPlayer(controller)

    pieces = 0

    while pieces < max_pieces and not controller.lost:
        autoplayer.next_move(gamestate)
        _, landed = model.update()
        gamestate = GameState(model)

        # Count pieces when one lands
        if landed:
            pieces += 1

    print("Simulation finished")
    print(f"Pieces placed: {pieces}")
    print(f"Final score: {controller.score}")



if __name__ == "__main__":
    simulate_game(4)
