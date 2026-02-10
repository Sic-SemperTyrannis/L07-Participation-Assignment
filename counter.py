class Counter:

    def getValue(self):
        return self._value
    
    def click(self):
        self._value = self._value + '|'
        

    def reset(self):
        self._value = ""

    def __init__(self):
        self._limit = 0

    def setLimit(self, maximum):
        self._limit = maximum
