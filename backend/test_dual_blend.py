"""End-to-end tests for Scentient API - Dual Blend Support."""
import httpx
import json

BASE = "http://localhost:8000"
API = f"{BASE}/api/v1"


def test_dual_blend_flow():
    client = httpx.Client(base_url=BASE)

    # 1. Sign up
    r = client.post(f"{API}/auth/signup", json={
        "email": "dual-test@scentient.com",
        "password": "testpass123",
        "display_name": "Dual Tester",
    })
    assert r.status_code == 201, f"Signup failed: {r.text}"
    token = r.json()["access_token"]
    print("✅ Signup passed")

    headers = {"Authorization": f"Bearer {token}"}

    # 2. Test single blend (tradition=western)
    r = client.post(f"{API}/quiz/submit", headers=headers, json={
        "big_five": {"openness": 8, "conscientiousness": 6, "extraversion": 7, "agreeableness": 5, "neuroticism": 4},
        "current_mood": "Happy",
        "scent_preferences": {
            "liked_scent_families": ["citrus", "floral", "woody"],
            "disliked_scent_families": ["musky"],
            "intensity_preference": "Moderate",
            "tradition_preference": "western",
        },
        "lifestyle": {
            "age_group": "25-34", "gender": "Female",
            "primary_occasion": "Date Night", "season": "Spring",
            "fragrance_experience": "Intermediate",
        },
    })
    assert r.status_code == 201, f"Single blend submit failed: {r.text}"
    data = r.json()
    assert data["blend"] is not None, "Expected single blend response"
    assert data["dual_blend"] is None, "Dual should be null for single tradition"
    assert data["blend"]["tradition"] == "western", f"Expected western, got {data['blend']['tradition']}"
    print(f"✅ Single blend (western): {data['blend']['name']}")

    # 3. Test dual blend (tradition=both)
    r = client.post(f"{API}/quiz/submit", headers=headers, json={
        "big_five": {"openness": 7, "conscientiousness": 8, "extraversion": 5, "agreeableness": 6, "neuroticism": 5},
        "current_mood": "Romantic",
        "scent_preferences": {
            "liked_scent_families": ["floral", "amber", "woody"],
            "disliked_scent_families": ["aquatic"],
            "intensity_preference": "Strong",
            "tradition_preference": "both",
        },
        "lifestyle": {
            "age_group": "35-44", "gender": "Male",
            "primary_occasion": "Evening Out", "season": "Autumn",
            "fragrance_experience": "Expert",
        },
    })
    assert r.status_code == 201, f"Dual blend submit failed: {r.text}"
    data = r.json()
    assert data["blend"] is None, "Blend should be null for dual"
    assert data["dual_blend"] is not None, "Expected dual blend response"
    dual = data["dual_blend"]
    assert dual["western_blend"]["tradition"] == "western"
    assert dual["eastern_blend"]["tradition"] == "eastern"
    print(f"✅ Dual blend: Western={dual['western_blend']['name']}, Eastern={dual['eastern_blend']['name']}")

    # 4. Test single - eastern
    r = client.post(f"{API}/quiz/submit", headers=headers, json={
        "big_five": {"openness": 6, "conscientiousness": 7, "extraversion": 4, "agreeableness": 8, "neuroticism": 6},
        "current_mood": "Mysterious",
        "scent_preferences": {
            "liked_scent_families": ["oriental", "spicy", "woody"],
            "disliked_scent_families": ["green"],
            "intensity_preference": "Intense",
            "tradition_preference": "eastern",
        },
        "lifestyle": {
            "age_group": "25-34", "gender": "Non-binary",
            "primary_occasion": "Special Event", "season": "Winter",
            "fragrance_experience": "Intermediate",
        },
    })
    assert r.status_code == 201, f"Eastern blend failed: {r.text}"
    data = r.json()
    assert data["blend"]["tradition"] == "eastern"
    print(f"✅ Single blend (eastern): {data['blend']['name']}")

    # 5. Test no_preference (should trigger dual)
    r = client.post(f"{API}/quiz/submit", headers=headers, json={
        "big_five": {"openness": 8, "conscientiousness": 5, "extraversion": 9, "agreeableness": 4, "neuroticism": 3},
        "current_mood": "Energetic",
        "scent_preferences": {
            "liked_scent_families": ["citrus", "fruity"],
            "disliked_scent_families": ["musky", "oriental"],
            "intensity_preference": "Light",
            "tradition_preference": "no_preference",
        },
        "lifestyle": {
            "age_group": "18-24", "gender": "Prefer not to say",
            "primary_occasion": "Sports/Fitness", "season": "Summer",
            "fragrance_experience": "Beginner",
        },
    })
    assert r.status_code == 201, f"No_pref blend failed: {r.text}"
    data = r.json()
    assert data["dual_blend"] is not None, "Expected dual for no_preference"
    print(f"✅ No preference → dual blend generated")

    # 6. List all blends (should include both traditions)
    r = client.get(f"{API}/blends/", headers=headers)
    assert r.status_code == 200
    blends = r.json()
    traditions = set(b.get("tradition") for b in blends)
    assert "western" in traditions
    assert "eastern" in traditions
    print(f"✅ Blend listing: {len(blends)} blends, traditions={traditions}")

    # 7. Get specific blend has tradition
    blend_id = blends[0]["id"]
    r = client.get(f"{API}/blends/{blend_id}", headers=headers)
    assert r.status_code == 200
    assert "tradition" in r.json()
    print(f"✅ Get blend includes tradition field")

    # 8. Quiz response listing
    r = client.get(f"{API}/quiz/responses", headers=headers)
    assert r.status_code == 200
    assert len(r.json()) == 4
    print(f"✅ Quiz history: {len(r.json())} responses")

    # 9. Get specific quiz with dual blend
    quiz_id = r.json()[1]["id"]
    r = client.get(f"{API}/quiz/responses/{quiz_id}", headers=headers)
    assert r.status_code == 200
    resp = r.json()
    if resp.get("dual_blend"):
        assert resp["dual_blend"]["western_blend"]["tradition"] == "western"
        assert resp["dual_blend"]["eastern_blend"]["tradition"] == "eastern"
        print(f"✅ Get dual quiz response verified traditions")

    # 10. Rate and favorite
    r = client.post(f"{API}/blends/{blend_id}/rate", headers=headers, json={"rating": 4})
    assert r.status_code == 200
    assert r.json().get("rating") == 4
    print(f"✅ Rate blend: {r.json()['rating']} stars")

    r = client.post(f"{API}/blends/{blend_id}/favorite", headers=headers, json={"is_favorite": True})
    assert r.status_code == 200
    print(f"✅ Favorite blend")

    r = client.get(f"{API}/blends/favorites", headers=headers)
    assert len(r.json()) >= 1
    print(f"✅ Favorites listing OK")

    # 11. Admin dashboard
    r = client.get(f"{API}/admin/dashboard", headers=headers)
    assert r.status_code == 200
    stats = r.json()["stats"]
    print(f"✅ Admin dashboard: {stats['total_blends']} blends from {stats['total_users']} users")

    # 12. Delete the last blend
    r = client.delete(f"{API}/blends/{blend_id}", headers=headers)
    assert r.status_code == 204
    print(f"✅ Delete blend")

    print("\n🎉 All dual-blend tests passed!")


if __name__ == "__main__":
    test_dual_blend_flow()