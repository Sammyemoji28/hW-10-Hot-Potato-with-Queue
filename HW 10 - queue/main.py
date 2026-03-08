
class Queue():
    def __init__(self):
        self.queueList = ["A","B","C","D","E"]
        self.passes = 2
    def enqueue(self, value):
        self.queueList.append(value)
    def dequeue(self):
        return self.queueList.pop(0)
    def play(self):
        while len(self.queueList) > 1:
            for i in range(self.passes):
                temp = self.dequeue()
                self.enqueue(temp)
            playerOut = self.dequeue()
            print(f"Player {playerOut} has been eliminated!")
        print(f"Player {self.queueList[0]} has won the game!!")

hotPotato = Queue()
hotPotato.play()