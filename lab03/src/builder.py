from abc import ABC, abstractmethod


class Computer:
    def __init__(self):
        self.processor = ""
        self.memory = ""
        self.video_card = ""
        self.disk = ""

    def get_description(self):
        return (
            "Процессор: " + self.processor
            + ", память: " + self.memory
            + ", видеокарта: " + self.video_card
            + ", диск: " + self.disk
        )


class ComputerBuilder(ABC):
    def __init__(self):
        self.computer = Computer()

    @abstractmethod
    def build_processor(self):
        pass

    @abstractmethod
    def build_memory(self):
        pass

    @abstractmethod
    def build_video_card(self):
        pass

    @abstractmethod
    def build_disk(self):
        pass

    def get_result(self):
        return self.computer


class GamingComputerBuilder(ComputerBuilder):
    def build_processor(self):
        self.computer.processor = "Intel Core i7"

    def build_memory(self):
        self.computer.memory = "32 GB"

    def build_video_card(self):
        self.computer.video_card = "GeForce RTX 4070"

    def build_disk(self):
        self.computer.disk = "SSD 1 TB"


class OfficeComputerBuilder(ComputerBuilder):
    def build_processor(self):
        self.computer.processor = "Intel Core i3"

    def build_memory(self):
        self.computer.memory = "16 GB"

    def build_video_card(self):
        self.computer.video_card = "Встроенная"

    def build_disk(self):
        self.computer.disk = "SSD 512 GB"


class ComputerShop:
    def create_computer(self, builder):
        builder.build_processor()
        builder.build_memory()
        builder.build_video_card()
        builder.build_disk()
        return builder.get_result()
