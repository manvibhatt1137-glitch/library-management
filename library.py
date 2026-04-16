class Library:
    def __init__(self,name,address):
        self.name = name
        self.address = address
l1 = Library("public library", "123 main street")
print(f"name of the library : {l1.name}")
print(f"address : {l1.address}")
