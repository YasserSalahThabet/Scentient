"""End-to-end tests for the Scentient API."""
import httpx
import json
import sys

BASE = "http://localhost:8000"
API = f"{BASE}/api/v1"

def test_flow():
    client = httpx.Client(base_url=BASE)

    # 1. Health check
    r = client.get("/health")
    assert r.status_code == 200, f"Health check failed: {r.text}"
    print("✅ Health check passed")

    # 2. Sign up
    r = client.post(f"{API}/auth/signup", json={
        "email": "e2e@scentient.com",
        "password": "testpass123",
        "display_name": "E2E Tester",
    })
    assert r.status_code == 201, f"Signup failed: {r.text}"
    data = r.json()
    token = data["access_token"]
    refresh = data["refresh_token"]
    assert len(token) > 20
    print(f"✅ Signup passed (token: {token[:20]}...)")

    headers = {"Authorization": f"Bearer {token}"}

    # 3. Get profile
    r = client.get(f"{API}/auth/me", headers=headers)
    assert r.status_code == 200
    profile = r.json()
    assert profile["user"]["email"] == "e2e@scentient.com"
    print(f"✅ Profile: {profile['user']['email']}")

    # 4. Login
    r = client.post(f"{API}/auth/login", json={
        "email": "e2e@scentient.com",
        "password": "testpass123",
    })
    assert r.status_code == 200
    print("✅ Login passed")

    # 5. Update profile
    r = client.patch(f"{API}/users/me", headers=headers, json={
        "display_name": "E2E Tester Updated",
    })
    assert r.status_code == 200
    assert r.json()["user"]["display_name"] == "E2E Tester Updated"
    print("✅ Profile update passed")

    # 6. Submit quiz
    r = client.post(f"{API}/quiz/submit", headers=headers, json={
        "big_five": {
            "openness": 8,
            "conscientiousness": 6,
            "extraversion": 7,
            "agreeableness": 5,
            "neuroticism": 4,
        },
        "current_mood": "Happy",
        "scent_preferences": {
            "liked_scent_families": ["citrus", "floral", "woody"],
            "disliked_scent_families": ["musky"],
            "intensity_preference": "Moderate",
            "tradition_preference": "western",
        },
        "lifestyle": {
            "age_group": "25-34",
            "gender": "Female",
            "primary_occasion": "Date Night",
            "season": "Spring",
            "fragrance_experience": "Intermediate",
        },
    })
    assert r.status_code == 201, f"Quiz submit failed: {r.text}"
    quiz_data = r.json()
    blend = quiz_data["blend"]
    quiz_summary = quiz_data["quiz_response"]
    print(f"✅ Quiz submitted - Blend: {blend['name']}")
    print(f"   Personality: {blend['personality_label']}")
    print(f"   Top: {[n['name'] for n in blend['top_notes']['notes']]}")
    print(f"   Heart: {[n['name'] for n in blend['heart_notes']['notes']]}")
    print(f"   Base: {[n['name'] for n in blend['base_notes']['notes']]}")

    blend_id = blend["id"]

    # 7. List blends
    r = client.get(f"{API}/blends/", headers=headers)
    assert r.status_code == 200
    blends = r.json()
    assert len(blends) == 1
    assert blends[0]["id"] == blend_id
    print("✅ List blends passed")

    # 8. Get single blend
    r = client.get(f"{API}/blends/{blend_id}", headers=headers)
    assert r.status_code == 200
    assert r.json()["id"] == blend_id
    print("✅ Get blend passed")

    # 9. Rate blend
    r = client.post(f"{API}/blends/{blend_id}/rate", headers=headers, json={"rating": 5})
    assert r.status_code == 200
    assert r.json().get("rating") == 5
    print("✅ Rate blend passed")

    # 10. Favorite blend
    r = client.post(f"{API}/blends/{blend_id}/favorite", headers=headers, json={"is_favorite": True})
    assert r.status_code == 200
    assert r.json()["is_favorite"] is True  # returns 1 from SQLite integer
    print("✅ Favorite blend passed")

    # 11. List favorites
    r = client.get(f"{API}/blends/favorites", headers=headers)
    assert r.status_code == 200
    assert len(r.json()) == 1
    print("✅ List favorites passed")

    # 12. Quiz history
    r = client.get(f"{API}/quiz/responses", headers=headers)
    assert r.status_code == 200
    responses = r.json()
    assert len(responses) == 1
    print("✅ Quiz history passed")

    # 13. Get quiz response with blend
    quiz_id = quiz_summary["id"]
    r = client.get(f"{API}/quiz/responses/{quiz_id}", headers=headers)
    assert r.status_code == 200
    assert r.json()["blend"]["id"] == blend_id
    print("✅ Get quiz response passed")

    # 14. Admin dashboard
    r = client.get(f"{API}/admin/dashboard", headers=headers)
    assert r.status_code == 200
    stats = r.json()["stats"]
    assert stats["total_users"] >= 1
    assert stats["total_blends"] >= 1
    print(f"✅ Admin dashboard passed (users: {stats['total_users']}, blends: {stats['total_blends']})")

    # 15. Delete blend
    r = client.delete(f"{API}/blends/{blend_id}", headers=headers)
    assert r.status_code == 204
    print("✅ Delete blend passed")

    # 16. Confirm empty
    r = client.get(f"{API}/blends/", headers=headers)
    assert len(r.json()) == 0
    print("✅ Blend deletion confirmed")

    # 17. Token refresh
    r = client.post(f"{API}/auth/refresh", json={"refresh_token": refresh})
    assert r.status_code == 200
    new_token = r.json()["access_token"]
    assert len(new_token) > 20
    print(f"✅ Token refresh passed (new token: {new_token[:20]}...)")

    print("\n🎉 All 17 tests passed!")

if __name__ == "__main__":
    test_flow()
