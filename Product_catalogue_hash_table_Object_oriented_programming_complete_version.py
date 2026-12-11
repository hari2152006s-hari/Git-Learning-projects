class Product:
    def __init__(self,capacity):
        self.capacity = capacity
        self.table = [[]  for _ in range(capacity)]

    def hash_function_put_product(self,key,value):
        index = hash(key) % self.capacity

        bucket = self.table[index]
        for i,(k,v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key,value)
                return
        bucket.append((key,value))

    def keys(self):
        result = []
        for bucket in self.table:
            for k,v in bucket:
                result.append(k)
        return result

    def values(self):
        result = []
        for bucket in self.table:
            for k,v in bucket:
                result.append(v)
        return result

    def items(self):
        result = []
        for bucket in self.table:
            for k,v in bucket:
                result.append((k,v))
        return result

    def remove(self,key):
        bucket = self.table[hash(key) % self.capacity]
        for k,v in bucket:
            if k == key:
                bucket.remove((k,v))
                return

    def display(self):
        for i in range(len(self.table)):
            print(f"[{i}]",end=" ")
            for k in self.table[i]or[]:
                print(f"--->[{k}]",end=" ")
            print()

    @staticmethod
    def get_key():
        print("keys")
        for k in Product_dir.keys():
            print(k)

    @staticmethod
    def get_value():
        print("values")
        for v in Product_dir.values():
            print(v)

    @staticmethod
    def get_item():
        print("items")
        for k in Product_dir.items():
            print(k)

Product_dir = Product(10)

Product_dir.hash_function_put_product("iphone dou","₹2.319.00")
Product_dir.hash_function_put_product("lap","₹1,42,990.00")
Product_dir.hash_function_put_product("muse charm","₹49,999")
Product_dir.hash_function_put_product("meta glasses","₹22,400")
Product_dir.display()

Product_dir.get_key()
Product_dir.get_value()
Product_dir.get_item()

Product_dir.remove("iphone dou")
Product_dir.display()