import networkx as nx
import pandas as pd

def solve_logistics_flow():
    G = nx.DiGraph()

    edges = [
        # Від Терміналів до Складів
        ("Термінал 1", "Склад 1", 25),
        ("Термінал 1", "Склад 2", 20),
        ("Термінал 1", "Склад 3", 15),
        ("Термінал 2", "Склад 3", 15),
        ("Термінал 2", "Склад 4", 30),
        ("Термінал 2", "Склад 2", 10),

        # Від Складів до Магазинів
        ("Склад 1", "Магазин 1", 15),
        ("Склад 1", "Магазин 2", 10),
        ("Склад 1", "Магазин 3", 20),
        ("Склад 2", "Магазин 4", 15),
        ("Склад 2", "Магазин 5", 10),
        ("Склад 2", "Магазин 6", 25),
        ("Склад 3", "Магазин 7", 20),
        ("Склад 3", "Магазин 8", 15),
        ("Склад 3", "Магазин 9", 10),
        ("Склад 4", "Магазин 10", 20),
        ("Склад 4", "Магазин 11", 10),
        ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5),
        ("Склад 4", "Магазин 14", 10),
    ]

    for u, v, capacity in edges:
        G.add_edge(u, v, capacity=capacity)

    # Super_Source та Super_Sink потрібні, щоб алгоритм мав одну точку входу і одну точку виходу.
    super_source = "Super_Source"
    super_sink = "Super_Sink"

    G.add_edge(super_source, "Термінал 1", capacity=float('inf'))
    G.add_edge(super_source, "Термінал 2", capacity=float('inf'))

    # З'єднуємо всі магазини з супер-стоком
    for i in range(1, 15):
        store_name = f"Магазин {i}"
        if G.has_node(store_name):
             G.add_edge(store_name, super_sink, capacity=float('inf'))

    # Розрахунок максимального потоку 
    max_flow_value, flow_dict = nx.maximum_flow(
        G, super_source, super_sink, flow_func=nx.algorithms.flow.edmonds_karp
    )

    print(f"✅ Максимальний потік через мережу: {max_flow_value} одиниць.\n")

    print("--- Деталізація потоку по магазинах ---")
    store_flows = []
    for i in range(1, 15):
        store = f"Магазин {i}"
        if store in flow_dict:
            # Потік, що вийшов з магазину в Super_Sink = потоку, який магазин отримав
            received = flow_dict[store][super_sink]
            if received > 0:
                store_flows.append({"Магазин": store, "Отриманий потік": received})

    # Виводимо таблицю 
    df_results = pd.DataFrame(store_flows)
    print(df_results.to_markdown(index=False))

    print("\n--- Аналіз вузьких місць (завантаженість ребер) ---")
    # Перевіримо, які ребра між Терміналами та Складами завантажені на 100%
    print("Ребро \t\t\t| Фактичний потік / Макс. здатність")
    print("-" * 50)
    for u, v, data in G.edges(data=True):
        if u in ["Super_Source"] or v in ["Super_Sink"]:
            continue # Пропускаємо технічні ребра
        
        capacity = data['capacity']
        actual_flow = flow_dict[u][v]
        
        if actual_flow == capacity:
             print(f"{u} -> {v} \t| {actual_flow} / {capacity} (ЗАВАНТАЖЕНО НА 100%)")
        elif actual_flow > 0:
             print(f"{u} -> {v} \t| {actual_flow} / {capacity}")

# Запуск функції
solve_logistics_flow()