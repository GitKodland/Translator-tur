import random #Random modüiünü içe aktar
import time #Time modüiünü içe aktar


eng_words = ['Hi','Bye','Task', 'Programm'] #İngilizce kelimeler listesini tanımlar
tr_words = ['Merhaba','Hoşça kalın','Görev', 'Program'] #Türkçe kelimeler listesini tanımlar
score = 0 #Score değişkenini 0 olarak tanımlar

mode = input("Bir mod seçin: Yeni kelimeler eklemek için 0, çeviri yapmak için 1: \n") #Mode değişkenini input satırı yolu ile kullanıcıya sorarak tanımlar olarak tanımlar
while ((mode != '0') and (mode != '1')):  #Mode değeri 1 veya 0 olana kadar:
    mode = input("Geçersiz sembol! Sadece 0 veya 1 yazın (Yeni kelimeler eklemek için 0, çeviri yapmak için 1) \n") #Mode değişkenini input satırı yolu ile kullanıcıya sorarak tanımlar olarak tanımlarr:

if mode == "1": #Mod 1 ise:
    print("Çevirebildiğiniz kadar kelime çevirin! 10 hakkınız var!") #"Çevirebildiğiniz kadar kelime çevirin! 10 hakkınız var!" der,
    for i in range(10): #"For döngüsünü i için 10 defa" olarak açar,
        number = random.randint(0, len(eng_words)-1) #Number değişkenini 0 ile İngilizce kelimelerin uzunluğu eksi 1 olarak tanımlar, çünkü (liste uzunluğu 5 olarak varsayılır) uzunluk 5 olur ama biz liste elemanını rastgele seçmek istediğimiz için ve liste indexleri 0 dan başladığından 0-5 aralığı değil 0-4 aralığı bize lazım
        print("Tercümesi bu şekilde olmalı: " + eng_words[number]) #"Tercümesi bu şekilde olmalı: " deyip ingilizce verir ve,
        if input() == tr_words[number]:  #kullanıcı doğru bildi ise,,
            print("Harika!!!") #"Harika!!!" der,,,
            score += 1 #Score 1 artar
        else: #Yanlışsa eğer:
            print("Bir yanlışlık var... Doğru kelime - " + eng_words[number]) #"Bir yanlışlık var... Doğru kelime - " der ve doğru kelimeyi söyler.
else: #Mod 1 değil ise:
    word = input("İngilizce bir kelime yazın: ") #1 ing kelime ister
    translate = input("Kelimenin tercümesini yazın: ") #1 tr karşılık ister
    if len(word) > 0 and len(translate) > 0: #Bu değerler eğerki 1den büyükse,
        eng_words.append(word) #1 ing kelimeyi ekler
        tr_words.append(translate) #1 tr karşılık ekler
        print("Kelime başarıyla eklendi!")  #"Kelime başarıyla eklendi!" der.


""" sonsuz luğa doğru yorum satırı...
Bu sorulardan birini veya hepsini yanıtlayın!

Proje genel olarak ne yapıyor?

Projede hangi değişkenler kullanılıyor ve neden?

Bu programda ne tür bir döngü kullanılıyor ve neden?

tabikide hepsi:

Bu sorulardan hepsinin yanıtı!

Proje genel olarak bir çeviri oyunu ve aynı zamanda bir kelime ekleyici (anlam ve ingilizce) görevi görüyor ve bunları yapıyor.

Projede [score, mode, number, word, translate, eng_words[liste], tr_words[liste]] değişkenlerini kullanılıyor ve çünkü {score puan saklamak eklemek için, mode kullanıcı isteğini kontrol ve hata önleme için eklemek için, number random sayı için eklemek için, word ing kelime eklemek için, translate çeviri eklemek için, eng_words[liste] ing karşılıklar için, tr_words[liste] tr karşılıklar için} bu sebeplerlen.

Bu programda hata önlemi için while döngüsü kullanılıyor.

#Adalet Ö*** B*** (KODLAND PRO ÖĞRENCİ (TR))
