import random

class Person():
    def __init__(self, first_name, last_name):
        self.ID = random.randint(1000,9999)
        self.first_name = first_name
        self.last_name = last_name
        self.number_of_friends = 0
    def update_person(self):
        self.number_of_friends = self.number_of_friends + 1
    
    def __str__(self):
        return f"{self.ID} {self.first_name} {self.last_name} Number of friends: {self.number_of_friends}"
            
def build_adjacency(data):
    adj_dict = dict()
    for node in data:
        a = node[0]
        b = node[1]
        if a in adj_dict:
            adj_dict[a].append(b)
        else:
            adj_dict[a] = [b]
        if b in adj_dict:
            adj_dict[b].append(a)
        else:
            adj_dict[b] = [a]
        a.update_person()
        b.update_person()

    return adj_dict
def display_adj(adj_dict):
    for key, value in adj_dict.items():
        print(key)
        print("friends:")
        for i in value:
            print(i)
       

p1 = Person("Anita", "Racinez")
p2 = Person("Clem", "Jameson")
p3 = Person("Lars", "Eriksson")
p4 = Person("Jed", "Jones")
data = [(p1, p2), (p2, p3), (p1, p4), (p2, p4)]
display_adj(build_adjacency(data))
        
