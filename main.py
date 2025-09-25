from changeMaker import ChangeMaker
if __name__ == "__main__":
    try:
        charged = int(input("Enter amount charged: Rs "))
        given = int(input("Enter amount given: Rs "))

        cm = ChangeMaker(charged, given)
        print(cm)

    except (TypeError, ValueError) as e:
        print("Error:", e)