import io
import tokenize


def detect_errors(code):

    errors = []

    try:
        for token in tokenize.generate_tokens(
            io.StringIO(code).readline
        ):

            if token.type == tokenize.ERRORTOKEN:

                token_text = token.string.strip() or repr(token.string)

                errors.append(
                    f"Line {token.start[0]}, Column {token.start[1] + 1}: Invalid token {token_text}"
                )

    except tokenize.TokenError as e:

        message, (line, column) = e.args

        errors.append(
            f"Line {line}, Column {column + 1}: {message}"
        )

    except SyntaxError as e:

        if e.lineno is not None:

            errors.append(
                f"Line {e.lineno}, Column {e.offset or 1}: {e.msg}"
            )

        else:

            errors.append(e.msg)

    return errors