from router import MODELS, classify, command

assert classify("fix a typo in README") == "light"
assert classify("add a login button") == "standard"
assert classify("list every security hole in auth") == "heavy"
assert classify("x" * 3000) == "heavy"
for tool in MODELS:
    for tier in MODELS[tool]:
        assert command(tool, tier)[0] == tool
print("ok")
