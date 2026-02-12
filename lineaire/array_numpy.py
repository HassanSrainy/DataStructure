import numpy as np
array=np.array([1,2,3,4,5,6,7,8,9,10])
print(array)
# Opérations mathématiques vectorisées
print(array*2)
print(array+5)
print(array**2)
# Fonctions
print(np.sqrt(array))
print(np.mean(array))
print(np.sum(array))
print(np.max(array))
print(np.min(array))
# Arrays spéciaux
# Array de zéros
zeros_array = np.zeros(5) 
print("Array de zéros", zeros_array)
# Array de uns
ones_array = np.ones(5)
print("Array de uns", ones_array)
# Array d'identité
identity_array = np.eye(4)
print("Array d'identité", identity_array)
range_array = np.arange(0, 10, 2)
print("Array de 0 à 10 avec un pas de 2", range_array)
matrice = np.array([[1, 2, 3], [4, 5, 6]])
print("Matrice", matrice)

