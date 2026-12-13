from flask import Flask, render_template

app = Flask(__name__)

PRODUCTS = [
    {
        "id": 1,
        "name": "اشتراک ویژه",
        "description": "دسترسی به امکانات بیشتر برای مدت مشخص",
        "price": "۱۵۰٬۰۰۰",
        "category": "اشتراک‌ها",
        "label": "محبوب",
    },
    {
        "id": 2,
        "name": "محصول دیجیتال شماره ۲",
        "description": "یک محصول مجازی با تحویل آنلاین",
        "price": "۹۰٬۰۰۰",
        "category": "محصولات دیجیتال",
        "label": "جدید",
    },
    {
        "id": 3,
        "name": "سرویس آنلاین",
        "description": "سرویس کاربردی با فعال‌سازی پس از سفارش",
        "price": "۲۲۰٬۰۰۰",
        "category": "سرویس‌ها",
        "label": "",
    },
]


@app.route("/")
def home():
    return render_template("index.html", products=PRODUCTS)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
