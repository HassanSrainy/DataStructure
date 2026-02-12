class Stack:
    def __init__(self):
        self.items = []
    
    # Ajouter un élément (push)
    def push(self, item):
        self.items.append(item)
    
    # Retirer le dernier élément (pop)
    def pop(self):
        if self.est_vide():
            return None
        return self.items.pop()
    
    # Voir le dernier élément sans le retirer (peek)
    def peek(self):
        if self.est_vide():
            return None
        return self.items[-1]
    
    # Vérifier si vide
    def est_vide(self):
        return len(self.items) == 0
    
    # Taille de la pile
    def taille(self):
        return len(self.items)
    
    # Afficher
    def afficher(self):
        print("Stack:", self.items)


# UTILISATION
pile = Stack()

pile.push(10)
pile.push(20)
pile.push(30)
pile.afficher()  # Stack: [10, 20, 30]

print("Peek:", pile.peek())  # 30 (dernier élément)
print("Pop:", pile.pop())    # 30 (retiré)
pile.afficher()  # Stack: [10, 20]

print("Taille:", pile.taille())  # 2
print("Est vide?", pile.est_vide())  # False
#effectuer les opereations d'annulation ou retablissement comme undo et redo en utilisant la pile ou revenir en arriere ou avancer dans une liste d'actions.
#lifo principle de la pile pour les opérations d'annulation et de rétablissement.