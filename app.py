from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# إعداد مسارات قاعدة البيانات لتتوافق مع بيئة Render السحابية
basedir = os.path.abspath(os.path.dirname(__file__))
instance_path = os.path.join(basedir, 'instance')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(instance_path, 'cafe.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# تعريف هيكل البيانات للمشروبات (موديل فخم)
class Drink(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200))
    price = db.Column(db.String(20), nullable=False)
    category = db.Column(db.String(50))
    image_url = db.Column(db.String(500))

# إنشاء قاعدة البيانات وإضافة المنيو الجزائري الفخم تلقائياً
with app.app_context():
    if not os.path.exists(instance_path):
        os.makedirs(instance_path)
    
    db.create_all()
    
    if not Drink.query.first():
        royal_menu = [
            Drink(name="إسبريسو دوبل", description="قهوة مركزة من أجود الحبوب المختارة بعناية.", price="180", category="قهوة", image_url="https://images.unsplash.com/photo-1510707577719-ae7c14805e3a?q=80&w=800"),
            Drink(name="كابتشينو كراميل", description="مزيج ناعم من الحليب الرغوي مع لمسة كراميل ذهبية.", price="320", category="قهوة", image_url="https://images.unsplash.com/photo-1517706732042-68c1395c9262?q=80&w=800"),
            Drink(name="لاتيه ميكياتو", description="طبقات فنية من الحليب الكريمي والقهوة الغنية.", price="350", category="قهوة", image_url="https://images.unsplash.com/photo-1599814213794-4d875a6c389f?q=80&w=800"),
            Drink(name="شاي بالنعناع منعش", description="شاي أخضر بالطريقة الجزائرية التقليدية مع النعناع الطازج.", price="120", category="مشروبات", image_url="https://images.unsplash.com/photo-1576092762791-dd9e2220abd1?q=80&w=800"),
            Drink(name="شوكولاتة ساخنة", description="شوكولاتة ذائبة غنية مغطاة بطبقة من الكريمة المخفوقة.", price="380", category="مشروبات", image_url="https://images.unsplash.com/photo-1544787219-7f4197b5eac6?q=80&w=800")
        ]
        db.session.bulk_save_objects(royal_menu)
        db.session.commit()

@app.route('/')
def index():
    # جلب جميع المشروبات لعرضها في القالب
    all_drinks = Drink.query.all()
    return render_template('index.html', drinks=all_drinks)

if __name__ == '__main__':
    # الحصول على المنفذ المخصص من نظام Render
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)

