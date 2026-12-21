import math

from flask import Flask, render_template, request, send_from_directory

app = Flask(__name__)

# Resultados do formulário
@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        # obtendo a imagem selecionada
        selected_image = request.form.get('image-selector')

        textTop = request.form.get('textTop')
        textBottom = request.form.get('textBottom')
        selected_color = request.form.get('color-selector')
        if selected_color not in {'white', 'black', 'yellow', 'blue'}:
            selected_color = 'white'

        textTop_y = request.form.get('textTop_y', default=20, type=float)
        textBottom_y = request.form.get('textBottom_y', default=20, type=float)
        if not math.isfinite(textTop_y):
            textTop_y = 20
        if not math.isfinite(textBottom_y):
            textBottom_y = 20
        textTop_y = min(max(textTop_y, 0), 100)
        textBottom_y = min(max(textBottom_y, 0), 100)

        return render_template('index.html', 
                               # exibindo a imagem selecionada
                               selected_image=selected_image, 

                               # Tarefa #2. exibindo o texto
                                textTop=textTop,
                                textBottom=textBottom,
                               # Tarefa #3. exibindo a cor 
                                selected_color=selected_color,
                               
                               # Tarefa #3. exibindo o posicionamento do texto
                                textTop_y=textTop_y,
                                textBottom_y=textBottom_y
                               )
    else:
        # exibindo a primeira imagem por padrão
        return render_template('index.html',
                               selected_image='logo.png',
                               selected_color=(request.form.get('color-selector')
                                               if request.form.get('color-selector') in {'white', 'black', 'yellow', 'blue'}
                                               else 'white'),
                                textTop_y=20,#isso é impossível!!!
                                textBottom_y=20#isso também é impossível!!!
                               )
@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)

app.run(debug=True)
