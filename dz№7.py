import csv
from dataclasses import dataclass

class Transformer:
    SEX_DICT = {
        "male": "совершил",
        "female": "совершила"
    }

    DEVICE_DICT = {
        "laptop": "ноутбука",
        "desktop": "персонального компьютера",
        "tablet": "планшета",
        "mobile": "мобильного устройства"
    }

    @staticmethod
    def format_age(age: str) -> str:
        age = int(age)
        if 11 <= (age % 100) <= 14:
            return "лет"
        last_digit = age % 10

        if last_digit == 1:
            return "год"
        if 2 <= last_digit <= 4:
            return "года"
        return "лет"

    @staticmethod
    def format_sex(sex: str) -> str:
        return "женского" if sex == "female" else "мужского"


@dataclass
class Client:
    name: str
    device_type: str
    browser: str
    sex: str
    age: str
    bill: str
    region: str

    def result(self):
        sex = Transformer.format_sex(self.sex)
        age_word = Transformer.format_age(self.age)
        sex_word = Transformer.SEX_DICT.get(self.sex, "")
        device = Transformer.DEVICE_DICT.get(self.device_type, "")
        return (
            f"Пользователь {self.name} {sex} пола, "
            f"{self.age} {age_word} {sex_word} покупку на "
            f"{self.bill} y.e. "
            f"с {device} в браузере "
            f"{self.browser}. "
            f"Регион, из которого совершалась покупка: {self.region}"
        )


def main():
    with open("web_clients_correct.csv", "r") as file_csv:
        reader = csv.reader(file_csv)
        next(reader)

        with open("result.txt", "r+") as result:
            result.truncate(0)
            for row in reader:
                client = Client(*row)
                result.write(client.result() + "\n")

main()