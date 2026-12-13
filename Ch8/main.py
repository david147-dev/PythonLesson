# 1. import module_name
import city_name
print(city_name.city_country('santiago', 'chile'))

# 2. from module_name import function_name
from city_name import city_country
print(city_country('yangon', 'myanmar'))

# 3. from module_name import function_name as fn
from city_name import city_country as cc
print(cc('tokyo', 'japan'))

# 4. import module_name as mn
import city_name as cf
print(cf.city_country('paris', 'france'))

# 5. from module_name import *
from city_name import *
print(city_country('cairo', 'egypt'))