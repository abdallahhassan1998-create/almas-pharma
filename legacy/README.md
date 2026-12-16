# legacy — الشيفرة القديمة (غير منشورة)

`server.py`: خادم Python القديم (لوحة الإدارة + `/api/inquiry` + `/api/catalog`).
لم يُحذف، لكنه خارج مسار النشر: Vercel ينشر مجلد `site` فقط (`outputDirectory: "site"`).
البديل الحالي: Decap CMS لإدارة المحتوى + Formspree للنماذج + `site/data/*.json` للبيانات.

للتشغيل محليًا كخادم قديم فقط:

```
python legacy\server.py
```
