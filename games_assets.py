class GameAssets:
    def __init__(self):
        self.images = {}
        self.sounds = {}

    def load_image(self, name, path):
        # Code to load an image from the given path
        self.images[name] = path

    def load_sound(self, name, path):
        # Code to load a sound from the given path
        self.sounds[name] = path

    def get_image(self, name):
        return self.images.get(name)

    def get_sound(self, name):
        return self.sounds.get(name)