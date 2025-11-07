import numpy as np


# 10 Villes marocaines avec coordonnées approximatives (lat, lon)
villes = {
    'Oujda': (34.6814, -1.9086),
    'Casablanca': (33.5731, -7.5898),
    'Rabat': (34.0209, -6.8416),
    'Marrakech': (31.6295, -7.9811),
    'Fes': (34.0181, -5.0078),
    'Tangier': (35.7595, -5.8340),
    'Agadir': (30.4278, -9.5981),
    'Meknes': (33.8935, -5.5473),
    'Kenitra': (34.2610, -6.5802),
    'Tetouan': (35.5889, -5.3626)
}

noms_villes = list(villes.keys())
coords = np.array(list(villes.values()))

# Calculer la matrice des distances
def calcul_matrice_distance(coords):
    n = len(coords)
    matrice_distance = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j :
                matrice_distance[i][j] = np.sqrt(
                    (coords[i][0] - coords[j][0])**2 + 
                    (coords[i][1] - coords[j][1])**2
                )
    return matrice_distance

matrice_distance = calcul_matrice_distance(coords)


def plus_proche_ville(ville_depart, matrice_distance):
    tour = [ville_depart]
    non_visitees = set(range(len(matrice_distance))) - {ville_depart}
    
    while non_visitees:
        derniere_ville = tour[-1]
        prochaine_ville = min(non_visitees, key=lambda x: matrice_distance[derniere_ville][x])
        tour.append(prochaine_ville)
        non_visitees.remove(prochaine_ville)
    
    return tour

# Calculer la distance totale du tour
def distance_tour(tour, matrice_distance):
    dist = 0
    for i in range(len(tour)):
        dist += matrice_distance[tour[i]][tour[(i + 1) % len(tour)]]
    return dist

def circuit_optimal():
    meilleur_tour = None
    distance_minimale = float('inf')

    for ville_depart in range(len(matrice_distance)):
        tour = plus_proche_ville(ville_depart, matrice_distance)
        dist = distance_tour(tour, matrice_distance)

        if dist < distance_minimale:
            distance_minimale = dist
            meilleur_tour = tour
        
    return meilleur_tour, distance_minimale



# ============================================
# AFFICHAGE DES RÉSULTATS
# ============================================

print("=" * 70)
print(" " * 15 + "🇲🇦 PROBLÈME DU VOYAGEUR DE COMMERCE 🇲🇦")
print(" " * 20 + "10 Villes Marocaines")
print("=" * 70)

# Afficher les villes disponibles
print("\n📍 Villes du circuit :")
print("-" * 70)
for i, ville in enumerate(noms_villes, 1):
    lat, lon = villes[ville]
    print(f"  {i:2d}. {ville:<15} (Lat: {lat:7.4f}°, Lon: {lon:7.4f}°)")

print("\n" + "=" * 70)
print("🔍 ALGORITHME DU PLUS PROCHE VOISIN")
print("=" * 70)

# Exécuter l'algorithme
tour, distance_totale = circuit_optimal()

ville_depart_nom = noms_villes[tour[0]]
tour_villes = [noms_villes[i] for i in tour]

print(f"\n🚀 Ville de départ : {ville_depart_nom}")
print("\n📋 Circuit optimal trouvé :")
print("-" * 70)

# Afficher le circuit étape par étape
for i, ville in enumerate(tour_villes, 1):
    if i < len(tour_villes):
        prochaine = tour_villes[i]
        dist_segment = matrice_distance[tour[i-1]][tour[i]]
        print(f"  Étape {i:2d}: {ville:<15} ➜  {prochaine:<15} ({dist_segment:.4f} unités)")
    else:
        # Retour à la ville de départ
        dist_retour = matrice_distance[tour[-1]][tour[0]]
        print(f"  Étape {i:2d}: {ville:<15} ➜  {tour_villes[0]:<15} ({dist_retour:.4f} unités)")

# Circuit complet en une ligne
print("\n🗺️  Circuit complet :")
print("-" * 70)
circuit_complet = " ➜ ".join(tour_villes) + f" ➜ {tour_villes[0]}"
print(f"  {circuit_complet}")

# Distance totale
print("\n" + "=" * 70)
print(f"📏 DISTANCE TOTALE DU CIRCUIT : {distance_totale:.4f} unités")
print("=" * 70)

# Statistiques supplémentaires
print("\n📊 Statistiques :")
print("-" * 70)
print(f"  • Nombre de villes visitées : {len(tour_villes)}")
print(f"  • Nombre de segments : {len(tour_villes)}")
print(f"  • Distance moyenne par segment : {distance_totale / len(tour_villes):.4f} unités")
print("=" * 70 + "\n")