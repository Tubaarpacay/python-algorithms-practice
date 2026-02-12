names = [
    "Adam",
    [
        "Bob",
        [
            "Chet",
            "Cat",
        ],
        "Barb",
        "Bert"
    ],
    "Alex",
    [
        "Bea",
        "Bill"
    ],
    "Ann"
]


def count_leaf_items(item_list):
    """Recursively counts and returns the
       number of leaf items in a (potentially
       nested) list.
    """
    count = 0
    for item in item_list:
        if isinstance(item, list):
            count += count_leaf_items(item)
        else:
            count += 1

    return count


houses = ["Eric's house", "Kenny's house", "Kyle's house", "Stan's house"]

# Each function call represents an elf doing his work 
def deliver_presents_recursively(houses):
    # Worker elf doing his work
    if len(houses) == 1:
        house = houses[0]
        print("Delivering presents to", house)

    # Manager elf doing his work
    else:
        mid = len(houses) // 2
        first_half = houses[:mid]
        second_half = houses[mid:]

        # Divides his work among two elves
        deliver_presents_recursively(first_half)
        deliver_presents_recursively(second_half)



def sum_recursive(current_number, accumulated_sum):
    # Base case
    # Return the final state
    if current_number == 11:
        return accumulated_sum

    # Recursive case
    # Thread the state through the recursive call
    else:
        return sum_recursive(current_number + 1, accumulated_sum + current_number)



def list_sum_recursive(input_list):
    # Base case
    if input_list == []:
        return 0

    # Recursive case
    # Decompose the original problem into simpler instances of the same problem
    # by making use of the fact that the input is a recursive data structure
    # and can be deﬁned in terms of a smaller version of itself
    else:
        head = input_list[0]
        smaller_list = input_list[1:]
        return head + list_sum_recursive(smaller_list)



def fibonacci_recursive(n):
    print("Calculating F", "(", n, ")", sep="", end=", ")

    # Base case
    if n == 0:
        return 0
    elif n == 1:
        return 1

    # Recursive case
    else:
        return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)



def sum_values_recursive(d):
    total = 0
    
    # Base case: Eğer dictionary boşsa, toplam 0 olmalı
    if not d:
        return 0
    
    for key, value in d.items():
        if isinstance(value, dict):
            # Eğer değer bir dictionary ise, rekürsif çağrı yapıyoruz
            total += sum_values_recursive(value)
        else:
            total += value
            
    return total



def sum_values_in_dict(input_dict):
    # Base case: Eğer dictionary boşsa, toplam 0 olmalı
    if len(input_dict) == 0:
        return 0

    else:
        # İlk anahtarı al
        key = list(input_dict.keys())[0]
        
        # Bu anahtarın değerlerini al
        values = input_dict[key]
        
        # Geriye kalan dictionary'yi al (ilk anahtarı ve değerini çıkararak)
        rest_of_dict = {}
        for k, v in input_dict.items():
            if k != key:
                rest_of_dict[k] = v

        # Bu anahtarın değerlerini toplamak için bir döngü kullanın
        total = 0
        for value in values:
            total += value

        # Rekürsif olarak kalan dictionary'nin toplamını ekle
        return total + sum_values_in_dict(rest_of_dict)



def product_of_previous(input_list, index=0, accumulated_product=1):
    # Base case: Eğer listede işlenecek eleman kalmadıysa, boş liste döndür
    if index == len(input_list):
        return []

    # Şu anki sayıyı al
    current_number = input_list[index]
    
    # Şu ana kadar birikmiş çarpımın sonucunu al
    product = accumulated_product
    
    # Geriye kalan listeyi işlemek için rekürsif çağrı yap
    return [product] + product_of_previous(input_list, index + 1, accumulated_product * current_number)



def factorial_sum_recursive(input_list):
    if len(input_list) == 0:
        return 0
    else:
        current_number = input_list[0]
        rest_of_list = input_list[1:]

        # Faktöriyel hesaplama
        fact = 1
        for i in range(1, current_number + 1):
            fact *= i

        return fact + factorial_sum_recursive(rest_of_list)


def nested_sum_recursive(input_list):
    if len(input_list) == 0:
        return 0
    else:
        current_element = input_list[0]
        rest_of_list = input_list[1:]
        try:
            # Eğer current_element bir listeyse, rekürsif çağrı yap
            return nested_sum_recursive(current_element) + nested_sum_recursive(rest_of_list)
        except TypeError:
            # Eğer current_element bir sayıysa, direkt topla
            return current_element + nested_sum_recursive(rest_of_list)


