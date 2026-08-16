# ব্যাকগ্রাউন্ড রিমুভার — ব্যবহার করার নিয়ম

তিনটি ভাবে ছবির ব্যাকগ্রাউন্ড সরানো যায়: **CLI**, **Web App**, **Desktop App**।

---

## ১. প্রথমে যা করতে হবে (Setup)

টার্মিনাল খুলুন এবং নিচের কমান্ডটি চালান:

```bash
pip install -r requirements.txt
```

এটি সব প্রয়োজনীয় প্যাকেজ ইনস্টল করবে (rembg, flask, Pillow ইত্যাদি)।

> **প্রথমবার:** rembg একটি 176 MB এর AI মডেল ডাউনলোড করবে। এটি শুধু প্রথমবার লাগে, সময় লাগতে পারে ১-২ মিনিট।

---

## ২. CLI মোড (কমান্ড লাইন)

ছবির ব্যাকগ্রাউন্ড সরানোর দ্রুততম উপায়।

### সাধারণ ব্যবহার

```bash
python run.py cli cat.jpg
```

`cat.jpg` থেকে ব্যাকগ্রাউন্ড সরিয়ে `cat_nobg.png` সেভ করবে।

### উদাহরণ

```bash
# ডিফল্ট আউটপুট
python run.py cli photo.jpg

# নিজের নামে আউটপুট
python run.py cli photo.jpg -o result.png

# ব্যাকগ্রাউন্ড লাল করবে
python run.py cli photo.jpg --bgcolor 255,0,0,255
```

### আমি যেভাবে চালালাম

```bash
# ১. টেস্ট ইমেজ তৈরি করলাম
python -c "from PIL import Image, ImageDraw; img=Image.new('RGB',(300,300),(100,150,200)); d=ImageDraw.Draw(img); d.ellipse([50,50,250,250],fill=(255,100,50)); d.rectangle([120,120,180,180],fill=(50,200,100)); img.save('test_cat.png')"

# ২. ব্যাকগ্রাউন্ড সরালাম
python run.py cli test_cat.png -o test_cat_nobg.png

# ৩. আউটপুট চেক করলাম (RGBA, ব্যাকগ্রাউন্ড সরানো হয়েছে)
```

---

## ৩. ওয়েব অ্যাপ (ব্রাউজার)

ড্র্যাগ-এন্ড-ড্রপ দিয়ে সহজেই ব্যবহার করার জন্য।

### চালানোর নিয়ম

```bash
python run.py web
```

তারপর ব্রাউজারে খুলুন: **http://127.0.0.1:5000**

### ব্যবহার

1. ওয়েবসাইট খুলুন
2. ছবি টেনে আনার জায়গায় ফেলুন (Drag & Drop) অথবা ক্লিক করে ছবি সিলেক্ট করুন
3. **Remove Background** বাটনে ক্লিক করুন
4. রেজাল্ট আসলে **Download** বাটনে ক্লিক করে সেভ করুন

### নিজের নেটওয়ার্কে শেয়ার করা

```bash
python run.py web --host=0.0.0.0
```

তারপর আপনার IP দিয়ে অন্য ডিভাইস থেকে অ্যাক্সেস করুন: `http://YOUR_IP:5000`

---

## ৪. ডেস্কটপ অ্যাপ (GUI)

ব্রাউজার ছাড়া সরাসরি ব্যবহার করার জন্য।

### চালানোর নিয়ম

```bash
python run.py desktop
```

### ব্যবহার

1. **Select Image** বাটনে ক্লিক করে ছবি নির্বাচন করুন
2. **Remove Background** বাটনে ক্লিক করুন
3. রেজাল্ট আসলে **Save Result** বাটনে ক্লিক করে সেভ করুন

---

## ৫. সাধারণ সমস্যা ও সমাধান

| সমস্যা | সমাধান |
|--------|--------|
| `ModuleNotFoundError: No module named 'flask'` | `pip install -r requirements.txt` চালান |
| মডেল ডাউনলোড হয় না | ইন্টারনেট চেক করুন, আবার চালান |
| Desktop এ error দেখায় | উপরের কমান্ড দিয়ে আবার চালান |
| `_temp_output.png` নিয়ে error | ফাইলটা বন্ধ আছে কিনা চেক করুন, আবার চালান |
| `--alpha-matting` দিলে মেমরি কম | `--alpha-matting` ছাড়া চালান |

---

## ৬. দ্রুত রেফারেন্স

| মোড | কমান্ড |
|------|--------|
| CLI | `python run.py cli input.jpg` |
| Web | `python run.py web` |
| Desktop | `python run.py desktop` |
| Help | `python run.py --help` |
