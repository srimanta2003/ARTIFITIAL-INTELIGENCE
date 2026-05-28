RULES = [
    ('rain', 'wet'),
    ('wet', 'slippery'),
]
FACTS = {'rain'}


def infer(rules, facts):
    new_facts = set(facts)
    added = True
    while added:
        added = False
        for antecedent, consequent in rules:
            if antecedent in new_facts and consequent not in new_facts:
                new_facts.add(consequent)
                added = True
    return new_facts


def main():
    print('Modus Ponens Inference')
    results = infer(RULES, FACTS)
    print('Initial facts:', FACTS)
    print('Inferred facts:', results)


if __name__ == '__main__':
    main()
