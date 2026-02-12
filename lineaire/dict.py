# Créer un dictionnaire (hash table)
etudiant = {
    "nom": "Ahmed",
    "age": 20,
    "note": 15.5,
    "ville": "Oujda"
}

print(etudiant)
# {'nom': 'Ahmed', 'age': 20, 'note': 15.5, 'ville': 'Oujda'}

# Accéder à une valeur
print(etudiant["nom"])  # Ahmed
print(etudiant["age"])  # 20

# Ajouter/Modifier
etudiant["email"] = "ahmed@example.com"  # Ajouter
etudiant["age"] = 21  # Modifier

# Supprimer
del etudiant["ville"]

# Vérifier si une clé existe
if "nom" in etudiant:
    print("La clé 'nom' existe")

# Obtenir toutes les clés
print(etudiant.keys())  # dict_keys(['nom', 'age', 'note', 'email'])

# Obtenir toutes les valeurs
print(etudiant.values())  # dict_values(['Ahmed', 21, 15.5, 'ahmed@example.com'])

# Obtenir paires clé-valeur
print(etudiant.items())