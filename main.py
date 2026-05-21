import notes_crud as crud
import notes
import time

def find_matter():
    try:
        display_matter()
        index = int(input("Entrez le numéro de la matière: "))
        matter = crud.all_matieres[index-1]
        return matter
    except (ValueError, KeyError, IndexError):
        print("Numéro de la matière invalide.")
               
def display_matter_infos():
    try:
        matter = find_matter()
        if not matter:
            return
        print(f"\n===Informations globales de {matter.titre.capitalize()}===")
        print(f"Titre: {matter.titre.upper()}")
        print(f"Coéfficient: {matter.coeff}")
        print(f"Moyenne: {matter.average:.2f}")
        print(f"Pondéré: {matter.weighted:.2f}")
        print(f"\n===Liste des notes de {matter.titre.upper()}===")
        for key, note in matter.notes.items():
            print(f"{key}: {note}")
    except (ValueError, KeyError, IndexError):
        print("Numéro de la matière invalide.")
        
def display_matter():
    for i, matter in enumerate(crud.all_matieres):
        print(f"{i+1}- {matter.titre.upper()}")
        
def add_matter():
    try:
        title = input("Entrez le titre de la matière: ").lower()
        coeff = input("Entrez le coefficient de la matière: ")
        result = crud.add_matiere(title, coeff)
        print(result)
    except Exception as e:
        print(e)
            
def modify_matter_note():
    try:
        matter = find_matter()
        note_nbr = input("Entrez le numéro de la note à modifier: ")
        note = float(input("Entrez la nouvelle note: "))
        result = crud.modify_note(matter, note_nbr, note)
        print(result)
    except (ValueError, KeyError, IndexError):
        print("Numéro de la matière invalide.")
    except Exception as e:
        print(e)
        
def add_matter_note():
    try:
        matter = find_matter()
        note_nbr = input("Entrez le numéro de la note à ajouter: ")
        note = float(input("Entrez la note: "))
        result = crud.add_note(matter, note, note_nbr)
        print(result)
    except Exception as e:
       print(e)

def delete_matter():
    try:
        matter = find_matter()
        result = crud.delete(matter)
        print(result)
    except Exception as e:
        print(e)
        
def delete_note() -> None:
    try:
        matter = find_matter()
        for key, note in matter.notes.items():
                print(f"{key}: {note}")
        note = input("Entrez le nom de la note: ").lower().strip().replace(" ", "")
        result=crud.delete_note(matter, note)
        print(result)
    except Exception as e:
        print(e)
def average():
    try:
        matter = find_matter()
        average = crud.calcul_average(matter)
        print(f"La moyenne de {matter.titre} est : {average}")
    except Exception as e:
        print(e)
        
def weighted():
    try:
        matter = find_matter()
        result = crud.calcul_weighted(matter)
        print(f"Le pondéré de {matter.titre.capitalize()} est: {result:.2f}")
    except Exception as e:
        print(e)
        
def global_average() -> None:
  average = crud.general_average()
  print(f"La moyenne generale est: {average:.2f}/20")
    
while True:
    options = [
        "1- Ajouter une matière au gestionnaire",
        "2- Ajouter une note à une matière",
        "3- Modifier une note",
        "4- Supprimer une matière",
        "5- Afficher la liste des matières",
        "6- Afficher les informations d'une matière",
        "7- Calculer la moyenne dans une matière",
        "8- Calculer le pondéré d'une matière",
        "9- Calculer la moyenne générale",
        "10- Supprimer une note",
        "11- Quitter\n"
    ]
    print("\n==== 🗒️  GESTIONNAIRE DE NOTES SCOLAIRE📝 ====\n")
    for option in options:
        print(option)
    
    choice = input("Entrer le numéro de l'option: ")
    if choice == "1":
        add_matter()
        time.sleep(3)
    elif choice == "2":
        add_matter_note()
        time.sleep(3)
    elif choice == "3":
        modify_matter_note()
        time.sleep(3)
    elif choice == "4":
        delete_matter()
        time.sleep(3)
    elif choice == "5":
        display_matter()
        time.sleep(3)
    elif choice == "6":
        display_matter_infos()
        time.sleep(3)
    elif choice == "7":
        average()
        time.sleep(3)
    elif choice == "8":
        weighted()
        time.sleep(3)
    elif choice == "9":
        global_average()
        time.sleep(3)
    elif choice == "10":
        delete_note()
        time.sleep(3)
    elif choice == "11":
        print("Sortie du gestionnaire!")
        break
    else:
        print("Option invalide veillez réessayer !!!")
        time.sleep(3)
        continue