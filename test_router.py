import tempfile, pathlib, os
import router
from router import MODELS, classify, command

assert classify("fix a typo in README") == "light"
assert classify("add a login button") == "standard"
assert classify("design a login button") == "standard"
assert classify("list every security hole in auth") == "heavy"
assert classify("refactor the entire repo") == "heavy"
assert classify("x" * 3000) == "heavy"
for tool in MODELS:
    for tier in MODELS[tool]:
        assert command(tool, tier, "t")[0] == tool
assert command("gemini", "heavy", "-x")[-2:] == ["-p", "-x"]

with tempfile.TemporaryDirectory() as d:
    os.environ["HOME"] = os.environ["USERPROFILE"] = d
    router.install_codex()
    f = pathlib.Path(d, ".codex", "agents", "heavy.toml")
    assert 'model = "gpt-6.2-astra"' in f.read_text()
    f.write_text("mine")
    router.install_codex()
    assert f.read_text() == "mine"
print("ok")
