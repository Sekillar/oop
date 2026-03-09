class ExtendedDict(dict):
    def __str__(self):
        return "\n".join(f"{k}: {v}" for k, v in self.items())

d = ExtendedDict(a=1, b=2, c=3)
print(d)