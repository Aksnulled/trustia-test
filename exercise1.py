# Largeur max d'un bloc 
MAX_WIDTH = 100

sentences = {
    "clean_code":       "Clean code makes maintenance easier",
    "test_often":       "Testing often avoids many errors",
    "hidden_1":         "This sentence must not be displayed",
    "hidden_2":         "This sentence must not be displayed",
    "hidden_3":         "Good code should remain simple and clear",
    "simplicity":       "Simplicity improves code quality",
    "refactoring":      "Refactoring improves understanding",
}

blocks = [
    ["clean_code"],
    ["test_often"],
    ["simplicity", "refactoring"],
]

def print_block(lines: list[str]) -> None:
    separator = "-" * MAX_WIDTH

    print(separator)
    for line in lines:
        text = line.lower()
        # Texte aligné à droite, avec | de chaque côté
        # Largeur intérieure = MAX_WIDTH - 2 (les deux |)
        inner_width = MAX_WIDTH - 2
        print(f"|{text.rjust(inner_width)}|")
    print(separator)

def display_blocks(blocks: list[list[str]], sentences: dict) -> None:
    for block_keys in blocks:
        lines = [sentences[key] for key in block_keys if key in sentences]
        if lines:
            print_block(lines)

if __name__ == "__main__":
    display_blocks(blocks, sentences)
