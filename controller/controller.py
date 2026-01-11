class Controller:
    def __init__(self, device):
        self.device = device

    def operate(self):
        self.device.start()
        self.device.stop()
        
