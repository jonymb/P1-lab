from category import Category

if __name__ == "__main__":
    cat = Category(name="Filmes", description="Categoria de filmes")
    print("Categoria criada:", cat.to_dict())

    serialized = cat.to_dict()
    new_cat = Category.from_dict(serialized)
    print("Reconstruída da serialização:", new_cat.to_dict())

    cat.update(name="Séries e Filmes", description="Categoria de entretenimento")

    cat.deactivate()
    cat.activate()

    print("\nEventos disparados:")
    for e in cat.events:
        print(" -", e)
