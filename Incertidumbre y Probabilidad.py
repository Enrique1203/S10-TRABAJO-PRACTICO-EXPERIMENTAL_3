import random

tiradas = [random.randint(1, 6) for _ in range(10)]
print("Tiradas:", tiradas)

exitos = sum(1 for t in tiradas if t > 4)
probabilidad = exitos / len(tiradas)
print(f"Veces que salió >4: {exitos}")
print(f"Probabilidad estimada: {probabilidad:.2f}")