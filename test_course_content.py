#!/usr/bin/env python3
"""
Test pour vérifier l'affichage du contenu des cours
"""
import requests
import json

def test_course_content():
    print("🧪 TEST DU CONTENU DES COURS")
    print("=" * 50)
    
    # Test de connexion
    login_data = {'username': 'frontend_test_user', 'password': 'testpass123'}
    login_response = requests.post('http://127.0.0.1:8000/api/token/', json=login_data)
    
    if login_response.status_code != 200:
        print("❌ Erreur de connexion:", login_response.text)
        return
    
    token = login_response.json()['access']
    headers = {'Authorization': f'Bearer {token}'}
    print("✅ Connexion réussie")
    
    # Test des cours
    courses_response = requests.get('http://127.0.0.1:8000/api/courses/', headers=headers)
    print(f"📚 Courses API Status: {courses_response.status_code}")
    
    if courses_response.status_code != 200:
        print("❌ Erreur courses:", courses_response.text)
        return
    
    courses = courses_response.json()['courses']
    print(f"✅ Nombre de cours: {len(courses)}")
    
    if not courses:
        print("❌ Aucun cours disponible")
        return
    
    # Test du premier cours
    course_id = courses[0]['id']
    course_title = courses[0]['title']
    print(f"\n📖 Test du cours: {course_title} (ID: {course_id})")
    
    # Test du détail du cours
    detail_response = requests.get(f'http://127.0.0.1:8000/api/courses/{course_id}/', headers=headers)
    print(f"📊 Course Detail Status: {detail_response.status_code}")
    
    if detail_response.status_code != 200:
        print("❌ Erreur détail cours:", detail_response.text)
        return
    
    course_detail = detail_response.json()
    print(f"✅ Cours: {course_detail['title']}")
    print(f"📚 Chapitres: {len(course_detail['chapters'])}")
    print(f"👤 Inscrit: {course_detail['is_enrolled']}")
    
    # Si pas inscrit, s'inscrire
    if not course_detail['is_enrolled']:
        print("\n📝 Inscription au cours...")
        enroll_response = requests.post(f'http://127.0.0.1:8000/api/courses/{course_id}/enroll/', headers=headers)
        print(f"📊 Enrollment Status: {enroll_response.status_code}")
        
        if enroll_response.status_code == 201:
            print("✅ Inscription réussie")
            
            # Re-tester le détail après inscription
            detail_response2 = requests.get(f'http://127.0.0.1:8000/api/courses/{course_id}/', headers=headers)
            if detail_response2.status_code == 200:
                course_detail = detail_response2.json()
                print(f"✅ Après inscription - Inscrit: {course_detail['is_enrolled']}")
            else:
                print("❌ Erreur après inscription:", detail_response2.text)
        else:
            print("❌ Erreur inscription:", enroll_response.text)
    
    # Afficher le contenu des chapitres
    print(f"\n📖 CONTENU DU COURS: {course_detail['title']}")
    print("=" * 50)
    
    if course_detail['is_enrolled']:
        print(f"✅ Utilisateur inscrit - Chapitres disponibles: {len(course_detail['chapters'])}")
        
        for i, chapter in enumerate(course_detail['chapters'], 1):
            print(f"\n📚 Chapitre {i}: {chapter['title']}")
            print(f"   📊 Progression: {chapter['progress_percentage']}%")
            print(f"   📖 Leçons: {len(chapter['lessons'])}")
            
            for j, lesson in enumerate(chapter['lessons'], 1):
                status_icon = "✅" if lesson['is_completed'] else ("📖" if lesson['is_accessible'] else "🔒")
                print(f"      {status_icon} Leçon {j}: {lesson['title']}")
                print(f"         Type: {lesson['type_display']}")
                print(f"         Accessible: {lesson['is_accessible']}")
                print(f"         Terminée: {lesson['is_completed']}")
                
                if lesson.get('exercise_id'):
                    print(f"         🏋️ Exercice ID: {lesson['exercise_id']}")
    else:
        print("❌ Utilisateur non inscrit - Contenu non accessible")
    
    # Test avec localhost au lieu de 127.0.0.1
    print(f"\n🌐 TEST AVEC LOCALHOST")
    print("=" * 30)
    
    try:
        localhost_response = requests.get(f'http://localhost:8000/api/courses/{course_id}/', headers=headers)
        print(f"📊 Localhost Status: {localhost_response.status_code}")
        if localhost_response.status_code == 200:
            print("✅ Localhost fonctionne aussi")
        else:
            print("❌ Localhost ne fonctionne pas:", localhost_response.text)
    except Exception as e:
        print(f"❌ Erreur localhost: {e}")

if __name__ == "__main__":
    test_course_content()
