import time

def click_on_orb(MANA, click_power):
    return MANA + click_power

def mana_per_sec(production_rate):
    return production_rate


def status(MANA ,MYSTRY):
    print(f"Your Stats are : ")
    print(f"MANA - {MANA}")
    print(f"MYSTRY - {MYSTRY}")

def main():
    mana = 0 
    mystry  = 0
    click_power = 1
    production_of_mana = 1
    START_TIME_OF_GAME = int(time.time())
    while True:
        passing_time = (int(time.time())-START_TIME_OF_GAME)
        mana = click_on_orb(mana, click_power) + mana_per_sec(production_of_mana)
        if mana >= 10:
            print("upgrade availabe : +2 to mana gems to get +2 mana per sec")
        status(mana, mystry)




        time.sleep(1)


if __name__ == "__main__":
    main()