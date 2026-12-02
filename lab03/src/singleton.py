class ApplicationSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.language = "ru"
            cls._instance.sound_enabled = True
        return cls._instance

    def set_language(self, language):
        self.language = language

    def set_sound(self, sound_enabled):
        self.sound_enabled = sound_enabled

    def get_settings(self):
        return "Язык: " + self.language + ", звук: " + str(self.sound_enabled)
