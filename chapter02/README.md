# الفصل الثاني: أساسيات لغة النمذجة الموحدة UML
## UML Fundamentals

البرامج مرتبة كما وردت في الكتاب، وكل برنامج يعتمد على ما قبله في الفصل نفسه. لتشغيل الفصل كاملاً:

Programs follow the book order and build on each other within the chapter. To run the whole chapter:

```bash
cd chapter02
python run_chapter.py
```

<a id="program-21"></a>
### البرنامج 2.1 / Program 2.1

**مثال: صنف مجموعة البيانات**

Code: [`program_2_1.puml`](program_2_1.puml)

```plantuml
class Dataset {
  + name : str
  + n_samples : int
  - features : ndarray
  - labels : ndarray
  + load(path : str) : void
  + split(test_size : float) : tuple
  + summary() : dict
}
@enduml
```

---

<a id="program-22"></a>
### البرنامج 2.2 / Program 2.2

**تحويل الصنف إلى Python خطوة خطوة**

Code: [`program_2_2.py`](program_2_2.py)

![Program 2.2 run](gifs/program_2_2.gif)

---

<a id="program-23"></a>
### البرنامج 2.3 / Program 2.3

**تحويل الصنف إلى Python خطوة خطوة**

Code: [`program_2_3.py`](program_2_3.py)

![Program 2.3 run](gifs/program_2_3.gif)

---

<a id="program-24"></a>
### البرنامج 2.4 / Program 2.4

**تحويل الصنف إلى Python خطوة خطوة**

Code: [`program_2_4.py`](program_2_4.py)

![Program 2.4 run](gifs/program_2_4.gif)

---

<a id="program-25"></a>
### البرنامج 2.5 / Program 2.5

**الوراثة في Python خطوة خطوة**

Code: [`program_2_5.py`](program_2_5.py)

![Program 2.5 run](gifs/program_2_5.gif)

---

<a id="program-26"></a>
### البرنامج 2.6 / Program 2.6

**الوراثة في Python خطوة خطوة**

Code: [`program_2_6.py`](program_2_6.py)

![Program 2.6 run](gifs/program_2_6.gif)

---

<a id="program-27"></a>
### البرنامج 2.7 / Program 2.7

**الوراثة في Python خطوة خطوة**

Code: [`program_2_7.py`](program_2_7.py)

![Program 2.7 run](gifs/program_2_7.gif)

---
