from flask import Flask, render_template

# Создаем экземпляр Flask
app = Flask(__name__)

# Определяем маршрут для главной страницы
@app.route('/')
def index():
    # Возвращаем шаблон index.html
    # В словарь можно добавить данные, которые будут использоваться в шаблоне
    context = {
        'server_name': '🌟 Велком ту Кибер Чай 🌟',
        'welcome_message': 'Добро пожаловать! Чтоб начать играть на нашем сервере, тебе необходимо скачать майнкрафт от 1.16.5. Приятной игры!',
        'dynmap': 'http://5ny0.l.time4vps.cloud:8123/',
        'ip_address': '5ny0.l.time4vps.cloud',
    }
    return render_template('index.html', **context)

# Запускаем приложение
if __name__ == '__main__':
    # В режиме отладки (debug=True) сервер автоматически перезапускается при изменениях кода
    # host='0.0.0.0' делает сайт доступным извне, если ты размещаешь его на хостинге
    app.run(debug=True, host='0.0.0.0', port=5000)