def sum_nested_dict(input_dict):
    if len(input_dict) == 0:  # Sözlük boşsa 0 döndür
        return 0
    else:
        total = 0
        for key, value in input_dict.items():
            try:
                # Eğer değer bir sözlükse
                value_items = value.items()
                total += sum_nested_dict(value)
            except AttributeError:
                try:
                    # Eğer değer bir listeyse
                    iter(value)
                    for item in value:
                        try:
                            # Liste içinde bir sözlük varsa
                            item_items = item.items()
                            total += sum_nested_dict(item)
                        except AttributeError:
                            # Liste içindeki sayılar
                            total += item
                except TypeError:
                    # Eğer değer bir sayıysa
                    total += value
        return total



class FactorialCalculator:
    def __init__(self, n):
        self.n = n  # Hesaplanacak faktöriyel sayısını tutar

    def calculate_factorial(self, current_number=None):
        if current_number is None:
            current_number = self.n  # Eğer bir parametre verilmediyse, sınıfın 'n' değeri kullanılır

        # Temel durum: 1! = 1, 0! = 1
        if current_number == 0 or current_number == 1:
            return 1
        else:
            # Rekürsif adım: current_number * (current_number - 1)!
            return current_number * self.calculate_factorial(current_number - 1)

# Kullanım:
factorial_calculator = FactorialCalculator(5)  # 5! hesaplanacak
result = factorial_calculator.calculate_factorial()
print(result)  # Çıktı: 120



class FibonacciCalculator:
    def __init__(self, n):
        self.n = n  # Fibonacci serisinin hangi elemanını hesaplayacağımızı belirler

    def calculate_fibonacci(self, current_number=None):
        if current_number is None:
            current_number = self.n  # Eğer başta bir değer verilmediyse, sınıfın 'n' değerini kullan

        # Temel durumlar: F(0) = 0 ve F(1) = 1
        if current_number == 0:
            return 0
        elif current_number == 1:
            return 1
        else:
            # Rekürsif durum: F(n) = F(n-1) + F(n-2)
            return self.calculate_fibonacci(current_number - 1) + self.calculate_fibonacci(current_number - 2)

# Kullanım:
fib_calculator = FibonacciCalculator(5)  # 5. Fibonacci sayısını hesaplayacağız
result = fib_calculator.calculate_fibonacci()
print(result)  # Çıktı: 5 (F(5) = 5)




class KeyLengthSum:
    def __init__(self, input_dict):
        self.input_dict = input_dict

    def sum_key_lengths_recursive(self):
        if len(self.input_dict) == 0:  # Eğer sözlük boşsa
            return 0
        else:
            total = 0
            new_dict = {}  # Kalan sözlük oluşturulacak
            for key in self.input_dict:
                value = self.input_dict[key]
                total += len(key)  # Anahtarın uzunluğunu ekle
                if type(value) == dict:  # Eğer değer bir sözlükse
                    total += KeyLengthSum(value).sum_key_lengths_recursive()  # Değer sözlükse içine git
                else:
                    pass  # Değer sözlük değilse bir şey yapma
            return total


# Test
input_dict = {
    "name": "Alice",
    "details": {
        "age": 25,
        "address": {
            "city": "Wonderland",
            "zip": "12345"
        }
    },
    "skills": {
        "primary": "Magic",
        "secondary": {
            "skill": "Potion making",
            "level": "Advanced"
        }
    }
}

key_length_calculator = KeyLengthSum(input_dict)
result = key_length_calculator.sum_key_lengths_recursive()
print("Toplam anahtar uzunluğu:", result)


def multiply_values_in_dict(input_dict):
    # Base case: Eğer dictionary boşsa, çarpım 1 olmalı (çarpma işleminin birimi 1'dir).
    if len(input_dict) == 0:
        return 1
    else:
        # İlk anahtarı al
        key = list(input_dict.keys())[0]
        
        # Bu anahtarın değerlerini al
        values = input_dict[key]
        
        # Geriye kalan dictionary'yi oluştur
        rest_of_dict = {}
        for k, v in input_dict.items():
            if k != key:
                rest_of_dict[k] = v
        
        # Bu anahtarın değerlerini çarpmak için bir döngü kullan
        product = 1
        for value in values:
            product *= value
        
        # Rekürsif olarak kalan dictionary'nin çarpımını ekle
        return product * multiply_values_in_dict(rest_of_dict)
    

input_dict = {
    "a": [1, 2, 3],
    "b": [4, 5],
    "c": [6]
}

print(multiply_values_in_dict(input_dict))


