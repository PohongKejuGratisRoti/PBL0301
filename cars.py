from peewee import *
from flask import Flask, render_template, request, url_for, redirect

app = Flask(__name__)

appType = 'Monolith'

database = SqliteDatabase('carsweb.db')

class BaseModel(Model):
    class Meta:
        database = database

class TBCars(BaseModel):
    carname = TextField()
    carbrand = TextField()
    carmodel = TextField()
    carprice = TextField()

def create_tables():
    with database:
        database.create_tables([TBCars])

@app.route('/')
def indeks():
    return render_template('index.html', appType=appType)

@app.route('/createcar')
def createcar():
    return render_template('createcar.html', appType=appType)

@app.route('/createcarsave', methods=['POST'])
def createcarsave():
    TBCars.create(
        carname=request.form['carName'],
        carbrand=request.form['carBrand'],
        carmodel=request.form['carModel'],
        carprice=request.form['carPrice']
    )
    return redirect(url_for('readcar'))

@app.route('/readcar')
def readcar():
    rows = TBCars.select()
    return render_template('readcar.html', rows=rows, appType=appType)

# ================= UPDATE =================

@app.route('/updatecar', methods=['GET', 'POST'])
def updatecar():
    car = None
    if request.method == 'POST':
        car = TBCars.get_or_none(TBCars.carname == request.form['carName'])
    return render_template('updatecar.html', car=car, appType=appType)

@app.route('/updatecarsave', methods=['POST'])
def updatecarsave():
    TBCars.update(
        carbrand=request.form['carBrand'],
        carmodel=request.form['carModel'],
        carprice=request.form['carPrice']
    ).where(
        TBCars.carname == request.form['carName']
    ).execute()

    return redirect(url_for('readcar'))

# ================= DELETE =================

@app.route('/deletecar')
def deletecar():
    return render_template('deletecar.html', appType=appType)

@app.route('/deletecarsave', methods=['POST'])
def deletecarsave():
    TBCars.delete().where(
        TBCars.carname == request.form['carName']
    ).execute()

    return redirect(url_for('readcar'))

# ================= SEARCH =================

@app.route('/searchcar', methods=['GET', 'POST'])
def searchcar():
    rows = None
    if request.method == 'POST':
        keyword = request.form['keyword']
        rows = TBCars.select().where(
            (TBCars.carname.contains(keyword)) |
            (TBCars.carbrand.contains(keyword)) |
            (TBCars.carmodel.contains(keyword))
        )
    return render_template('searchcar.html', rows=rows, appType=appType)

@app.route('/help')
def help():
    return "ini halaman Helps"

if __name__ == '__main__':
    create_tables()
    app.run(
        host='0.0.0.0',
        port=5010,
        debug=True
    )
