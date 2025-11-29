"""from src.ingestion.load_corpus import load_corpus

df = load_corpus("data/raw/corpus_sample.csv")

تحميل البيانات الخام من CSV وتصديرها بصيغة موحدة لمرحلة التصفية.
"""

import pandas as pd
from pathlib import Path

def load_corpus(input_path: str, output_path: str) -> None:
    """
    تحميل ملف CSV خام، والتحقق من وجود الأعمدة المطلوبة،
    ثم حفظه بصيغة Parquet في مجلد interim.
    
    Args:
        input_path (str): مسار ملف CSV الخام (مثل: data/raw/corpus_sample.csv)
        output_path (str): مسار الحفظ (مثل: data/interim/corpus.parquet)
    """
    # تأكد أن المجلدات موجودة
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    
    # اقرأ البيانات
    df = pd.read_csv(input_path, encoding='utf-8')
    
    # تحقق من وجود الأعمدة المطلوبة (حسب المخطط)
    required_columns = {'verse_id', 'text', 'chapter', 'verse'}
    if not required_columns.issubset(df.columns):
        missing = required_columns - set(df.columns)
        raise ValueError(f"الأعمدة الناقصة في البيانات: {missing}")
    
    # احفظ بصيغة Parquet (أفضل لمعالجة البيانات)
    df.to_parquet(output_path, index=False)
    print(f"✅ تم تحميل {len(df)} سجل وحفظها في: {output_path}")


if __name__ == "__main__":
    # مسار التشغيل التجريبي
    load_corpus(
        input_path="data/raw/corpus_sample.csv",
        output_path="data/interim/corpus.parquet"
    )
    