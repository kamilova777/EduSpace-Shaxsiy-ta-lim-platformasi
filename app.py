from flask import Flask, render_template, request, redirect, url_for
from pathlib import Path
from datetime import datetime
import json

app = Flask(__name__)
app.secret_key = "eduspace-demo-key-change-before-deployment"

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "progress.json"

COURSES = [
    {
        "id": "english", "title": "English Grammar", "category": "language",
        "level": "Boshlang‘ich", "duration": "6 ta dars", "icon": "文",
        "theme": "lavender",
        "description": "Ingliz tili grammatikasining asoslarini sodda va tushunarli tarzda o‘rganing.",
        "lessons": [
            {"title": "To be: am, is, are", "description": "To be fe’lining hozirgi zamondagi ishlatilishini o‘rganamiz.", "topics": ["I am, you are, he/she/it is", "Inkor va so‘roq gaplar", "Oddiy gaplar tuzish"]},
            {"title": "Personal pronouns", "description": "Kishilik olmoshlari bilan tanishamiz.", "topics": ["I, you, he, she, it", "We, they", "Olmoshlarni gapda qo‘llash"]},
            {"title": "Present Simple", "description": "Kundalik odatlar va takrorlanuvchi ishlar haqida gapirish.", "topics": ["V1 va V-s/es", "Do va does", "Inkor va so‘roq shakllari"]},
            {"title": "Possessive adjectives", "description": "Egalik sifatlarini to‘g‘ri ishlatishni o‘rganamiz.", "topics": ["My, your, his, her", "Our, their, its", "Misollar bilan mashq"]},
            {"title": "There is / There are", "description": "Biror joyda nimalar borligini ifodalash.", "topics": ["There is — birlik", "There are — ko‘plik", "Savol va inkor shakli"]},
            {"title": "Past Simple", "description": "O‘tgan zamondagi voqealarni ifodalash.", "topics": ["Regular va irregular verbs", "Did / didn’t", "O‘tgan zamon gaplari"]}
        ]
    },
    {
        "id": "python", "title": "Python asoslari", "category": "technology",
        "level": "Boshlang‘ich", "duration": "6 ta dars", "icon": "⌘",
        "theme": "mint-bg",
        "description": "Python dasturlash tiliga kirish va dastlabki amaliy ko‘nikmalar.",
        "lessons": [
            {"title": "Python bilan tanishuv", "description": "Python nima va dastur qanday ishga tushiriladi?", "topics": ["Python haqida", "IDE va kod muharriri", "Birinchi print()"]},
            {"title": "O‘zgaruvchilar va turlar", "description": "Ma’lumotlarni o‘zgaruvchilarda saqlash.", "topics": ["int, float, str, bool", "O‘zgaruvchi nomlash", "type() funksiyasi"]},
            {"title": "Shart operatorlari", "description": "Dasturda qaror qabul qilish.", "topics": ["if va else", "elif", "Taqqoslash operatorlari"]},
            {"title": "Sikllar", "description": "Takrorlanuvchi amallarni bajarish.", "topics": ["for va range()", "while", "break va continue"]},
            {"title": "Ro‘yxatlar", "description": "Bir nechta qiymatlarni bitta ro‘yxatda saqlash.", "topics": ["list yaratish", "append() va remove()", "Indekslar"]},
            {"title": "Funksiyalar", "description": "Kodni qayta ishlatish uchun funksiyalar yaratish.", "topics": ["def kalit so‘zi", "Parametr va argument", "return"]}
        ]
    },
    {
        "id": "study", "title": "Samarali o‘qish", "category": "language",
        "level": "Barcha darajalar", "duration": "6 ta dars", "icon": "✧",
        "theme": "peach-bg",
        "description": "Vaqtni rejalashtirish, maqsad qo‘yish va samarali o‘rganish usullari.",
        "lessons": [
            {"title": "Maqsad qo‘yish", "description": "Aniq va erishish mumkin bo‘lgan maqsadlar tuzish.", "topics": ["Katta va kichik maqsadlar", "SMART usuli", "Natijani kuzatish"]},
            {"title": "Kunlik reja", "description": "Vazifalarni kun davomida to‘g‘ri taqsimlash.", "topics": ["Ustuvor vazifalar", "Vaqt bloklari", "Moslashuvchan reja"]},
            {"title": "Diqqatni jamlash", "description": "O‘qish vaqtida diqqatni boshqarish.", "topics": ["Chalg‘ituvchilarni kamaytirish", "Tanaffus qilish", "Bir vazifaga e’tibor"]},
            {"title": "Konspekt yozish", "description": "Muhim ma’lumotlarni tartibli yozib borish.", "topics": ["Kalit so‘zlar", "Qisqa qaydlar", "Takrorlash uchun konspekt"]},
            {"title": "Takrorlash usullari", "description": "O‘rgangan ma’lumotni uzoqroq eslab qolish.", "topics": ["Oraliqli takrorlash", "O‘zini sinash", "Faol eslash"]},
            {"title": "O‘z natijangni baholash", "description": "O‘rganish jarayonini tahlil qilish.", "topics": ["Nimalarni bildim?", "Qiyin bo‘lgan joylar", "Keyingi qadam"]}
        ]
    }
]

