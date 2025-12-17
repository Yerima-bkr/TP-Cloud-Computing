from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)

# Catalogue de parfums
parfums = [
    {
        'id': 1,
        'nom': 'Chanel N°5',
        'marque': 'Chanel',
        'prix': 89.90,
        'description': 'Le parfum mythique au bouquet floral aldehyde',
        'image': '💎',
        'categorie': 'Féminin'
    },
    {
        'id': 2,
        'nom': 'Sauvage',
        'marque': 'Dior',
        'prix': 75.50,
        'description': 'Un parfum frais et épicé pour homme moderne',
        'image': '🌊',
        'categorie': 'Masculin'
    },
    {
        'id': 3,
        'nom': 'Black Opium',
        'marque': 'Yves Saint Laurent',
        'prix': 92.00,
        'description': 'Un parfum addictif aux notes café et vanille',
        'image': '☕',
        'categorie': 'Féminin'
    },
    {
        'id': 4,
        'nom': 'Acqua di Gio',
        'marque': 'Armani',
        'prix': 68.00,
        'description': 'Un parfum aquatique et frais pour homme',
        'image': '💧',
        'categorie': 'Masculin'
    }
]

# Panier en mémoire
panier = []

@app.route('/')
def accueil():
    return render_template('index.html', 
                         parfums=parfums,
                         panier_count=len(panier))

@app.route('/api/ajouter-panier', methods=['POST'])
def ajouter_panier():
    data = request.get_json()
    parfum_id = data.get('parfum_id')
    
    parfum = next((p for p in parfums if p['id'] == parfum_id), None)
    if parfum:
        panier.append(parfum)
        return jsonify({
            'success': True,
            'message': f'{parfum["nom"]} ajouté au panier ! 🛒',
            'panier_count': len(panier)
        })
    
    return jsonify({'success': False, 'message': 'Parfum non trouvé'})

@app.route('/api/panier')
def get_panier():
    total = sum(item['prix'] for item in panier)
    return jsonify({
        'items': panier,
        'total': round(total, 2),
        'count': len(panier)
    })

@app.route('/api/vider-panier', methods=['DELETE'])
def vider_panier():
    global panier
    panier.clear()
    return jsonify({
        'success': True,
        'message': 'Panier vidé !',
        'panier_count': 0
    })

@app.route('/api/health')
def health():
    return jsonify({
        'status': 'healthy',
        'service': 'Boutique de Parfums - Premium',
        'timestamp': datetime.now().isoformat(),
        'version': '2.0'
    })

@app.route('/api/parfums')
def api_parfums():
    return jsonify(parfums)

if __name__ == '__main__':
    print("=" * 60)
    print("🛍️  BOUTIQUE DE PARFUMS PREMIUM")
    print("=" * 60)
    print("📍 Port: 5000")
    print("🌐 URL: http://localhost:5000")
    print("📊 API: http://localhost:5000/api/parfums")
    print("❤️  Santé: http://localhost:5000/api/health")
    print("=" * 60)
    app.run(host='0.0.0.0', port=5000, debug=False)