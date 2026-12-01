class Loader:
    def __init__(self, file):
        self.filepath = file
    
    def load(self) -> str:
        split = self.filepath.split("/")
        split[-1] = split[-1].split("_")[0] + "_input"
        new_path = "/".join(split)

        try:
            with open(new_path) as f:
                return f.read()
        except FileNotFoundError:
            _ = f"File {new_path} not found. Put your AoC input in that file."
            raise FileNotFoundError(_)
