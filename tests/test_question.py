import datetime
from decimal import Decimal
import pytest
import requests
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from data.question import (
    question_1_query,
    question_2_query,
    question_3_query,
    question_4_query,
    question_5_query,
    question_6_query,
    question_7_query,
    question_8_query,
    question_9_query,
    question_10_query,
    question_11_query,
    question_12_query,
    question_13_query,
    question_14_query,
    question_15_query,
)


# ─────────────────────────────────────────────
# Kaizu ID'n — Profile → Settings → User ID
# Skorunun Kaizu'ya gitmesi için 0 yerine kendi ID'ni yaz.
# ─────────────────────────────────────────────
USER_ID = 0  # ← BURAYI DEĞİŞTİR


# ─────────────────────────────────────────────
# Kurulum kontrolü (skoru etkilemez, sadece uyarır):
# setup.sql yarım ya da birden fazla kez çalıştırılırsa tablolardaki satır
# sayısı değişir ve testler anlamsız hatalar verir.
# ─────────────────────────────────────────────
BEKLENEN_SATIR = {"students": 6, "courses": 5, "instructors": 3, "enrollments": 9, "course_instructors": 5}


def veri_kontrolu():
    from data.question import connect_db
    try:
        conn = connect_db()
        cur = conn.cursor()
        cur.execute(
            """SELECT table_schema FROM information_schema.tables
               WHERE table_type = 'BASE TABLE' AND table_name = ANY(%s)
               GROUP BY table_schema HAVING COUNT(DISTINCT table_name) = %s""",
            (list(BEKLENEN_SATIR), len(BEKLENEN_SATIR)),
        )
        semalar = [r[0] for r in cur.fetchall()]
        durum = {}
        for sema in semalar:
            sayilar = {}
            for tablo in BEKLENEN_SATIR:
                cur.execute(f'SELECT COUNT(*) FROM "{sema}"."{tablo}"')
                sayilar[tablo] = cur.fetchone()[0]
            if sayilar == BEKLENEN_SATIR:
                conn.close()
                return None
            durum[sema] = sayilar
        conn.close()
    except Exception as e:
        return f"\n⚠️  Veritabanına bağlanılamadı: {e}\n   data/question.py içindeki connect_db() bilgilerini (şifreni) kontrol et."
    if not durum:
        return "\n⚠️  Proje tabloları veritabanında bulunamadı. Önce scripts/setup.sql dosyasının tamamını çalıştır."
    satirlar = ["", "⚠️  Tablolardaki satır sayısı beklenenden farklı:"]
    for sema, sayilar in durum.items():
        farklar = [f"{t} {s} (olması gereken {BEKLENEN_SATIR[t]})" for t, s in sayilar.items() if s != BEKLENEN_SATIR[t]]
        satirlar.append(f"   [{sema}] " + ", ".join(farklar))
    satirlar.append("   Kurulum birden fazla kez ya da yarım çalıştırılmış olabilir.")
    satirlar.append("   scripts/setup.sql dosyasının TAMAMINI yeniden çalıştır (tabloları silip baştan kurar), sonra testleri tekrar çalıştır.")
    return "\n".join(satirlar)


def run_common_test(expected_data, tested_func):
    # Soru sıralama istiyorsa: satırlar birebir ve aynı sırada olmalı
    result = tested_func()
    assert result == expected_data


def run_unordered_test(expected_data, tested_func):
    # Soru sıralama istemiyorsa: sıra serbest, ama satırlar (tekrarlar dahil) ve kolonlar birebir aynı olmalı
    result = tested_func()
    assert sorted(result) == sorted(expected_data)


# Q1: Yaşı 22'den büyük öğrencileri listele (tüm kolonlar)
def test_question_1_query():
    expected = [
        (2, 'Ayşe', 'Demir', 'ayse@example.com', 23),
        (4, 'Zeynep', 'Aydın', 'zeynep@example.com', 24),
        (6, 'Selin Ada', 'Koç', 'selin@example.com', 27),
    ]
    run_unordered_test(expected, question_1_query)


