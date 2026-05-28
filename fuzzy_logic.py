def membership_temperature(value):
    cold = max(0, min(1, (15 - value) / 10))
    warm = max(0, min(1, (value - 10) / 10, (30 - value) / 10))
    hot = max(0, min(1, (value - 20) / 10))
    return {'cold': cold, 'warm': warm, 'hot': hot}


def infer_fan_speed(temp_value):
    temp_level = membership_temperature(temp_value)
    speed = 0.0
    weight = 0.0

    speed += temp_level['cold'] * 1
    weight += temp_level['cold']
    speed += temp_level['warm'] * 5
    weight += temp_level['warm']
    speed += temp_level['hot'] * 10
    weight += temp_level['hot']

    return speed / weight if weight else 0


def main():
    print('Fuzzy Logic Example')
    for temp in [5, 12, 18, 25, 32]:
        labels = membership_temperature(temp)
        fan = infer_fan_speed(temp)
        print(f'Temp={temp}, labels={labels}, fan_speed={fan:.2f}')


if __name__ == '__main__':
    main()
