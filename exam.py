class node:
    def __init__(self,data):
        self.data = data
        self.next = None

class numbermanagement:
    def __init__(self):
        self.head = None

    def insert(self,num):
        newnode = node(num)
        if self.head is None:
            self.head = newnode

        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next = newnode


    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data,end="->")


            temp =temp.next
        print("None")