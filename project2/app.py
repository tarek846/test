from flask import Flask, render_template, request, redirect
import sqlite3

x = sqlite3.connect('tasks.db')
c = x.cursor()
c.execute(''' create table if not exists tasks (
                    id integer primary key autoincrement,
                    title text not null,
                    status text default 'pending'
)        
          ''')
x.commit()
x.close()

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)