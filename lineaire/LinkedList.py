class Node:
    def __init__(self, data):
        self.data =data
        self.next =None
class LinkedList:
    def __init__(self):
        self.head =None
        self.tail=None

    def ajouter_au_debut(self,data) :
        new_node =Node(data)
        if self.head is None :
            self.head= new_node
            self.tail = new_node
        else :
            new_node.next =self.head
            self.head =new_node
        
    def ajouter_a_la_fin(self,data):
        new_node = Node(data)
        if self.head is None :
            self.head =new_node
            self.tail =new_node
        else :
            self.tail.next =new_node
            self.tail=new_node
    
    def supprimer_au_debut(self):
        if self.head is None :
            print("La liste est vide")
        else :
            self.head=self.head.next
            if self.head is None :
                self.tail=None

    def supprime_a_la_fin(self):
        if self.head is  None :
            print("la liste est vide")
        # Si un seul élément
        if self.head == self.tail:
            data = self.head.data
            self.head = None
            self.tail = None
            return data
        # Si plusieurs éléments
        current =self.head
        while current.next !=self.tail:
            current =current.next
        current.next =None 
        self.tal =current
    def supprimer(self, data):
        # Liste vide
        if self.head is None:
            print("Liste vide")
            return False
        
        # Si c'est le premier élément (head)
        if self.head.data == data:
            self.head = self.head.next
            
            # Si la liste devient vide ou un seul élément reste
            if self.head is None:
                self.tail = None
            
            return True
        
        # Chercher l'élément dans le reste de la liste
        current = self.head
        while current.next:
            if current.next.data == data:
                # Si c'est le dernier élément (tail)
                if current.next == self.tail:
                    self.tail = current
                
                # Supprimer le nœud
                current.next = current.next.next
                return True
            
            current = current.next
        
        # Élément non trouvé
        print(f"Élément {data} non trouvé")
        return False




