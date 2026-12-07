class HashTable:
    def __init__(self, capacity):
        self.capacity = capacity
        self.table = [[] for _ in range(capacity)]

    def hash_function_put_item(self, key, value):
        index = hash(key) % self.capacity
        bucket = self.table[index]
        bucket.append((key, value))

    def display(self):
        for i in range(len(self.table)):
            print(f"[{i}]🪣",end=" ")
            for v in self.table[i]or []:
                print(f"--->[{v}]",end=" ")
            print()

hash_table = HashTable(8)

hash_table.hash_function_put_item("rc car", "500rs")
hash_table.hash_function_put_item("rc airplane", "1000rs")
hash_table.hash_function_put_item("rc boat", "700rs")

hash_table.display()