# Q2: Kurs kategorisi 'Veritabanı' olanları getir (tüm kolonlar)
def test_question_2_query():
    expected = [
        (1, 'SQL Temelleri', 'Veritabanı'),
        (2, 'İleri SQL', 'Veritabanı'),
    ]
    run_unordered_test(expected, question_2_query)


# Q3: İsmi 'A' harfi ile başlayan öğrencileri bul (tüm kolonlar)
def test_question_3_query():
    expected = [
        (1, 'Ahmet', 'Yılmaz', 'ahmet@example.com', 21),
        (2, 'Ayşe', 'Demir', 'ayse@example.com', 23),
    ]
    run_unordered_test(expected, question_3_query)


# Q4: Kurs ismi içinde 'SQL' geçenleri listele (tüm kolonlar)
def test_question_4_query():
    expected = [
        (1, 'SQL Temelleri', 'Veritabanı'),
        (2, 'İleri SQL', 'Veritabanı'),
        (5, 'Python ile SQL', 'Programlama'),
    ]
    run_unordered_test(expected, question_4_query)


# Q5: Yaşı 22 ile 24 arasında olan öğrencileri getir (tüm kolonlar)
def test_question_5_query():
    expected = [
        (2, 'Ayşe', 'Demir', 'ayse@example.com', 23),
        (3, 'Mehmet', 'Kaya', 'mehmet@example.com', 22),
        (4, 'Zeynep', 'Aydın', 'zeynep@example.com', 24),
    ]
    run_unordered_test(expected, question_5_query)


# Q6: Kursa kayıtlı olan öğrencilerin isimlerini listele (first_name, last_name — tekrar etmeyen)
def test_question_6_query():
    expected = [
        ('Ahmet', 'Yılmaz'),
        ('Ayşe', 'Demir'),
        ('Mehmet', 'Kaya'),
        ('Zeynep', 'Aydın'),
    ]
    run_unordered_test(expected, question_6_query)


# Q7: Veritabanı kategorisindeki kurslara kayıtlı öğrenci sayısını bul (course_name, student_count — course_id sıralı)
def test_question_7_query():
    expected = [
        ('SQL Temelleri', 3),
        ('İleri SQL', 2),
    ]
    run_common_test(expected, question_7_query)


# Q8: Her kursun adını ve bu kursu veren öğretmenin adını getir (course_name, instructor_name — course_id sıralı)
def test_question_8_query():
    expected = [
        ('SQL Temelleri', 'Ali Hoca'),
        ('İleri SQL', 'Ali Hoca'),
        ('JavaScript 101', 'Elif Hoca'),
        ('Python Giriş', 'Murat Hoca'),
        ('Python ile SQL', 'Murat Hoca'),
    ]
    run_common_test(expected, question_8_query)


# Q9: Kayıtlı olmayan öğrencileri listele (tüm kolonlar)
def test_question_9_query():
    expected = [
        (5, 'Can', 'Öztürk', 'can@example.com', 20),
        (6, 'Selin Ada', 'Koç', 'selin@example.com', 27),
    ]
    run_unordered_test(expected, question_9_query)


# Q10: Kurslara göre ortalama öğrenci yaşı (course_name, avg_age)
# Not: 'İleri SQL' alfabetik sırada veritabanının dil ayarına (collation) göre başa ya da sona düşebildiği
# için burada sıra kontrol edilmiyor; değerler ve satır sayısı birebir kontrol ediliyor.
def test_question_10_query():
    expected = [
        ('SQL Temelleri', Decimal('22')),
        ('İleri SQL', Decimal('22.5')),
        ('JavaScript 101', Decimal('22')),
        ('Python Giriş', Decimal('24')),
        ('Python ile SQL', Decimal('23')),
    ]
    run_unordered_test(expected, question_10_query)


# Q11: Öğrenci başına toplam kayıt sayısı (first_name, last_name, total_courses — student_id sıralı)
def test_question_11_query():
    expected = [
        ('Ahmet', 'Yılmaz', 2),
        ('Ayşe', 'Demir', 2),
        ('Mehmet', 'Kaya', 3),
        ('Zeynep', 'Aydın', 2),
    ]
    run_common_test(expected, question_11_query)


