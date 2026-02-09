def cartesian(set1, set2):
    return {(x, y) for x in set1 for y in set2}


def print_all_functions(domain, codomain):
    print(f"All functions from {domain} to {codomain}:\n")

    # This is pretty terribly inefficient and hardcoded and I'm not proud of it, but whatever
    first_half, second_half = (
        sorted(cartesian(domain, codomain))[: len(codomain)],
        sorted(cartesian(domain, codomain))[len(codomain) :],
    )

    for i in first_half:
        for j in second_half:
            print(sorted({i, j}))


def main():
    X = {"a", "b"}
    Y = {1, 2, 3}

    print(f"Cartesian product of {X} and {Y}:\n")

    print(sorted(cartesian(X, Y)), end="\n" * 3)

    print(
        f"Cardinality of the cartesion product X x Y is {len(cartesian(X, Y))}",
        end="\n" * 3,
    )

    print_all_functions(
        domain=X,
        codomain=Y,
    )


if __name__ == "__main__":
    main()
