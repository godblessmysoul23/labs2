from flask import Flask, render_template
from flask_restx import Api, Resource, fields

app = Flask(__name__)
app.json.ensure_ascii = False  # Чтобы русский язык отображался корректно

# Маршрут для отображения красивого HTML-интерфейса
@app.route('/')
def index():
    return render_template('index.html')

# Инициализация API и Swagger-документации
api = Api(
    app, 
    version='1.0', 
    title='API Веб-сервиса "Выставки"',
    description='Лабораторная работа №2.',
    doc='/swagger/'  # Документация останется доступна по этому адресу
)

# --- Всё остальное API остаётся прежним ---
ns = api.namespace('exhibitions', description='Операции с выставками')

exhibition_model = api.model('Exhibition', {
    'id': fields.Integer(readOnly=True),
    'title': fields.String(required=True),
    'theme': fields.String(required=True),
    'city': fields.String(required=True),
    'duration_days': fields.Integer(required=True)
})

exhibitions_db = [
    {'id': 1, 'title': 'Экспо-2026', 'theme': 'Инновации и ИИ', 'city': 'Томск', 'duration_days': 5},
    {'id': 2, 'title': 'Арт-Пространство', 'theme': 'Современное искусство', 'city': 'Москва', 'duration_days': 14}
]

@ns.route('/')
class ExhibitionList(Resource):
    @ns.marshal_list_with(exhibition_model)
    def get(self):
        return exhibitions_db

    @ns.expect(exhibition_model)
    @ns.marshal_with(exhibition_model, code=201)
    def post(self):
        new_id = max(item['id'] for item in exhibitions_db) + 1 if exhibitions_db else 1
        data = api.payload
        new_exhibition = {
            'id': new_id,
            'title': data['title'],
            'theme': data['theme'],
            'city': data['city'],
            'duration_days': int(data['duration_days'])
        }
        exhibitions_db.append(new_exhibition)
        return new_exhibition, 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)