# Q12: Birden fazla kurs veren öğretmenler (instructor_name, total_courses)
def test_question_12_query():
    expected = [
        ('Ali Hoca', 2),
        ('Murat Hoca', 2),
    ]
    run_unordered_test(expected, question_12_query)


# Q13: Kurslara göre kaç farklı öğrenci kayıtlı (course_name, unique_students)
# Not: Q10'daki gibi alfabetik sıra kontrol edilmiyor (collation farkı).
def test_question_13_query():
    expected = [
        ('SQL Temelleri', 3),
        ('İleri SQL', 2),
        ('JavaScript 101', 1),
        ('Python Giriş', 1),
        ('Python ile SQL', 1),
    ]
    run_unordered_test(expected, question_13_query)


# Q14: Hem 'SQL Temelleri' hem 'İleri SQL' kursuna kayıtlı öğrenciler (first_name, last_name)
def test_question_14_query():
    expected = [
        ('Ahmet', 'Yılmaz'),
    ]
    run_unordered_test(expected, question_14_query)


# Q15: Kurs, öğretmen, öğrenci ve kayıt tarihlerini birleştir (enrollment_id sıralı)
def test_question_15_query():
    expected = [
        ('Ahmet', 'Yılmaz', 'SQL Temelleri', 'Ali Hoca', datetime.date(2023, 10, 1)),
        ('Ahmet', 'Yılmaz', 'İleri SQL', 'Ali Hoca', datetime.date(2023, 11, 15)),
        ('Ayşe', 'Demir', 'SQL Temelleri', 'Ali Hoca', datetime.date(2023, 10, 1)),
        ('Mehmet', 'Kaya', 'JavaScript 101', 'Elif Hoca', datetime.date(2023, 9, 20)),
        ('Zeynep', 'Aydın', 'Python Giriş', 'Murat Hoca', datetime.date(2023, 8, 15)),
        ('Mehmet', 'Kaya', 'JavaScript 101', 'Elif Hoca', datetime.date(2024, 2, 10)),
        ('Ayşe', 'Demir', 'Python ile SQL', 'Murat Hoca', datetime.date(2023, 12, 1)),
        ('Zeynep', 'Aydın', 'İleri SQL', 'Ali Hoca', datetime.date(2023, 12, 5)),
        ('Mehmet', 'Kaya', 'SQL Temelleri', 'Ali Hoca', datetime.date(2024, 1, 15)),
    ]
    run_common_test(expected, question_15_query)


def send_post_request(url: str, data: dict, headers: dict = None):
    try:
        response = requests.post(url, json=data, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err} - Status Code: {response.status_code}")
    except Exception as err:
        print(f"Other error occurred: {err}")


class ResultCollector:
    def __init__(self):
        self.passed = 0
        self.failed = 0

    def pytest_runtest_logreport(self, report):
        if report.when == "call":
            if report.passed:
                self.passed += 1
            elif report.failed:
                self.failed += 1


def run_tests():
    collector = ResultCollector()
    pytest.main(["tests"], plugins=[collector])
    uyari = veri_kontrolu()
    if uyari:
        print(uyari)
    total = collector.passed + collector.failed
    print(f"\nToplam Başarılı: {collector.passed}")
    print(f"Toplam Başarısız: {collector.failed}")

    if total == 0:
        print("Hiç test çalıştırılmadı.")
        return

    user_score = round((collector.passed / total) * 100, 2)
    print(f"Skor: {user_score}")

    if USER_ID == 0:
        print("\n⚠️  USER_ID=0 — tests/test_question.py dosyasının başına kendi Kaizu ID'ni yazmadın, skor gönderilmeyecek.")
        return

    url = "https://kaizu-api-8cd10af40cb3.herokuapp.com/projectLog"
    payload = {
        "user_id": USER_ID,
        "project_id": 35,
        "user_score": user_score,
        "is_auto": False
    }
    headers = {"Content-Type": "application/json"}
    send_post_request(url, payload, headers)


if __name__ == "__main__":
    run_tests()
