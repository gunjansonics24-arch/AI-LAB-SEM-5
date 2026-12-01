from itertools import combinations

def negate(literal):

    if literal.startswith("~"):
        return literal[1:]

    return "~" + literal

def resolve(clause1, clause2):

    resolvents = set()

    for literal in clause1:

        opposite = negate(literal)

        if opposite in clause2:

            result = (
                (clause1 - {literal}) |
                (clause2 - {opposite})
            )

            tautology = any(
                negate(x) in result
                for x in result
            )

            if not tautology:
                resolvents.add(frozenset(result))

    return resolvents

def display(clause):

    if not clause:
        return "{}"

    return " OR ".join(sorted(clause))

def resolution(knowledge_base, query):

    clauses = set(
        frozenset(c)
        for c in knowledge_base
    )

    clauses.add(frozenset([negate(query)]))

    print("Clauses after negating query:")

    for clause in sorted(
        clauses, key=display
    ):
        print(display(clause))

    while True:

        new_clauses = set()

        for c1, c2 in combinations(
            sorted(clauses, key=display), 2
        ):

            results = resolve(c1, c2)

            for result in results:

                if not result:

                    print(
                        "\nResolving:",
                        display(c1),
                        "and",
                        display(c2)
                    )

                    print("Empty clause obtained: {}")
                    return True

                if result not in clauses and \
                   result not in new_clauses:

                    print(
                        "Derived:",
                        display(result)
                    )

                    new_clauses.add(result)

        if not new_clauses:
            return False

        clauses.update(new_clauses)

knowledge_base = [
    {"Human(Socrates)"},

    {"~Human(Socrates)",
     "Mortal(Socrates)"},

    {"~Mortal(Socrates)",
     "Living(Socrates)"}
]

query = "Living(Socrates)"

print("Query:", query, "\n")

if resolution(knowledge_base, query):
    print("\nQuery proved using resolution.")
else:
    print("\nQuery cannot be proved.")
