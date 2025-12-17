#!/usr/bin/env python3
"""
Test script for Linux distribution recommender
"""

from linux_recommender import LinuxRecommender, LinuxDistroFacts

def test_recommendations():
    """Test various recommendation scenarios"""

    # Test cases based on requirements
    test_cases = [
        # (experience, interface_pref, pc_perf, usage_goal, stability_pref, expected_contains)
        ("новичок", "современный", "мощный", None, None, "elementary OS"),
        ("новичок", "современный", "слабый", None, None, "Linux Mint"),
        ("начинающий", None, None, "разработка", "стабильность", "Ubuntu"),
        ("начинающий", "современный", "современный", "повседневное", None, "Fedora"),
        ("опытный", None, None, "сервер", None, "OpenSUSE"),
        ("системный администратор", None, None, "enterprise", None, "AlmaLinux"),
        ("специалист информационной безопасности", None, None, "пентестинг", None, "Kali Linux"),
        # Test fallback for beginners/intermediates
        ("начинающий", None, None, None, None, "Ubuntu"),  # Should get fallback Ubuntu/Fedora
        ("опытный", None, None, None, None, "Ubuntu"),  # Should get fallback Ubuntu/Fedora
        # Test specific fallbacks
        ("новичок", None, None, "пентестинг", None, "Kali Linux"),  # Pentesting fallback
        ("новичок", None, None, "enterprise", None, "AlmaLinux"),  # Enterprise fallback
        ("новичок", None, None, "сервер", None, "OpenSUSE"),  # Server fallback
        ("новичок", None, "мощный", None, None, "Manjaro"),  # Powerful PC fallback
        ("новичок", None, "слабый", None, None, "Lubuntu"),  # Weak PC fallback
    ]

    print("Testing Linux Distribution Recommender (Experta-based)")
    print("=" * 60)

    for i, (exp, interface, pc, goal, stability, expected) in enumerate(test_cases, 1):
        print(f"\nTest {i}: {exp}, {interface or 'N/A'}, {pc or 'N/A'}, {goal or 'N/A'}, {stability or 'N/A'}")

        # Create and run the expert system
        engine = LinuxRecommender()
        engine.reset()

        # Declare facts based on test case
        facts_dict = {'experience': exp}
        if interface:
            facts_dict['interface_preference'] = interface
        if pc:
            facts_dict['pc_performance'] = pc
        if goal:
            facts_dict['usage_goal'] = goal
        if stability:
            facts_dict['stability_preference'] = stability

        engine.declare(LinuxDistroFacts(**facts_dict))
        engine.run()

        # Optional debug output (commented out for clean testing)
        # print(f"  Facts after run: {len(engine.facts)}")

        # Get recommendations from all facts
        recommendations = {}
        for fact_id in engine.facts:
            fact = engine.facts[fact_id]
            if 'recommendations' in fact and fact['recommendations']:
                recommendations.update(fact['recommendations'])

        if recommendations:
            sorted_recs = sorted(recommendations.items(), key=lambda x: x[1])
            rec_text = ", ".join([f"{distro}({priority})" for distro, priority in sorted_recs])
            print(f"  Recommendations: {rec_text}")

            # Check if expected distro is in recommendations
            distros = [distro for distro, _ in sorted_recs]
            if expected in distros:
                print(f"  ✓ PASS: {expected} found in recommendations")
            else:
                print(f"  ✗ FAIL: {expected} NOT found in recommendations")
        else:
            print("  ✗ FAIL: No recommendations found")
    print("\n" + "=" * 60)
    print("Testing completed!")

if __name__ == "__main__":
    test_recommendations()
