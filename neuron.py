import matplotlib.pyplot as plt
import numpy as np

def step(z: float) -> int:
    return 1 if z >= 0 else 0

def sigmoid(z: float | np.ndarray) -> float | np.ndarray:
    return 1 / (1 + np.exp(-z))

def predict(inputs: np.ndarray, weights: np.ndarray, bias: float) -> int:
    z = np.dot(inputs, weights) + bias
    return step(z)


# test_state = np.array([0.1, 0.0, 0.9])

# random_weights = np.array([0.8, 0.5, 0.9])

# test_bias = 0.0

# raw_z = np.dot(test_state, random_weights) + test_bias
# decision = predict(test_state, random_weights, test_bias)
# confidence = sigmoid(raw_z) * 100
# print(f"Взвешенная сумма z = {raw_z:.2f}")
# print(f"Решение бота: {decision} (уверенность в атаке: {confidence:.1f}%)")


X_train = np.array([
    # --- Идеальные и хорошие условия для атаки (1) ---
    [0.9, 0.8, 0.9],  # Почти фулл статы, враг рядом -> Атака
    [0.8, 0.9, 0.4],  # Много HP и патронов, враг далеко -> Атака
    [0.6, 0.7, 0.8],  # Средние статы, враг близко -> Атака
    [0.7, 0.6, 0.7],  # Уверенный середняк -> Атака
    [1.0, 0.5, 0.9],  # Фулл HP, половина обоймы, враг в упор -> Атака
    [0.5, 1.0, 0.6],  # Половина HP, но полный боезапас -> Атака
    [0.8, 0.8, 0.2],  # Отличные ресурсы, можно стрелять издалека -> Атака
    [0.6, 0.6, 0.9],  # Ресурсов впритык, но враг слишком близко -> Атака
    [0.9, 0.4, 0.8],  # Много HP, маловато патронов, но задавит массой -> Атака
    [0.7, 0.8, 0.5],  # Хороший запас патронов и HP -> Атака

    # --- Плохие условия, нужно отступать (0) ---
    [0.2, 0.9, 0.9],  # Мало HP, патроны не спасут -> Отступление
    [0.9, 0.1, 0.8],  # Много HP, но почти пустой магазин -> Отступление
    [0.1, 0.1, 0.9],  # Критическое состояние, враг рядом -> Отступление
    [0.3, 0.2, 0.5],  # Всё плохо -> Отступление
    [0.4, 0.4, 0.9],  # Недостаточно ресурсов для ближнего боя -> Отступление
    [0.2, 0.5, 0.2],  # Мало HP, враг далеко (лучше уйти) -> Отступление
    [0.8, 0.0, 0.9],  # Ноль патронов в упор -> Отступление
    [0.3, 0.8, 0.3],  # Мало здоровья для перестрелки на дистанции -> Отступление
    [0.5, 0.2, 0.7],  # Половина HP, но стрелять почти нечем -> Отступление
    [0.1, 0.9, 0.1],  # На один выстрел, враг далеко -> Отступление
])

y_train = np.array([
    1, 1, 1, 1, 1, 1, 1, 1, 1, 1,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0
])

np.random.seed(42)
weights = np.random.uniform(-1.0, 1.0, size=3)
bias = 0.0
learning_rate = 0.11
epochs = 50
errors_history = []
print("-----Начало обучения:-----")
print(f"Стартовые случайные веса: {np.round(weights, 2)}\n")
for epoch in range(epochs):
    total_errors = 0
    for inputs, target in zip(X_train, y_train):
        guess = predict(inputs, weights, bias)

        error = target - guess

        if error != 0:
            weights = weights + learning_rate * error * inputs
            bias = bias + learning_rate * error
            total_errors += 1

    errors_history.append(total_errors)
    print(f"Эпоха {epoch + 1:02d} | Ошибок: {total_errors} | Веса: {np.round(weights, 2)}")

print("\n-----Обучение завершено-----")
print(f"Итоговые веса (HP, Патроны, Близость): {np.round(weights, 2)}")
print(f"Итоговое смещение (характер bias): {bias:.2f}\n")

test_situations = [
    ("Снайпер", np.array([0.95, 0.85, 0.3])),
    ("Раненый с полным магазином", np.array([0.15, 0.95, 0.9])),
    ("Здоровый, но с пустым магазином", np.array([0.90, 0.05, 0.9])),
    ("Штурмовик в норме", np.array([0.75, 0.65, 0.8])),
]

for name, state in test_situations:
    raw_score = np.dot(state, weights) + bias
    confidence = sigmoid(raw_score) * 100
    action = "АТАКОВАТЬ!" if step(raw_score) == 1 else "ОТСТУПАТЬ!"
    print(f"{name:30s} -> {action:11s} (уверенность в атаке: {confidence:.1f}%)")


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(range(1, epochs + 1), errors_history, marker="o", color="#2b8cbe", linewidth=2)
ax1.set_title("Процесс обучения нейрона (Ошибки по эпохам)")
ax1.set_xlabel("Номер эпохи")
ax1.set_ylabel("Количество ошибок")
ax1.set_yticks(range(0, max(errors_history) + 2))
ax1.grid(True, linestyle="--", alpha=0.5)

hp_grid, ammo_grid = np.meshgrid(np.linspace(0, 1, 100), np.linspace(0, 1, 100))
z_grid = hp_grid * weights[0] + ammo_grid * weights[1] + 0.8 * weights[2] + bias
prob_grid = sigmoid(z_grid)
contour = ax2.contourf(hp_grid, ammo_grid, prob_grid, levels=20, cmap="RdYlGn", alpha=0.85)
plt.colorbar(contour, ax=ax2, label="Вероятность атаки (0 = Бежать, 1 = Атаковать)")
for inputs, target in zip(X_train, y_train):
    color = "lime" if target == 1 else "red"
    ax2.scatter(inputs[0], inputs[1], color=color, edgecolors="black", s=90, zorder=5)

ax2.set_title("Карта решений ИИ (Здоровье vs Патроны)")
ax2.set_xlabel("Здоровье бота (HP)")
ax2.set_ylabel("Запас патронов (Ammo)")
ax2.grid(True, linestyle=":", alpha=0.4)
plt.tight_layout()
plt.show()