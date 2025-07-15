#!/usr/bin/env python3
"""
Test pour diagnostiquer exactement pourquoi le frontend affiche "Cours non trouvé"
"""
import requests
import json

def test_frontend_debug():
    print("🔍 DIAGNOSTIC FRONTEND - COURS NON TROUVÉ")
    print("=" * 60)
    
    # 1. Test de base du backend
    print("1️⃣ TEST BACKEND DE BASE")
    try:
        health_response = requests.get('http://127.0.0.1:8000/api/health/', timeout=5)
        print(f"✅ Backend Health: {health_response.status_code}")
    except Exception as e:
        print(f"❌ Backend non accessible: {e}")
        return
    
    # 2. Test de connexion
    print("\n2️⃣ TEST CONNEXION UTILISATEUR")
    login_data = {'username': 'frontend_test_user', 'password': 'testpass123'}
    try:
        login_response = requests.post('http://127.0.0.1:8000/api/token/', json=login_data, timeout=10)
        if login_response.status_code == 200:
            token = login_response.json()['access']
            print(f"✅ Connexion réussie")
            print(f"🔑 Token: {token[:30]}...")
        else:
            print(f"❌ Erreur connexion: {login_response.status_code} - {login_response.text}")
            return
    except Exception as e:
        print(f"❌ Exception connexion: {e}")
        return
    
    # 3. Test liste des cours
    print("\n3️⃣ TEST LISTE DES COURS")
    try:
        courses_response = requests.get('http://127.0.0.1:8000/api/courses/', 
                                      headers={'Authorization': f'Bearer {token}'}, timeout=10)
        if courses_response.status_code == 200:
            courses_data = courses_response.json()
            courses = courses_data['courses']
            print(f"✅ {len(courses)} cours disponibles")
            for course in courses:
                print(f"   📖 ID: {course['id']} - {course['title']}")
        else:
            print(f"❌ Erreur courses: {courses_response.status_code} - {courses_response.text}")
            return
    except Exception as e:
        print(f"❌ Exception courses: {e}")
        return
    
    # 4. Test détail de chaque cours (simulation exacte du frontend)
    print("\n4️⃣ SIMULATION EXACTE DU FRONTEND CourseDetailPage")
    
    for course in courses:
        course_id = course['id']
        print(f"\n📖 TEST COURS ID: {course_id} ({course['title']})")
        
        # Simulation exacte de la fonction fetchCourse du frontend
        print("   🔄 Simulation fetchCourse()...")
        
        try:
            # Vérification token (comme dans le frontend)
            if not token:
                print("   ❌ Token manquant -> FRONTEND AFFICHERAIT: Erreur de connexion")
                continue
            
            # Appel API exact du frontend
            print(f"   📡 fetch('http://127.0.0.1:8000/api/courses/{course_id}/')")
            print(f"   🔑 Authorization: Bearer {token[:20]}...")
            
            response = requests.get(f'http://127.0.0.1:8000/api/courses/{course_id}/', 
                                  headers={
                                      'Authorization': f'Bearer {token}',
                                      'Content-Type': 'application/json',
                                  }, timeout=10)
            
            print(f"   📊 Status: {response.status_code}")
            
            # Simulation de la logique frontend
            if response.status_code == 401:
                print("   🚨 FRONTEND: Redirection vers /login")
                continue
            elif response.status_code == 403:
                error_data = response.json()
                print(f"   🚨 FRONTEND: Accès restreint - {error_data.get('error', 'Prérequis manquants')}")
                continue
            elif response.status_code == 404:
                print("   🚨 FRONTEND: Cours non trouvé (404)")
                continue
            elif not response.ok:
                print(f"   🚨 FRONTEND: Erreur de chargement ({response.status_code})")
                continue
            else:
                # Succès - analyse des données
                course_data = response.json()
                print("   ✅ FRONTEND: Cours chargé avec succès")
                print(f"   📚 Titre: {course_data['title']}")
                print(f"   📖 Chapitres: {len(course_data['chapters'])}")
                print(f"   👤 Inscrit: {course_data['is_enrolled']}")
                
                if course_data['is_enrolled']:
                    print("   ✅ FRONTEND: Affichage du contenu du cours")
                else:
                    print("   ℹ️ FRONTEND: Bouton d'inscription affiché")
                
        except requests.exceptions.Timeout:
            print("   ❌ TIMEOUT -> FRONTEND AFFICHERAIT: Erreur de connexion")
        except requests.exceptions.ConnectionError:
            print("   ❌ CONNECTION ERROR -> FRONTEND AFFICHERAIT: Erreur de connexion")
        except Exception as e:
            print(f"   ❌ EXCEPTION: {e} -> FRONTEND AFFICHERAIT: Cours non trouvé")
    
    # 5. Test avec les URLs que le frontend pourrait utiliser
    print("\n5️⃣ TEST URLS ALTERNATIVES")
    test_urls = [
        'http://localhost:8000/api/courses/8/',
        'http://127.0.0.1:8000/api/courses/8/',
    ]
    
    for url in test_urls:
        print(f"\n🌐 Test URL: {url}")
        try:
            response = requests.get(url, headers={'Authorization': f'Bearer {token}'}, timeout=5)
            print(f"   📊 Status: {response.status_code}")
            if response.status_code == 200:
                print("   ✅ URL accessible")
            else:
                print(f"   ❌ Erreur: {response.text[:100]}")
        except Exception as e:
            print(f"   ❌ Exception: {e}")
    
    # 6. Test CORS
    print("\n6️⃣ TEST CORS (simulation navigateur)")
    try:
        response = requests.options('http://127.0.0.1:8000/api/courses/8/', 
                                  headers={
                                      'Origin': 'http://localhost:3001',
                                      'Access-Control-Request-Method': 'GET',
                                      'Access-Control-Request-Headers': 'Authorization,Content-Type'
                                  }, timeout=5)
        print(f"   📊 CORS Preflight: {response.status_code}")
        print(f"   🔗 CORS Headers: {dict(response.headers)}")
    except Exception as e:
        print(f"   ❌ CORS Error: {e}")
    
    print("\n📋 RÉSUMÉ DU DIAGNOSTIC")
    print("=" * 40)
    print("Si tous les tests backend passent mais le frontend affiche 'Cours non trouvé':")
    print("1. 🔍 Vérifiez la console du navigateur (F12)")
    print("2. 🔍 Vérifiez l'onglet Network pour voir les requêtes HTTP")
    print("3. 🔍 Vérifiez localStorage pour le token d'authentification")
    print("4. 🔍 Vérifiez si le frontend utilise la bonne URL d'API")

if __name__ == "__main__":
    test_frontend_debug()