QUIZ = [
    {"question": "Ingliz tilida “Men o‘quvchiman” gapining to‘g‘ri tarjimasi qaysi?", "options": ["I is a student.", "I am a student.", "I are a student.", "I be a student."], "answer": 1, "explanation": "I olmoshi bilan am ishlatiladi."},
    {"question": "Python’da ekranga ma’lumot chiqarish uchun qaysi funksiya ishlatiladi?", "options": ["input()", "write()", "print()", "show()"], "answer": 2, "explanation": "print() qiymatni ekranga chiqaradi."},
    {"question": "Present Simple’da he bilan qaysi shakl ishlatiladi?", "options": ["He play", "He plays", "He playing", "He played"], "answer": 1, "explanation": "He/she/it bilan fe’lga odatda -s yoki -es qo‘shiladi."},
    {"question": "Python’da ro‘yxat (list) qaysi qavs bilan yoziladi?", "options": ["{}", "()", "[]", "<>"], "answer": 2, "explanation": "Python list ma’lumotlari kvadrat qavsda yoziladi: []."},
    {"question": "Samarali rejalashtirishda eng muhim qadamlardan biri qaysi?", "options": ["Barcha ishni keyinga qoldirish", "Ustuvor vazifalarni belgilash", "Tanaffussiz ishlash", "Rejasiz boshlash"], "answer": 1, "explanation": "Ustuvor vazifalarni belgilash vaqtni to‘g‘ri taqsimlashga yordam beradi."}
]

def empty_progress():
    return {"completed": {}, "minutes": 0, "quiz_scores": []}

def load_progress():
    try:
        if DATA_FILE.exists():
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        pass
    return empty_progress()

def save_progress(progress):
    DATA_FILE.parent.mkdir(exist_ok=True)
    DATA_FILE.write_text(json.dumps(progress, ensure_ascii=False, indent=2), encoding="utf-8")

def course_by_id(course_id):
    return next((course for course in COURSES if course["id"] == course_id), None)

def completed_count(progress, course_id):
    return len(progress["completed"].get(course_id, []))

def course_percent(progress, course):
    return round(completed_count(progress, course["id"]) / len(course["lessons"]) * 100)

def get_stats(progress):
    total_done = sum(completed_count(progress, c["id"]) for c in COURSES)
    total_lessons = sum(len(c["lessons"]) for c in COURSES)
    scores = progress.get("quiz_scores", [])
    average = round(sum(scores) / len(scores)) if scores else 0
    return {
        "courses": len(COURSES), "lessons": total_done,
        "minutes": progress.get("minutes", 0), "score": average,
        "overall": round(total_done / total_lessons * 100) if total_lessons else 0
    }

@app.route("/")
def index():
    progress = load_progress()
    stats = get_stats(progress)
    return render_template("index.html", courses=COURSES, progress=progress,
                           stats=stats, quiz=QUIZ, page="overview",
                           now_label=datetime.now().strftime("%d.%m.%Y"))

@app.route("/courses")
def courses_page():
    progress = load_progress()
    category = request.args.get("category", "all")
    search = request.args.get("q", "").strip().lower()
    filtered = [c for c in COURSES
                if (category == "all" or c["category"] == category)
                and (search in c["title"].lower() or search in c["description"].lower())]
    return render_template("courses.html", courses=filtered, all_courses=COURSES,
                           progress=load_progress(), page="courses",
                           category=category, search=request.args.get("q", ""))

@app.route("/lesson/<course_id>/<int:lesson_index>")
def lesson_page(course_id, lesson_index):
    course = course_by_id(course_id)
    if not course or not 0 <= lesson_index < len(course["lessons"]):
        return redirect(url_for("courses_page"))
    progress = load_progress()
    done = lesson_index in progress["completed"].get(course_id, [])
    return render_template("lesson.html", course=course, lesson=course["lessons"][lesson_index],
                           lesson_index=lesson_index, done=done, page="courses")

@app.post("/complete/<course_id>/<int:lesson_index>")
def complete_lesson(course_id, lesson_index):
    course = course_by_id(course_id)
    if not course or not 0 <= lesson_index < len(course["lessons"]):
        return redirect(url_for("courses_page"))
    progress = load_progress()
    completed = progress["completed"].setdefault(course_id, [])
    if lesson_index not in completed:
        completed.append(lesson_index)
        progress["minutes"] = progress.get("minutes", 0) + 12
        save_progress(progress)
    next_index = next((i for i in range(lesson_index + 1, len(course["lessons"])) if i not in completed), None)
    if next_index is not None:
        return redirect(url_for("lesson_page", course_id=course_id, lesson_index=next_index))
    return redirect(url_for("courses_page", completed="1"))

@app.route("/practice", methods=["GET", "POST"])
def practice_page():
    progress = load_progress()
    result = None
    if request.method == "POST":
        answers = []
        for i in range(len(QUIZ)):
            try:
                answers.append(int(request.form.get(f"q{i}", "-1")))
            except ValueError:
                answers.append(-1)
        correct = sum(1 for i, answer in enumerate(answers) if answer == QUIZ[i]["answer"])
        score = round(correct / len(QUIZ) * 100)
        progress.setdefault("quiz_scores", []).append(score)
        save_progress(progress)
        result = {"score": score, "correct": correct, "total": len(QUIZ)}
    return render_template("practice.html", quiz=QUIZ, result=result, page="practice")

@app.route("/progress")
def progress_page():
    progress = load_progress()
    return render_template("progress.html", courses=COURSES, progress=progress,
                           stats=get_stats(progress), page="progress")

@app.route("/reset", methods=["POST"])
def reset_progress():
    save_progress(empty_progress())
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
