
class DigitalTwin:
    def __init__(self,state):
        self.state=state.copy()

    def update(self):
        self.state['latency']=self.state['latency']*1.02
        return self.state
