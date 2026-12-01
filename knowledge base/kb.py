from itertools import product

def implies(p, q):
    return not p or q

def knowledge_base(model):

    P = model["P"]
    Q = model["Q"]
    R = model["R"]

    return (
        P and
        implies(P, Q) and
        implies(Q, R)
    )

def query(model):
    return model["R"]

def entails():

    symbols = ["P", "Q", "R"]
    result = True

    print("P\tQ\tR\tKB\tQuery")
    print("-" * 40)

    for values in product(
        [False, True], repeat=3
    ):

        model = dict(zip(symbols, values))

        kb_value = knowledge_base(model)
        query_value = query(model)

        print(
            int(model["P"]),
            int(model["Q"]),
            int(model["R"]),
            int(kb_value),
            int(query_value),
            sep="\t"
        )

        if kb_value and not query_value:
            result = False

    return result

print("Knowledge Base:")
print("P")
print("P -> Q")
print("Q -> R")
print("Query: R\n")

if entails():
    print("\nThe knowledge base entails the query.")
else:
    print("\nThe knowledge base does not entail the query.")
