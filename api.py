from flask import Flask, jsonify, request


app=Flask(__name__)


students = [
    {"id": 1, "name" : "Samir", "age" : 21},
    {"id": 2, "name" : "Bob", "age" : 23},
]

@app.route('/')
def home():
    return "Bienvenue dans l'API de gestion des étudiants"



#lister les etudiants
@app.route('/students',methods=['GET'])
#get qui permet de retourner la liste des etudiants 
def get_student():
    #jsonify transforme la liste students en json 
    return jsonify(students)

#ajoiter un student POST
@app.route('/students',methods=['POST'])
def add_student():
    new_student=request.get_json() # recup les donnes envoye par le client
    new_student["id"]=len(students)+1
    students.append(new_student)
    return jsonify(new_student), 201
        
    

#afficher un etudiant sachant son id 
@app.route('/students/<int:id>', methods=['GET'])
def get_students(id):
    student=next((s for s in students if s['id']==id) , None)
    if student:
        return jsonify(student)
    return jsonify({"erreur": "l'étudiant n'existe pas"}), 404



#mettre un etudiant a jour
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    student=next ((s for s in students if s['id']==id ),None)
    if not student:
        return jsonify({'etudiant non trouvé'}),404
    data=request.get_json() #transforme les donnes json de user en dictionnaire
    student.update(data)
    return jsonify(student)


#supprimer un etudiant
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    student = next((s for s in students if s['id'] == id), None)
    if not student:
        return jsonify({"erreur": "étudiant non trouvé"}), 404
    
    students.remove(student)
    return jsonify({"message": "étudiant supprimé avec succès"}), 200





# activer le mode debug pour voir les erreurs  et recharger automatiquement les etudiants 
if __name__ == '__main__':
    app.run(debug=True)
