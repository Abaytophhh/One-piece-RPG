from random import randint

class Hero:
    def __init__(self, name, hp, damage):
        self.name = name
        self.max_hp = hp
        self.hp = hp
        self.damage = damage
        self.level = 1

    def info(self):
        print(f"{self.name} | HP:{self.hp} | DMG:{self.damage} | LVL:{self.level}")

    def attack(self, enemy):
        print(f"{self.name} атакует {enemy.name}")
        enemy.hp -= self.damage
        if enemy.hp < 0:
            enemy.hp = 0

    def level_up(self):
        self.level += 1
        self.max_hp += 200
        self.hp = self.max_hp
        self.damage += 50
        print(f"{self.name} повысил уровень до {self.level}")

    def heal_team(self, team):
        print("Чоппер лечит команду")
        for member in team:
            if member.hp > 0:
                member.hp += 200
                if member.hp > member.max_hp:
                    member.hp = member.max_hp



class Alchemist(Hero):
    def hello(self):
        print(f"Приветствую Пират, меня зовут Чопепер")
    def attack(self,enemy):
        print(f'{self.name} Использует ядовитые зелья на ')

class Sniper(Hero):
    def hello(self):
        print(f"Приветствую Накама , Я бог Санджи, Мечтаю стать бестрашным ")
    def attack(self,enemy):
        print(f'{self.name} Натягивают свою рагатку, использует свое фирменное прием,ГОН ')


class SWORDMEN(Hero):
    def hello(self):
        print(f"Приветствую Прохожий,Я РОРОНО ЗОРО, Стану ВЕЛИЧАЙШИМ МЕЧНИКОМ ВО ВССЕМ ГРАНД ЛАЙН , Моя цена 150009900")
    def attack(self,enemy):
        print(f'{self.name} Включает Хакки + Трехмечовой стиль атаки мечами,снося пол города ')



print("Добро пожаловать в приключение One Piece")
print("Мугивары отправляются к Лаф Тейлу")
print("Победите сильнейших врагов и станьте Королем Пиратов\n")


luffy = Hero("Luffy", 3700, 600)
zoro = SWORDMEN("Zoro", 3200, 540)
sanji = Sniper("Sanji", 2900, 430)
chopper = Alchemist("Chopper", 2500, 370)

crew = [luffy, zoro, sanji, chopper]


islands = [
    {"name": "Dress Rosa", "boss": Hero("Fujitora", 3500, 650)},
    {"name": "Sabaody", "boss": Hero("Kizaru", 3800, 580)},
    {"name": "Impel Down", "boss": Hero("Magellan", 4000, 550)},
    {"name": "Skypiea", "boss": Hero("Enel", 4200, 570)},
    {"name": "Mary Geoise", "boss": Hero("Gorosei", 6000, 600)}
]

secret_boss = {"name": "Laugh Tale", "boss": Hero("Im-sama", 8000, 1000)}


for island in islands:
    print(f"\nВы прибыли на остров {island['name']}")
    boss = island['boss']
    print(f"Появился {boss.name}")

    while boss.hp > 0:
        print("\n1 Атаковать")
        print("2 Лечение (Чоппер)")
        action = input("Выбор: ")

        if action == "2":
            chopper.heal_team(crew)
            continue

        print("\nВыберите персонажа:")
        for i in range(len(crew)):
            print(f"{i+1} {crew[i].name} HP:{crew[i].hp}")

        try:
            choice = int(input("Выбор: ")) - 1
        except:
            continue

        if choice < 0 or choice >= len(crew):
            continue

        if crew[choice].hp <= 0:
            print("Этот персонаж побежден")
            continue

        crew[choice].attack(boss)

        if boss.hp <= 0:
            print(f"{boss.name} побежден")
            for member in crew:
                member.level_up()
            break

        alive = [c for c in crew if c.hp > 0]
        if not alive:
            print("Команда проиграла")
            exit()

        target = alive[randint(0, len(alive)-1)]
        target.hp -= boss.damage
        print(f"{boss.name} атакует {target.name}")
        if target.hp < 0:
            target.hp = 0


print(f"\nВы прибыли на остров {secret_boss['name']}")
boss = secret_boss['boss']
print(f"Появился {boss.name}")

while boss.hp > 0:
    print("\nВыберите персонажа:")
    for i in range(len(crew)):
        print(f"{i+1} {crew[i].name} HP:{crew[i].hp}")

    try:
        choice = int(input("Выбор: ")) - 1
    except:
        continue

    if choice < 0 or choice >= len(crew):
        continue

    if crew[choice].hp <= 0:
        continue

    crew[choice].attack(boss)

    if boss.hp <= 0:
        print("Im-sama побежден")
        break

    alive = [c for c in crew if c.hp > 0]
    if not alive:
        print("Мугивары проиграли")
        exit()

    target = alive[randint(0, len(crew)-1)]
    target.hp -= boss.damage
    print(f"{boss.name} атакует {target.name}")
    if target.hp < 0:
        target.hp = 0

print("""
После победы над Gorosei и секретным боссом Im-sama...
Мугивары прибывают на Лаф Тейл.

Среди древних руин...

ОНИ НАХОДЯТ ВАН ПИС!!!

Луффи пробуждает Gear 5 полностью!
Он становится КОРОЛЁМ ПИРАТОВ!

Новая Эра Свободы начинается!
""")