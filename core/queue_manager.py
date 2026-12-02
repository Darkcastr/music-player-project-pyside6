import random

REPEAT_OFF = "off"
REPEAT_ALL = "all"
REPEAT_ONE = "one"


class PlayQueue:
    def __init__(self):
        self.current = -1
        self.shuffle = False
        self.repeat = REPEAT_OFF
        self.history = []

    def next_index(self, visible, auto=False):
        if not visible:
            return None
        if auto and self.repeat == REPEAT_ONE and self.current != -1:
            return self.current
        if self.shuffle:
            choices = [i for i in visible if i != self.current]
            if not choices:
                return visible[0]
            if self.current != -1:
                self.history.append(self.current)
            return random.choice(choices)

        later = [i for i in visible if i > self.current]
        if later:
            return later[0]
        if self.repeat == REPEAT_ALL or not auto:
            return visible[0]
        return None

    def previous_index(self, visible):
        if not visible:
            return None
        while self.shuffle and self.history:
            index = self.history.pop()
            if index in visible:
                return index
        if self.current == -1:
            return visible[0]
        earlier = [i for i in visible if i < self.current]
        return earlier[-1] if earlier else visible[-1]