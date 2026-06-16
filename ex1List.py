name = ["Joy","Isabelle","Gemma","Zephaniah","Valerie"]
print(name[1])

name[0] = 'Arnold'
print(name)

name.append('Joyce')
print(name)

name.insert( 2, 'Bathel')
print(name)

name.remove('Gemma')
print(name)

print(name[-1])

birds = ["Parrot","Eagle","Vulture","Flamingo","Ostrich","Crested Crane","Peacock"]
print(birds[2],birds[3],birds[4])

countries = ["Singapore","Japan","Uganda","Kenya","Rwanda","Congo"]
print(countries)

for country in countries:
    print(country)

animals = ["cat","dog","rabbit","cow","hen","zebra","goat"]
animals.sort()
print(animals)

animals.sort(reverse=True)
print(animals)

target_letter = 'a'
for animal in animals:
    if target_letter in animal:
     print(animal)

firstName = ['Nalumansi']
secondName = ['Joyce']
firstName.extend(secondName)
print(firstName)