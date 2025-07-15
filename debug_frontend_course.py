#!/usr/bin/env python3
"""
Debug pour simuler exactement ce que fait le frontend CourseDetailPage
"""
import requests
import json

def debug_frontend_course():
    print("🔍 DEBUG FRONTEND COURSE DETAIL")
    print("=" * 50)
    
    # Simuler la connexion utilisateur
    print("1️⃣ SIMULATION CONNEXION UTILISATEUR")
    login_data = {'username': 'frontend_test_user', 'password': 'testpass123'}
    login_response = requests.post('http://127.0.0.1:8000/api/token/', json=login_data)
    
    if login_response.status_code != 200:
        print("❌ Erreur de connexion:", login_response.text)
        return
    
    token = login_response.json()['access']
    print(f"✅ Token obtenu: {token[:50]}...")
    
    # Simuler localStorage.getItem('authToken')
    auth_token = token
    
    # Test des IDs de cours disponibles
    print("\n2️⃣ RÉCUPÉRATION DES COURS DISPONIBLES")
    courses_response = requests.get('http://127.0.0.1:8000/api/courses/', 
                                  headers={'Authorization': f'Bearer {auth_token}'})
    
    if courses_response.status_code != 200:
        print("❌ Erreur courses:", courses_response.text)
        return
    
    courses = courses_response.json()['courses']
    print(f"✅ Cours disponibles: {len(courses)}")
    
    for course in courses:
        print(f"   📖 ID: {course['id']} - {course['title']}")
    
    # Test de chaque cours comme le ferait le frontend
    print("\n3️⃣ TEST DÉTAIL DE CHAQUE COURS (simulation frontend)")
    
    for course in courses:
        course_id = course['id']
        print(f"\n📖 Test cours ID: {course_id} ({course['title']})")
        
        # Simulation exacte de CourseDetailPage.tsx fetchCourse()
        try:
            print(f"   📡 GET http://127.0.0.1:8000/api/courses/{course_id}/")
            print(f"   🔑 Authorization: Bearer {auth_token[:20]}...")
            
            response = requests.get(f'http://127.0.0.1:8000/api/courses/{course_id}/', 
                                  headers={
                                      'Authorization': f'Bearer {auth_token}',
                                      'Content-Type': 'application/json',
                                  })
            
            print(f"   📊 Status: {response.status_code}")
            
            if response.status_code != 200:
                print(f"   ❌ Erreur HTTP {response.status_code}")
                print(f"   📄 Response: {response.text}")
                print("   🚨 FRONTEND AFFICHERAIT: 'Cours non trouvé'")
            else:
                course_data = response.json()
                print(f"   ✅ Succès: {course_data['title']}")
                print(f"   📚 Chapitres: {len(course_data['chapters'])}")
                print(f"   👤 Inscrit: {course_data['is_enrolled']}")
                print("   ✅ FRONTEND AFFICHERAIT: Le contenu du cours")
                
        except Exception as e:
            print(f"   ❌ Exception: {e}")
            print("   🚨 FRONTEND AFFICHERAIT: 'Cours non trouvé'")
    
    # Test avec des IDs invalides
    print("\n4️⃣ TEST AVEC IDS INVALIDES")
    invalid_ids = [999, 0, -1, 'abc']
    
    for invalid_id in invalid_ids:
        print(f"\n🔍 Test ID invalide: {invalid_id}")
        try:
            response = requests.get(f'http://127.0.0.1:8000/api/courses/{invalid_id}/', 
                                  headers={
                                      'Authorization': f'Bearer {auth_token}',
                                      'Content-Type': 'application/json',
                                  })
            print(f"   📊 Status: {response.status_code}")
            if response.status_code == 404:
                print("   ✅ Erreur 404 attendue")
            else:
                print(f"   📄 Response: {response.text}")
        except Exception as e:
            print(f"   ❌ Exception: {e}")
    
    # Test sans token
    print("\n5️⃣ TEST SANS TOKEN (simulation token expiré)")
    try:
        response = requests.get(f'http://127.0.0.1:8000/api/courses/{courses[0]["id"]}/', 
                              headers={'Content-Type': 'application/json'})
        print(f"   📊 Status: {response.status_code}")
        if response.status_code == 401:
            print("   ✅ Erreur 401 attendue (non autorisé)")
            print("   🚨 FRONTEND AFFICHERAIT: 'Cours non trouvé'")
    except Exception as e:
        print(f"   ❌ Exception: {e}")
    
    print("\n📋 DIAGNOSTIC")
    print("=" * 30)
    print("Si le frontend affiche 'Cours non trouvé' pour tous les cours:")
    print("1. ❌ Token d'authentification manquant/invalide/expiré")
    print("2. ❌ Problème de réseau/CORS")
    print("3. ❌ Exception JavaScript non gérée")
    print("4. ❌ URL incorrecte dans le frontend")
    print("5. ❌ Problème de localStorage")

if __name__ == "__main__":
    debug_frontend_course()
