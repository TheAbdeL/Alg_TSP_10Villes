import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
import matplotlib.patches as mpatches

# Configuration pour de meilleurs rendus
plt.rcParams['figure.dpi'] = 100
plt.rcParams['font.size'] = 10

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
# VISUALISATIONS AMÉLIORÉES
# ============================================

def visualiser_carte_maroc(tour, coords, noms_villes):
    """Visualise la carte du Maroc avec le circuit - VERSION CLAIRE"""
    fig = plt.figure(figsize=(16, 12))
    ax = fig.add_subplot(111)
    
    # Fond
    fig.patch.set_facecolor('white')
    ax.set_facecolor('#f0f8ff')
    
    # Tracer les connexions avec des couleurs dégradées
    colors_gradient = plt.cm.rainbow(np.linspace(0, 1, len(tour)))
    
    for i in range(len(tour)):
        current = tour[i]
        next_city = tour[(i + 1) % len(tour)]
        
        # Ligne entre villes
        ax.plot([coords[current, 1], coords[next_city, 1]], 
               [coords[current, 0], coords[next_city, 0]], 
               linewidth=4, color=colors_gradient[i], alpha=0.7, zorder=1,
               solid_capstyle='round')
        
        # Flèche au milieu du segment
        mid_x = (coords[current, 1] + coords[next_city, 1]) / 2
        mid_y = (coords[current, 0] + coords[next_city, 0]) / 2
        dx = coords[next_city, 1] - coords[current, 1]
        dy = coords[next_city, 0] - coords[current, 0]
        
        ax.annotate('', xy=(mid_x + dx*0.1, mid_y + dy*0.1),
                   xytext=(mid_x - dx*0.1, mid_y - dy*0.1),
                   arrowprops=dict(arrowstyle='->', lw=3, 
                                 color=colors_gradient[i], alpha=0.9))
        
        # Distance sur le segment
        dist = matrice_distance[current][next_city]
        ax.text(mid_x, mid_y, f'{dist:.2f}', 
               fontsize=9, fontweight='bold',
               bbox=dict(boxstyle='round,pad=0.3', 
                        facecolor='white', edgecolor=colors_gradient[i], 
                        linewidth=2, alpha=0.9),
               ha='center', va='center', zorder=5)
    
    # Tracer les villes comme des cercles
    for i, idx in enumerate(tour):
        # Cercle de la ville
        circle = Circle((coords[idx, 1], coords[idx, 0]), 
                       0.15, color=colors_gradient[i], 
                       ec='white', linewidth=4, zorder=10, alpha=0.9)
        ax.add_patch(circle)
        
        # Numéro d'ordre au centre
        ax.text(coords[idx, 1], coords[idx, 0], 
               str(i + 1), 
               fontsize=14, fontweight='bold', color='white',
               ha='center', va='center', zorder=11)
        
        # Nom de la ville au-dessus
        ax.text(coords[idx, 1], coords[idx, 0] + 0.3, 
               noms_villes[idx],
               fontsize=12, fontweight='bold',
               bbox=dict(boxstyle='round,pad=0.5', 
                        facecolor='white', edgecolor=colors_gradient[i],
                        linewidth=2.5, alpha=0.95),
               ha='center', va='bottom', zorder=12)
    
    # Marqueur spécial pour la ville de départ
    start_idx = tour[0]
    ax.scatter(coords[start_idx, 1], coords[start_idx, 0], 
              s=800, marker='*', color='gold', 
              edgecolors='darkred', linewidth=3, zorder=13,
              label='Départ/Arrivée')
    
    ax.set_xlabel('Longitude (°)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Latitude (°)', fontsize=14, fontweight='bold')
    ax.set_title('🇲🇦 CIRCUIT OPTIMAL DU VOYAGEUR DE COMMERCE\n' + 
                '10 Villes Marocaines - Algorithme du Plus Proche Voisin', 
                fontsize=18, fontweight='bold', pad=25, color='#1a237e')
    
    ax.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
    ax.legend(loc='upper right', fontsize=12, framealpha=0.9)
    
    # Ajouter une légende pour l'ordre
    legend_text = "Ordre du circuit:\n" + " → ".join([f"{i+1}.{noms_villes[tour[i]][:3]}" 
                                                        for i in range(len(tour))]) + f" → 1.{noms_villes[tour[0]][:3]}"
    ax.text(0.02, 0.02, legend_text, transform=ax.transAxes,
           fontsize=10, verticalalignment='bottom',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9))
    
    plt.tight_layout()
    return fig

