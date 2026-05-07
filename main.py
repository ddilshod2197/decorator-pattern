class Model:
    def __init__(self):
        self.data = []

    def add_data(self, value):
        self.data.append(value)

    def get_data(self):
        return self.data


class View:
    def __init__(self):
        self.model = Model()

    def display_data(self):
        print("Data:", self.model.get_data())


class Controller:
    def __init__(self):
        self.view = View()

    def add_data(self, value):
        self.view.model.add_data(value)
        self.view.display_data()


def main():
    controller = Controller()
    controller.add_data(10)
    controller.add_data(20)
    controller.add_data(30)


if __name__ == "__main__":
    main()
```

Kodda MVC (Model-View-Controller) modeli quyidagicha ishlaydi:

- Model: Bu qism ma'lumotlarni saqlaydi va ularni o'zgartiradi.
- View: Bu qism ma'lumotlarni ko'rsatadi.
- Controller: Bu qism Model va View o'rtasidagi aloqani boshqaradi.
