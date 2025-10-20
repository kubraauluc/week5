from types import new_class


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None # oluşturduğumuz node nesnesinin next kısmı hiçbir şeyi işaret ediyor şu an, none yani

# istanbul ankara izmir adana kayseri
sehir1 = Node("İstanbul")
sehir2 = Node("Ankara")
sehir3 = Node("İzmir")
sehir4 = Node("Adana")
sehir5 = Node("Kayseri")
# bu dört veri ayrı ayrı oluşturuldu, hepsi birbirinden bağımsız şu an

sehir1.next = sehir2
sehir2.next = sehir3
sehir3.next = sehir4
sehir4.next = sehir5
#birbirlerine bağladık şimdi bunları ve elimizde linked bir list oldu

print(sehir1.data)
print(sehir1.next) # bu "next" sehir2'nin tutulduğu memory alanının adresini veriyor bize

temp = sehir1 # linked listimizin en başındaki şey ne, istanbul yani sehir1. bunu tanımlıyoruz

print("hey")
print(temp.next.next.next.data)

while temp != None:
    print(temp.data)
    temp = temp.next
#tüm listeyi yazdırmak için sırasıyla bakıyoruz. temp baktığımız şehri takip eden şey oluyor, bakışlarımız gibi
#ilk şehrin datasını print ettikten sonra artık sehir1 ile işimiz bitiyor ve sehir2'ye geçmemiz gerekiyor
# o yzüden temp = temp.next diyoruz. yani sıradaki şehre geçiyoruz aslında
# benim anlatım gücüm çok fena düşmüş bu arada. cümleleri hem devrik kuruyorum hem de çok da anlaşılabilir olmuyorlar
# :/

##### şimdiye kadar sadece node oluşturmuşuz şimdi linked list oluşturacakmışız
class linked_list:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_front(self, new):
        if self.head == None:
            self.head = new
            self.tail = new
        else:
            new.next = self.head
            self.head = new

    def add_back(self, new):
        if self.tail == None:
            self.tail = new
            self.head = new
        else:
            self.tail.next = new
            self.tail = new

    def add_to_the_middle(self, new):
        pass

    def traverse(self):
        temp = self.head
        while temp != None:
            print(temp.data)
            temp = temp.next

ulke1= Node("TÜRKİYE")
ulke2 = Node("Azerbaycan")
ulke3 = Node("Özbekistan")
ulke4 = Node("Türkmenistan")

ll = linked_list()
ll.add_front(ulke1)
ll.add_back(ulke2)
ll.add_front(ulke3)
ll.add_back(ulke4)
ll.traverse()

sozcuk1 = Node("bu")
sozcuk2 = Node("bir")
sozcuk3 = Node("cümle")
sozcuk4 = Node("değil")

tumce = linked_list()
tumce.add_front(sozcuk1)
tumce.add_front(sozcuk2)
tumce.add_back(sozcuk3)
tumce.add_front(sozcuk4)
tumce.traverse()