def visualiser_distances_segments(tour, matrice_distance, noms_villes):
    """Graphique des distances entre segments - VERSION CLAIRE"""
    fig, ax = plt.subplots(figsize=(16, 8))
    fig.patch.set_facecolor('white')
    
    distances_segments = []
    labels_segments = []
    
    for i in range(len(tour)):
        current = tour[i]
        next_city = tour[(i + 1) % len(tour)]
        dist = matrice_distance[current][next_city]
        distances_segments.append(dist)
        labels_segments.append(f'{noms_villes[current]}\n↓\n{noms_villes[next_city]}')
    
    # Couleurs dégradées
    colors = plt.cm.rainbow(np.linspace(0, 1, len(distances_segments)))
    
    # Barres
    bars = ax.bar(range(len(distances_segments)), distances_segments, 
                  color=colors, edgecolor='black', linewidth=2, alpha=0.8)
    
    # Ajouter les valeurs sur les barres
    for i, (bar, dist) in enumerate(zip(bars, distances_segments)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{dist:.3f}',
               ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    ax.set_xlabel('Segments du Circuit', fontsize=14, fontweight='bold')
    ax.set_ylabel('Distance (unités)', fontsize=14, fontweight='bold')
    ax.set_title('📏 DISTANCES ENTRE VILLES CONSÉCUTIVES\nChaque barre = un segment du trajet', 
                fontsize=16, fontweight='bold', pad=20)
    ax.set_xticks(range(len(labels_segments)))
    ax.set_xticklabels(labels_segments, fontsize=10, fontweight='bold')
    ax.grid(axis='y', alpha=0.4, linestyle='--')
    
    # Ligne moyenne
    moyenne = np.mean(distances_segments)
    ax.axhline(y=moyenne, color='red', linestyle='--', linewidth=2.5, 
              label=f'Distance moyenne: {moyenne:.3f}', alpha=0.7)
    ax.legend(fontsize=12, loc='upper right')
    
    plt.tight_layout()
    return fig

def visualiser_tableau_recapitulatif(tour, matrice_distance, noms_villes):
    """Tableau récapitulatif détaillé - VERSION CLAIRE"""
    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor('white')
    
    # Calculer les statistiques
    distances_segments = []
    for i in range(len(tour)):
        current = tour[i]
        next_city = tour[(i + 1) % len(tour)]
        distances_segments.append(matrice_distance[current][next_city])
    
    distance_totale = sum(distances_segments)
    distance_max = max(distances_segments)
    distance_min = min(distances_segments)
    distance_moy = np.mean(distances_segments)
    
    idx_max = distances_segments.index(distance_max)
    idx_min = distances_segments.index(distance_min)
    
    # Créer le tableau
    ax = fig.add_subplot(111)
    ax.axis('off')
    
    # Titre
    titre = ax.text(0.5, 0.95, '📊 RAPPORT DÉTAILLÉ DU CIRCUIT OPTIMAL', 
                   ha='center', va='top', fontsize=22, fontweight='bold',
                   transform=ax.transAxes, color='#1a237e')
    
    # Section 1: Itinéraire
    y_pos = 0.88
    ax.text(0.05, y_pos, '🗺️  ITINÉRAIRE COMPLET:', 
           fontsize=16, fontweight='bold', transform=ax.transAxes, color='#0d47a1')
    
    y_pos -= 0.05
    for i in range(len(tour)):
        current = tour[i]
        next_city = tour[(i + 1) % len(tour)]
        dist = matrice_distance[current][next_city]
        
        texte = f"   Étape {i+1:2d}:  {noms_villes[current]:12s}  ➜  {noms_villes[next_city]:12s}  |  Distance: {dist:.4f} unités"
        
        # Alterner les couleurs de fond
        if i % 2 == 0:
            bbox_color = '#e3f2fd'
        else:
            bbox_color = '#fff9c4'
        
        ax.text(0.05, y_pos, texte, 
               fontsize=11, fontfamily='monospace', transform=ax.transAxes,
               bbox=dict(boxstyle='round,pad=0.5', facecolor=bbox_color, 
                        edgecolor='gray', linewidth=1, alpha=0.7))
        y_pos -= 0.05
    
    # Section 2: Statistiques
    y_pos -= 0.03
    ax.text(0.05, y_pos, '📈 STATISTIQUES:', 
           fontsize=16, fontweight='bold', transform=ax.transAxes, color='#0d47a1')
    
    stats = [
        f"🎯 Ville de départ/arrivée: {noms_villes[tour[0]]}",
        f"📏 Distance totale du circuit: {distance_totale:.4f} unités",
        f"📊 Distance moyenne par segment: {distance_moy:.4f} unités",
        f"⬆️  Segment le plus long: {distance_max:.4f} unités ({noms_villes[tour[idx_max]]} → {noms_villes[tour[(idx_max+1)%len(tour)]]})",
        f"⬇️  Segment le plus court: {distance_min:.4f} unités ({noms_villes[tour[idx_min]]} → {noms_villes[tour[(idx_min+1)%len(tour)]]})",
        f"🏙️  Nombre de villes visitées: {len(tour)}",
        f"🔢 Nombre de segments: {len(tour)}",
        f"🤖 Algorithme utilisé: Plus Proche Voisin (Nearest Neighbor)"
    ]
    
    y_pos -= 0.05
    for stat in stats:
        ax.text(0.05, y_pos, stat, 
               fontsize=12, fontfamily='sans-serif', transform=ax.transAxes,
               bbox=dict(boxstyle='round,pad=0.5', facecolor='#f5f5f5', 
                        edgecolor='#1976d2', linewidth=1.5, alpha=0.8))
        y_pos -= 0.045
    
    return fig

# ============================================
# AFFICHAGE DES RÉSULTATS
# ============================================

print("\n" + "=" * 80)
print(" " * 20 + "🇲🇦 PROBLÈME DU VOYAGEUR DE COMMERCE 🇲🇦")
print(" " * 25 + "10 Villes Marocaines")
print("=" * 80)

print("\n📍 VILLES DU CIRCUIT:")
print("-" * 80)
for i, ville in enumerate(noms_villes, 1):
    lat, lon = villes[ville]
    print(f"  {i:2d}. {ville:<15} (Lat: {lat:7.4f}°, Lon: {lon:7.4f}°)")

print("\n" + "=" * 80)
print("🔍 EXÉCUTION DE L'ALGORITHME DU PLUS PROCHE VOISIN...")
print("=" * 80)

# Exécuter l'algorithme
tour, distance_totale = circuit_optimal()
ville_depart_nom = noms_villes[tour[0]]
tour_villes = [noms_villes[i] for i in tour]

print(f"\n✅ Algorithme terminé!")
print(f"🚀 Ville de départ optimale: {ville_depart_nom}")
print(f"📏 Distance totale: {distance_totale:.4f} unités")

print("\n🗺️  CIRCUIT COMPLET:")
print("-" * 80)
circuit_complet = " ➜ ".join(tour_villes) + f" ➜ {tour_villes[0]}"
print(f"  {circuit_complet}")

print("\n" + "=" * 80)
print("🎨 GÉNÉRATION DES VISUALISATIONS...")
print("=" * 80)

# Créer les visualisations
fig1 = visualiser_carte_maroc(tour, coords, noms_villes)
print("  ✅ Figure 1: Carte géographique du circuit (avec distances)")

fig2 = visualiser_distances_segments(tour, matrice_distance, noms_villes)
print("  ✅ Figure 2: Graphique des distances par segment")

fig3 = visualiser_tableau_recapitulatif(tour, matrice_distance, noms_villes)
print("  ✅ Figure 3: Rapport détaillé complet")

print("\n" + "=" * 80)
print("✨ TOUTES LES VISUALISATIONS SONT PRÊTES!")
print("📊 3 fenêtres graphiques vont s'ouvrir...")
print("=" * 80 + "\n")

plt.show()