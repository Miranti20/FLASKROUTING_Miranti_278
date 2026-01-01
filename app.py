from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    user_data = None
    
    if request.method == 'POST':
        # PERHATIKAN: Di sini kita ambil 'username', bukan 'user_name'
        # Harus sama persis dengan name="..." di index.html
        user_data = request.form.get('username') 
        
    return render_template('index.html', info_user=user_data)

if __name__ == '__main__':
    app.run(debug=True)