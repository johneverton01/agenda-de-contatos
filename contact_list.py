contact_list = []

def create_contact(contact_list: list, name: str, tel: str, email: str, isFavorite: bool):
  contact = {"name": name, "tel": tel, "email": email, "favorite": isFavorite }
  contact_list.append(contact)
  print(f"Contato de {name} adicionado com sucesso!!")
  return 

def edit_contact(contact_list: list, contact_index: int, name: str, tel: str, email: str, isFavorite: bool):
  index = contact_index - 1
  if index >= 0 and index < len(contact_list):
    contact = {"name": name, "tel": tel, "email": email, "favorite": isFavorite }
    contact_list[index] = contact
    print("Contato atualizado com sucesso")
  else: 
    print("Contato não encontrado")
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
  

def delete_contact(contact_list: list, contact_index: int):
  index = contact_index - 1
  if index >= 0 and index < len(contact_list):
    contact = contact_list[index]
    contact_list.remove(contact)
    print("Contato deletado")
  else:
    print("Contato não encontrado")
  return

def list_favorite_contact(contact_list: list):
  for index, contact in enumerate(contact_list, start=1):
    if contact["favorite"] == True:
      favorite = "✓" if contact["favorite"] else " "
      name = contact["name"]
      tel = contact["tel"]
      email = contact["email"]
      print(f"{index}. [{favorite}] Contato: {name} - Tel: {tel} - Email: {email}")
  return

def toggle_favorite_contact(contact_list: list, contact_index: int):
  index = contact_index - 1
  if index >= 0 and index < len(contact_list):
      contact_list[index]["favorite"] = not contact_list[index]["favorite"]
      print("Contato favoritado")
  else:
      print("Contato não encontrado")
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
    list_favorite_contact(contact_list)
  elif options == "4":
    list_contact(contact_list)
    index = input("Qual contato deseja editar? ")
    name = input("Informe o nome do contato: ")
    tel = input("Informe o telefone do contato: ")
    email = input("Informe o email do contato: ")
    isFavorite = input("Informe se o contato é favorito S/N ")
    favorite = True if isFavorite == "S" else False
    edit_contact(contact_list, int(index), name, tel, email, favorite)
  elif options == "5":
    list_contact(contact_list)
    index = input("Qual contato deseja favoritar? ")
    toggle_favorite_contact(contact_list, int(index))
  elif  options == "6":
    list_contact(contact_list)
    index = input("Qual contato deseja deletar? ")
    delete_contact(contact_list, int(index))
  elif  options == "7":
    break
  else:
    print("Opção invalida")
