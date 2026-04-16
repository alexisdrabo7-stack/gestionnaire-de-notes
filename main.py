""""def display_matter_infos(index):
    try:
        index = int(index)
        matter = all_matieres[index]
        for key, note in matter.notes.items():
            print(f"{key}: {note}")
    except (ValueError, KeyError):
        raise Exception("Numéro de la matière invalide.")"""
        
"""def display_matter():
    for i, matter in enumerate(all_matieres):
        print(f"{i+1} - {matter.titre}")"""