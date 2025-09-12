class Bird:
    def fly(self):
        return "Bird is flying"

class Airplane:
    def fly(self):
        return "Airplane is flying"

def make_it_fly(obj):
    print(obj.fly())

if __name__ == "__main__":
    make_it_fly(Bird())
    make_it_fly(Airplane())
