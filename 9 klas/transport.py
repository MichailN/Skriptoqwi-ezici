n = int(input("Въведете брой километри: "))
day = input("Въведете период от деня (ден/нощ): ").strip().lower()

taxi_start = 0.70
taxi_day = 0.79
taxi_night = 0.90
bus_tariff = 0.09
train_tariff = 0.06

prices = []

if day == "ден":
    taxi_price = taxi_start + n * taxi_day
else:
    taxi_price = taxi_start + n * taxi_night
prices.append(taxi_price)

if n >= 20:
    bus_price = n * bus_tariff
    prices.append(bus_price)

if n >= 100:
    train_price = n * train_tariff
    prices.append(train_price)

print(f"Най-евтиният транспорт струва: {min(prices):.2f} лв.")