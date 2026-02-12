class Queue:
    def __init__(self):
        self.items = []
    
    # Ajouter à la fin
    def enqueue(self, item):
        self.items.append(item)
        print(f"Ajouté: {item}")
    
    # Retirer du début
    def dequeue(self):
        if self.est_vide():
            print("File vide!")
            return None
        item = self.items.pop(0)  # Retire le premier
        print(f"Retiré: {item}")
        return item
    
    # Voir le premier élément
    def front(self):
        if self.est_vide():
            return None
        return self.items[0]
    
    # Voir le dernier élément
    def rear(self):
        if self.est_vide():
            return None
        return self.items[-1]
    
    # Vérifier si vide
    def est_vide(self):
        return len(self.items) == 0
    
    # Taille
    def taille(self):
        return len(self.items)
    
    # Afficher
    def afficher(self):
        print("Queue (avant -> arrière):", self.items)


# UTILISATION
file = Queue()

file.enqueue(10)
# Ajouté: 10

file.enqueue(20)
# Ajouté: 20

file.enqueue(30)
# Ajouté: 30

file.afficher()
# Queue: [10, 20, 30]

print("Premier (front):", file.front())
# Premier: 10

print("Dernier (rear):", file.rear())
# Dernier: 30

file.dequeue()
# Retiré: 10 (le PREMIER ajouté)

file.afficher()
# Queue: [20, 30]

file.dequeue()
# Retiré: 20

file.afficher()
# Queue: [30]