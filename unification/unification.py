def is_variable(term):
    return isinstance(term, str) and term.startswith("?")

def substitute(term, substitutions):

    if is_variable(term) and term in substitutions:
        return substitute(substitutions[term], substitutions)

    if isinstance(term, tuple):
        return tuple(
            substitute(t, substitutions)
            for t in term
        )

    return term

def occurs(variable, term, substitutions):

    term = substitute(term, substitutions)

    if variable == term:
        return True

    if isinstance(term, tuple):
        return any(
            occurs(variable, t, substitutions)
            for t in term
        )

    return False

def unify(x, y, substitutions=None):

    if substitutions is None:
        substitutions = {}

    x = substitute(x, substitutions)
    y = substitute(y, substitutions)

    if x == y:
        return substitutions

    if is_variable(x):

        if occurs(x, y, substitutions):
            return None

        substitutions[x] = y
        return substitutions

    if is_variable(y):

        if occurs(y, x, substitutions):
            return None

        substitutions[y] = x
        return substitutions

    if isinstance(x, tuple) and isinstance(y, tuple):

        if len(x) != len(y):
            return None

        for a, b in zip(x, y):

            substitutions = unify(
                a, b, substitutions
            )

            if substitutions is None:
                return None

        return substitutions

    return None

expression1 = ("Knows", "?x", "Python")
expression2 = ("Knows", "Gunjan", "?y")

print("Expression 1:", expression1)
print("Expression 2:", expression2)

result = unify(expression1, expression2)

if result is not None:

    print("\nUnification Successful")
    print("Most General Unifier:")

    for variable, value in result.items():

        print(
            variable, "=",
            substitute(value, result)
        )

    print(
        "Unified Expression:",
        substitute(expression1, result)
    )

else:
    print("Unification Failed")
