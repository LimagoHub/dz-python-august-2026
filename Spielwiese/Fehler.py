class WagnerIstPleite(Exception):
    pass

class XyzFehler(Exception):
    pass


def up():
    try:
        up_impl()
    except WagnerIstPleite as e:
        print(type(e).__name__)
        print(e)
    except ZeroDivisionError as e:
        print(type(e).__name__)
        print(e)
    except Exception as e:
        print(type(e).__name__)
        print(e)
    finally:
        print("Vielen Dank, sie habe ein kleines Unterprogramm echt glücklich gemacht")

def up_impl():

    a = 0
    b = 0
    c = a / b

    #raise WagnerIstPleite("Hand heben")


up()

print("Vielen Dank, Sie haben ein kleines Programm echt glücklich gemacht")
