# Data Science SQL Project 2 - JOINS

## Proje Kurulumu

1. Projeyi **fork** edin ve kendi hesabınıza **clone** edin.
2. Terminal'de proje klasörüne girin.

### Mac / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Windows
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Veritabanı Kurulumu

Soruları çözebilmek için önce local PostgreSQL veritabanınızda tabloları oluşturmanız gerekiyor:

Tablolar ve veriler `scripts/setup.sql` dosyasında.

1. PostgreSQL'in bilgisayarınızda kurulu ve çalışır durumda olduğundan emin olun.
2. Tabloları kurun (iki yoldan biri):
   - **pgAdmin ile:** Sol menüde **`postgres`** veritabanına sağ tıklayıp **Query Tool**'u açın (testler bu veritabanına bağlanır). `scripts/setup.sql` dosyasını burada açın ve **tamamını tek seferde** çalıştırın (F5). Komutları tek tek seçip çalıştırmayın.
   - **Terminalden:** `data/question.py` içindeki şifreyi kendi şifrenizle değiştirin, sonra `python scripts/init_db.py` çalıştırın.
3. Tabloların doğru oluştuğundan emin olmak için her tabloya birer `SELECT *` sorgusu atın.

> **Not:** `data/question.py` içindeki `connect_db()` fonksiyonunda veritabanı bağlantı bilgileri var.
> Localinizde test ederken kendi bilgilerinizle değiştirin.
> **Pushlarken bu bilgileri varsayılan haliyle bırakın** (CI/CD ortamında bu bilgilerle çalışıyor).

> **Not:** `setup.sql` her çalıştığında tabloları silip baştan kurar; tekrar çalıştırmak güvenlidir. Testler beklenmedik şekilde kalıyorsa, aynı satırlar iki kez görünüyorsa ya da başka projenin tabloları karıştıysa `setup.sql`'in **tamamını** yeniden çalıştırman yeterli. Testi çalıştırdığında tablolardaki satır sayısı yanlışsa çıktı da seni uyarır.

## Başlangıç Ayarları

Kodlamaya başlamadan önce şu iki dosyada kendi bilgilerinizi güncellemeniz gerekiyor:

1. **`tests/test_question.py`** — Dosyanın başındaki `USER_ID = 0` satırına **kendi Kaizu ID'ni** yaz (Profile → Settings → User ID). Yazmazsan skorun gönderilmez.
2. **`data/question.py`** — `connect_db()` fonksiyonundaki veritabanı şifresini kendi local PostgreSQL şifrenizle değiştirin. **Pushlarken varsayılan haliyle bırakın.**

## Çalışma Şekli

- Sadece `data/question.py` dosyasında çalışın.
- Her `question_X_query()` fonksiyonu içindeki boş `cursor.execute('')` satırına SQL sorgunuzu yazın.
- Diğer dosyaları değiştirmeyin (`tests/test_question.py` içindeki `USER_ID` satırı hariç).

## Testleri Çalıştırma

```bash
python watch.py
```

Bu komut dosya değişikliklerini izler ve her kaydettiğinizde testleri otomatik çalıştırır. **Skorunu Kaizu'ya da gönderir.**

Tek seferlik çalıştırmak için:
```bash
python tests/test_question.py
```

> ⚠️ **Skorun Kaizu'ya gitmesi için** testleri yukarıdaki iki komuttan biriyle çalıştır.
> `pytest` komutu ya da VS Code'un test butonu sadece testleri çalıştırır, **skoru göndermez.**
> Göndermeden önce `tests/test_question.py` dosyasının başındaki `USER_ID`'nin kendi ID'n olduğundan emin ol.

## Tablolar

### students
| Sütun | Tip |
|-------|-----|
| student_id | SERIAL (PK) |
| first_name | VARCHAR(50) |
| last_name | VARCHAR(50) |
| email | VARCHAR(100) |
| age | INT |

### courses
| Sütun | Tip |
|-------|-----|
| course_id | SERIAL (PK) |
| course_name | VARCHAR(100) |
| category | VARCHAR(50) |

### instructors
| Sütun | Tip |
|-------|-----|
| instructor_id | SERIAL (PK) |
| name | VARCHAR(100) |
| expertise | VARCHAR(100) |

