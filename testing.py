import sys
import matplotlib.pyplot as plt


def fibonacci1(n):
    prev = 1
    curr = 1
    yield 1
    for _ in range(n-1):
        prev, curr = curr, curr + prev
        yield curr

def fibonacci2(n):
    result = [1]
    prev = 1
    curr = 1
    for _ in range(n-1):
        prev, curr = curr, curr + prev
        result.append(curr)
    return result


generator_list = []
list_function_list = []
for i in range(1, 1001):
    generator_list.append(sys.getsizeof(fibonacci1(i)))
    list_function_list.append(sys.getsizeof(fibonacci2(i)))

fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(generator_list, color="steelblue", label="fibonacci1 (generator)")
ax.plot(list_function_list, color="coral", label="fibonacci2 (list)")
ax.set_xlabel("n")
ax.set_ylabel("Size (bytes)")
ax.set_title("Fibonacci: Generator vs List Memory Usage")
ax.legend()
ax.grid(alpha=0.3)

plt.tight_layout()
plt.savefig("fibonacci_comparison.png", dpi=150)
plt.show()
