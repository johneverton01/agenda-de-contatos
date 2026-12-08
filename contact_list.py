contact_list = []

def create_contact(contact_list: list, name: str, tel: str, email: str, isFavorite: bool):
  contact = {"name": name, "tel": tel, "email": email, "favorite": isFavorite }
  contact_list.append(contact)
  print(f"Contato de {name} adicionado com sucesso!!")
  return 

def edit_contact(contact_list: list):
  return


def list_contact(contact_list: list):
  print("\nLista de Contatos:")
  for index, contact_list in enumerate(contact_list, start=1):
    favorite = "✓" if contact_list["favorite"] else " "
    name = contact_list["name"]
    tel = contact_list["tel"]
    email = contact_list["email"]
    print(f"{index}. [{favorite}] Contato: {name} - Tel: {tel} - Email: {email}")
  return
  

def delete_contact(contact_list: list):
  return

def list_favorite_contact(contact_list: list):
  return

def toggle_favorite_contact(contact_list: list):
  return

def delete_contact(contact_list: list):
  return

while True:
  print("\nMenu Lista de contatos:")
  print("1. Adicionar Contato")
  print("2. Ver Contato")
  print("3. Ver Contato Favoritos")
  print("4. Atualizar Contato")
  print("5. Favoritar Contato")
  print("6. Deletar Contato")
  print("7. Sair")

  options = input("Digite a sua escolha: ")

  if options == "1":
    name = input("Informe o nome do contato: ")
    tel = input("Informe o telefone do contato: ")
    email = input("Informe o email do contato: ")
    isFavorite = input("Informe se o contato é favorito S/N ")
    favorite = True if isFavorite == "S" else False
    create_contact(contact_list, name, tel, email, favorite)
  elif options == "2":
    list_contact(contact_list)
  elif options == "3":
    list_favorite_contact()
  elif options == "4":
    edit_contact()
  elif options == "5":
    toggle_favorite_contact()
  elif  options == "6":
    delete_contact()
    contact_list()
  elif  options == "7":
    break
  else:
    print("Opção invalida")
