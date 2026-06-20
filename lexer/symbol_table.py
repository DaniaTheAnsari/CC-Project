import keyword

def build_symbol_table(tokens):

    symbols = []
    added = set()

    for token in tokens:

        if token["type"] == "NAME":

            if not keyword.iskeyword(token["value"]):

                if token["value"] not in added:

                    symbols.append({
                        "identifier": token["value"],
                        "line": token["line"]
                    })

                    added.add(token["value"])

    return symbols