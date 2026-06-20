import tokenize
import io

def generate_tokens(code):

    token_list = []

    try:

        token_generator = tokenize.generate_tokens(
            io.StringIO(code).readline
        )

        for token in token_generator:

            token_list.append({
                "type": tokenize.tok_name[token.type],
                "value": token.string,
                "line": token.start[0]
            })

    except Exception:
        pass

    return token_list