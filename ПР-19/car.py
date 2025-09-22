def carmake_car(make, model, **car_info):
    car = {}
    car['make'] = make
    car['model'] = model
    for key, value in car_info.items():
        car[key] = value
    print(car)
    return car
