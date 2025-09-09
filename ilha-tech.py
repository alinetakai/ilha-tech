import random

# Tupla -> locais fixos da ilha
locais = ("Praia", "Floresta", "Montanha", "Caverna", "Lago")

# Dicionário -> descrição dos itens
itens_disponiveis = {
    "Fruta": {"energia": 10, "perigo": False},
    "Peixe": {"energia": 15, "perigo": False},
    "Água Estranha": {"energia": -10, "perigo": True},
    "Madeira": {"energia": 5, "perigo": False},
    "Cogumelo Misterioso": {"energia": -15, "perigo": True},
    "Pedra": {"energia": 0, "perigo": False}
}

# Lista -> itens coletados
inventario = []

# Conjunto -> perigos enfrentados
perigos = set()

energia = 20  # energia inicial
meta = 50     # energia necessária para escapar

print("🏝️ Bem-vindo à Ilha Tech!")
print("Seu objetivo é juntar 50 pontos de energia para escapar da ilha.")
print("Boa sorte!\n")

while energia < meta:
    print(f"\n⚡ Energia atual: {energia}")
    print("📍 Locais disponíveis para explorar:")
    
    for i, local in enumerate(locais):
        print(f"{i+1}. {local}")
    
    escolha = int(input("Escolha um local para explorar (1-5): "))
    local_escolhido = locais[escolha - 1]
    
    print(f"\n➡️ Você explorou a {local_escolhido}...")
    
    # Sorteio de evento: item ou perigo
    if random.random() < 0.7:  # 70% de chance de encontrar item
        item = random.choice(list(itens_disponiveis.keys()))
        inventario.append(item)
        print(f"🎒 Você encontrou um item: {item}")
        
        usar = input("Deseja usar o item agora? (s/n) ").lower()
        if usar == "s":
            energia += itens_disponiveis[item]["energia"]
            if itens_disponiveis[item]["perigo"]:
                print(f"⚠️ O item {item} era perigoso! Sua energia caiu.")
            else:
                print(f"💪 O item {item} aumentou sua energia!")
            inventario.remove(item)
        else:
            print("👉 O item foi guardado no inventário.")
    
    else:  # Perigo
        perigo = random.choice(["Cobra", "Tempestade", "Aranha Gigante", "Jacaré"])
        perigos.add(perigo)
        energia -= 5
        print(f"⚡ Você enfrentou um perigo: {perigo}! Perdeu 5 de energia.")
    
    print(f"📦 Inventário: {inventario}")
    print(f"🚨 Perigos já enfrentados: {perigos}")

# Vitória
print("\n🎉 Parabéns! Você juntou energia suficiente e construiu uma jangada.")
print("Você escapou da Ilha Tech com sucesso! 🌊🚤")
