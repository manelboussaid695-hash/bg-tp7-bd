

from flask import Flask, render_template, request, redirect
import psycopg2

app = Flask(__name__)

# Paramètres de connexion à la base de données
DB_HOST = 'localhost'
DB_PORT = 5432
DB_USER = 'postgres'
DB_PASSWORD = '123456'
DB_NAME = 'db_persons'


# Ouvre une connexion à la base de données
def connect():
    return psycopg2.connect(host=DB_HOST, port=DB_PORT, user=DB_USER,
                            password=DB_PASSWORD, dbname=DB_NAME)


# Retourne toutes les lignes de la table person
def getPersons():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM person ORDER BY id")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data


# Page d'accueil : affiche la liste des personnes
@app.route('/')
def index():
    data = getPersons()
    # Nombre de lignes et total des points
    nbLignes = len(data)
    totalPoints = sum(p[3] for p in data if p[3] is not None)
    return render_template('index.html', data=data,
                           nbLignes=nbLignes, totalPoints=totalPoints)


# Affiche le formulaire d'ajout
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Insère une nouvelle personne
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    conn = connect()
    cursor = conn.cursor()

    # Le nouvel id vaut le plus grand id + 1 (ou 1 si la table est vide)
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    # Insertion de la ligne
    cursor.execute("INSERT INTO person (id, nom, prenom, points) "
                   "VALUES (%s, %s, %s, %s)",
                   (new_ID, nom, prenom, points))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')


# Affiche le formulaire de modification
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# Modifie la personne dont l'id est saisi
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    # Récupération des données du formulaire
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    conn = connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE person SET nom = %s, prenom = %s, points = %s "
                   "WHERE id = %s",
                   (nom, prenom, points, id))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')


# Affiche le formulaire de suppression
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Supprime la personne dont l'id est saisi
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    id = request.form["valId"]

    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM person WHERE id = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()

    return redirect('/')


# Affiche le contenu de la table au format JSON
@app.route('/dataJson')
def dataJson():
    data = getPersons()
    # Conversion des tuples en dictionnaires
    persons = [{"id": p[0], "nom": p[1], "prenom": p[2], "points": p[3]}
               for p in data]
    return render_template('dataJson.html', persons=persons)


# Lancement du serveur sur le port 5000
if __name__ == '__main__':
    app.run(port=5000, debug=True)
