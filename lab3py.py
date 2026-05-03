from flask import Flask, request, render_template_string
import re

app = Flask(__name__)

# хтмл
HTML_FORM = '''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Опросник</title>
</head>
<body>
    <form action="/submit" method="post">
        <label for="name">Как вас зовут?</label><br>
        <input type="text" id="name" name="name" required><br><br>

        <label for="age">Сколько лет?</label><br>
        <input type="number" id="age" name="age" required><br><br>

        <label for="school">Где учитесь?</label><br>
        <input type="text" id="school" name="school" required><br><br>

        <label>Как настроение?</label><br>
        <input type="radio" id="great" name="mood" value="прекрасное" required>
        <label for="great">Прекрасное</label><br>
        <input type="radio" id="good" name="mood" value="хорошее">
        <label for="good">Хорошее</label><br>
        <input type="radio" id="normal" name="mood" value="нормальное">
        <label for="normal">Нормальное</label><br>
        <input type="radio" id="bad" name="mood" value="плохое">
        <label for="bad">Плохое</label><br><br>

        <button type="submit">Отправить</button>
    </form>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_FORM)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    age = request.form.get('age')
    school = request.form.get('school')
    mood = request.form.get('mood')
    
    #запись в файл
    with open('responses.txt', 'a', encoding='utf-8') as file:
        file.write(f"Имя: {name} | Возраст: {age} | Учебное заведение: {school} | Настроение: {mood}\n")
    
    #после отправки
    return "Данные сохранены! <a href='/'>Вернуться</a>"

if __name__ == '__main__':
    app.run(debug=True)