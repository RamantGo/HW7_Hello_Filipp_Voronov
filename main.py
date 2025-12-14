class Customer:
    def __init__(self, name, device_type, browser, sex, age, bill, region):
        self.name = name
        self.device_type = device_type
        self.browser = browser
        self.sex = sex
        self.age = int(age)
        self.bill = int(bill)
        self.region = region

    def get_device_type(self):
        if self.device_type == 'mobile':
            return 'мобильного'
        elif self.device_type == 'tablet':
            return 'мобильного'
        elif self.device_type == 'laptop':
            return 'десктопного'
        else:
            return 'десктопного'

    def get_verb(self):
        return 'совершила' if self.sex == 'female' else 'совершил'

    def get_gender_word(self):
        return 'женского' if self.sex == 'female' else 'мужского'

    def get_age_str(self):
        age = self.age
        if 11 <= age % 100 <= 14:
            return f"{age} лет"
        elif age % 10 == 1:
            return f"{age} год"
        elif 2 <= age % 10 <= 4:
            return f"{age} года"
        else:
            return f"{age} лет"

    def generate(self):
        device_desc = self.get_device_type()
        verb = self.get_verb()
        gender_word = self.get_gender_word()
        age_str = self.get_age_str()
        region = self.region

        return (
            f"Пользователь {self.name} {gender_word} пола, {age_str} {verb} "
            f"покупку на {self.bill} у.е. с {device_desc} браузера {self.browser}. "
            f"Регион, из которого совершалась покупка: {region}."
        )

def read_customers(filename):
    customers = []
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    for line in lines[1:]:
        parts = [part.strip() for part in line.strip().split(',')]
        if len(parts) != 7:
            continue
        name, device_type, browser, sex, age, bill, region = parts
        customers.append(Customer(name, device_type, browser, sex, age, bill, region))
    return customers

def write_descriptions(descriptions, output_filename):
    with open(output_filename, 'w', encoding='utf-8') as file:
        for desc in descriptions:
            file.write(desc + '\n')

def main():
    input_file = 'web_clients_correct.csv'
    output_file = 'customers_descriptions.txt'
    customers = read_customers(input_file)
    descriptions = [customer.generate() for customer in customers]
    write_descriptions(descriptions, output_file)

if __name__ == '__main__':
    main()