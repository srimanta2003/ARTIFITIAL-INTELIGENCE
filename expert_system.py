RULES = [
    ('high_fever', 'flu'),
    ('cough', 'flu'),
    ('rash', 'measles'),
    ('runny_nose', 'cold'),
]


def diagnose(symptoms):
    conclusions = set()
    for symptom in symptoms:
        for rule_symptom, disease in RULES:
            if symptom == rule_symptom:
                conclusions.add(disease)
    if not conclusions:
        return 'No clear diagnosis'
    return ', '.join(sorted(conclusions))


def main():
    sample_symptoms = ['cough', 'runny_nose']
    print('Expert System Diagnosis')
    print('Symptoms:', sample_symptoms)
    print('Diagnosis:', diagnose(sample_symptoms))


if __name__ == '__main__':
    main()
