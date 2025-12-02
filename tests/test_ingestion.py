# tests/test_ingestion.py
"""
meta:
  name: test_ingestion
  purpose: اختبار تحميل البيانات من raw إلى interim بنجاح
  depends_on: ["pandas"]
  inputs: ["data/raw/corpus_sample.csv"]
  outputs: ["data/interim/corpus.parquet"]
  healthcheck: "pytest tests/test_ingestion.py -q"
failures:
  - MissingRawFile: لم يتم العثور على الملف الخام
  - NoOutputFile: لم يتم إنشاء ملف المخرجات
"""

import os
import sys
import pytest
import pandas as pd

# أضف المجلد الأصلي (الجذر) إلى مسار بايثون للعثور على مجلد src
# هذا يضمن أن 'from src...' تعمل بشكل صحيح
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from src.ingestion.load_corpus import load_corpus

def test_ingestion_creates_interim_file(tmp_path):
    """
    يختبر ما إذا كانت دالة load_corpus تنشئ ملف Parquet بنجاح
    من ملف CSV مؤقت.
    """
    # الخطوة 1: إعداد ملف الإدخال المؤقت (التقليد)
    # يجب أن يحتوي على نفس الأعمدة التي يتوقعها كود المعالجة
    raw_file = tmp_path / "corpus_sample.csv"
    header = "verse_id,chapter,verse,text\n"
    row = "1,1,1,بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ\n"
    raw_file.write_text(header + row, encoding='utf-8')

    # الخطوة 2: تحديد مسار ملف المخرجات المؤقت
    interim_file = tmp_path / "corpus.parquet"

    # الخطوة 3: استدعاء الدالة التي نريد اختبارها (العقل المدبر)
    load_corpus(str(raw_file), str(interim_file))

    # الخطوة 4: التحقق من النتائج (Assertions)
    
    # 4.1: التأكد من أن ملف المخرجات قد تم إنشاؤه
    assert interim_file.exists(), "فشل الاختبار: ملف المخرجات (interim) لم يتم إنشاؤه."

    # 4.2: التأكد من أن الملف ليس فارغًا
    df = pd.read_parquet(interim_file)
    assert not df.empty, "فشل الاختبار: ملف المخرجات فارغ."

    # 4.3: التأكد من أن الأعمدة المطلوبة موجودة في ملف المخرجات
    # (هذا اختبار إضافي جيد للتأكد من أن البيانات لم تتلف)
    expected_columns = {'verse_id', 'chapter', 'verse', 'text'}
    assert expected_columns.issubset(df.columns), f"فشل الاختبار: الأعمدة المتوقعة غير موجودة في المخرجات."

