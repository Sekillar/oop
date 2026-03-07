class SafeDict:
    def __getattr__(self, name):
        return "N/A"

    def __delattr__(self, name):
        print(f"Удален атрибут {name}")
        return object.__delattr__(self, name)

d = SafeDict()
print(d.unknown)     # "N/A"
d.key = 10
del d.key 