### enrollments
| Sütun | Tip |
|-------|-----|
| enrollment_id | SERIAL (PK) |
| student_id | INT (FK -> students) |
| course_id | INT (FK -> courses) |
| enrollment_date | DATE |

### course_instructors
| Sütun | Tip |
|-------|-----|
| id | SERIAL (PK) |
| course_id | INT (FK -> courses) |
| instructor_id | INT (FK -> instructors) |

## Sorular

### Bölüm 1: WHERE Sorguları

1. **students** tablosundan yaşı **22'den büyük** öğrencileri listele. (Tüm sütunlar)

2. **courses** tablosundan kategorisi **'Veritabanı'** olan kursları getir. (Tüm sütunlar)

3. **students** tablosundan ismi **'A' harfi ile başlayan** öğrencileri bul. (Tüm sütunlar)

4. **courses** tablosundan kurs ismi içinde **'SQL' geçenleri** listele. (Tüm sütunlar)

5. **students** tablosundan yaşı **22 ile 24 arasında** (dahil) olan öğrencileri getir. (Tüm sütunlar)

### Bölüm 2: JOIN Sorguları

6. Kursa **kayıtlı olan** öğrencilerin isimlerini listele. (`first_name`, `last_name` — tekrar etmeyen)

7. **Veritabanı** kategorisindeki kurslara kayıtlı öğrenci sayısını bul. (`course_name`, `student_count` — `course_id`'ye göre sıralı)

8. Her kursun adını ve bu kursu veren **öğretmenin adını** getir. (`course_name`, `instructor_name` — `course_id`'ye göre sıralı)

9. Hiçbir kursa **kayıtlı olmayan** öğrencileri listele. (Tüm sütunlar)

10. Kurslara göre **ortalama öğrenci yaşı** nedir? (`course_name`, `avg_age`)

### Bölüm 3: İleri JOIN ve GROUP BY

11. Kursa kayıtlı her öğrencinin **toplam kayıt sayısını** listele. Aynı kursa ikinci kez kayıt da ayrı sayılır; hiç kaydı olmayan öğrenciler listede yer almaz. (`first_name`, `last_name`, `total_courses` — `student_id`'ye göre sıralı)

12. **Birden fazla** kurs veren öğretmenleri listele. (`instructor_name`, `total_courses`)

13. Kurslara göre kaç **farklı** öğrenci kayıtlı? Aynı öğrencinin aynı kursa tekrar kaydı bir kez sayılır. (`course_name`, `unique_students`)

14. Hem **'SQL Temelleri'** hem de **'İleri SQL'** kursuna kayıtlı öğrencileri bul. (`first_name`, `last_name`)

15. Kurs, öğretmen ve öğrenciyi birleştirerek kayıt tarihlerini listele. (`first_name`, `last_name`, `course_name`, `instructor_name`, `enrollment_date` — `enrollment_id`'ye göre sıralı)

---

## İpucu: Ayrı Schema Kullanmak

Localinizdeki PostgreSQL'de başka projelerin tablolarıyla karışmasın istiyorsanız (aynı tablo adları başka projelerde de var), bu projenin tablolarını ayrı bir schema'da tutabilirsiniz:

1. `data/question.py` dosyasının başındaki `schema = 'public'` satırını `schema = 'data2'` yapın.
2. Tabloları kurun (iki yoldan biri):
   - **Terminalden:** `python scripts/init_db.py` — `data2` schema'sını kendisi oluşturur ve tabloları oraya kurar.
   - **pgAdmin ile:** `scripts/setup.sql`'i Query Tool'da açın, en başına şu iki satırı ekleyip tamamını çalıştırın. Bu iki satırı dosyaya **kaydetmeyin** (kaydettiyseniz pushlamadan önce silin):

     ```sql
     CREATE SCHEMA IF NOT EXISTS data2;
     SET search_path TO data2;
     ```
3. Sorgularınızı **schema öneki olmadan** yazın (`data2.` yazmayın). Testler `connect_db()` ile bağlanır ve önce `data2` schema'sına bakar.

pgAdmin'de kendi sorgularınızı denerken Query Tool'un başında bir kez `SET search_path TO data2;` çalıştırın, sonra yine öneksiz yazın.

> Pushlarken `schema = 'data2'` satırını değiştirmenize gerek yok: GitHub'daki otomatik test (CI) `init_db.py` ile tabloları bu schema'da kurar ve testler aynı şekilde çalışır.
