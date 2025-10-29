#!/usr/bin/env python3
"""
VOXCRYPT Threat Intelligence Testing Guide
==========================================

This script demonstrates how to test the threat intelligence system
using various methods and test cases.
"""

from src.threat_intelligence_system import ThreatIntelligenceSystem
import json

def print_header(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def print_section(title):
    print(f"\n{'─'*60}")
    print(f"  {title}")
    print("─"*60)

def test_threat_intelligence():
    """Comprehensive threat intelligence testing"""
    
    print_header("VOXCRYPT Threat Intelligence Testing")
    
    # Initialize threat intelligence system
    tis = ThreatIntelligenceSystem()
    
    # Test 1: Phishing Detection
    print_section("Test 1: Phishing Detection")
    phishing_texts = [
        "urgent verify your account immediately",
        "click here to verify your payment",
        "your account has been suspended, verify now",
        "immediate action required"
    ]
    
    print("Testing phishing detection with various texts:")
    for i, text in enumerate(phishing_texts, 1):
        threats = tis.analyze_text_for_threats(text)
        print(f"\n  Text {i}: '{text}'")
        if threats:
            print(f"  ✅ Threats detected: {len(threats)}")
            for threat in threats:
                print(f"     - Type: {threat['type']}")
                print(f"     - Severity: {threat['severity']}")
                print(f"     - Description: {threat['description']}")
                print(f"     - Threat Score: {threat.get('threat_score', 0):.2f}")
        else:
            print(f"  ℹ️  No threats detected")
    
    # Test 2: Social Engineering Detection
    print_section("Test 2: Social Engineering Detection")
    social_engineering_texts = [
        "trust me, I'm from the bank",
        "I need your help to verify",
        "authority figure requesting information"
    ]
    
    print("Testing social engineering detection:")
    for i, text in enumerate(social_engineering_texts, 1):
        threats = tis.analyze_text_for_threats(text)
        print(f"\n  Text {i}: '{text}'")
        if threats:
            print(f"  ✅ Threats detected: {len(threats)}")
            for threat in threats:
                print(f"     - Type: {threat['type']}")
                print(f"     - Severity: {threat['severity']}")
    
    # Test 3: Malware Detection
    print_section("Test 3: Malware Detection")
    malware_texts = [
        "download this file immediately",
        "install this software now",
        "run this executable"
    ]
    
    print("Testing malware detection:")
    for i, text in enumerate(malware_texts, 1):
        threats = tis.analyze_text_for_threats(text)
        print(f"\n  Text {i}: '{text}'")
        if threats:
            print(f"  ✅ Threats detected: {len(threats)}")
            for threat in threats:
                print(f"     - Type: {threat['type']}")
                print(f"     - Severity: {threat['severity']}")
    
    # Test 4: Threat Intelligence Summary
    print_section("Test 4: Threat Intelligence Summary")
    summary = tis.get_threat_intelligence_summary()
    
    print("\n📊 Threat Intelligence Summary:")
    print(f"  Total Active Threats: {summary['total_active_threats']}")
    print(f"  Average Threat Score: {summary['average_threat_score']:.2f}")
    print(f"  Active Feeds: {summary['active_feeds']}/{summary['total_feeds']}")
    print(f"  Threat Trend: {summary['threat_trend']}")
    
    print("\n  Threat Categories:")
    if summary['threat_categories']:
        for category, count in summary['threat_categories'].items():
            print(f"    - {category}: {count}")
    else:
        print("    - No threats categorized yet")
    
    print("\n  Severity Distribution:")
    for severity, count in summary['severity_distribution'].items():
        if count > 0:
            print(f"    - {severity}: {count}")
    
    # Test 5: Threat Feed Management
    print_section("Test 5: Threat Feed Management")
    print("\n📡 Threat Feeds:")
    for feed in tis.threat_feeds:
        status_icon = "🟢" if feed['status'] == 'active' else "🔴"
        print(f"  {status_icon} {feed['name']}")
        print(f"     Status: {feed['status']}")
        print(f"     Source: {feed['source']}")
        print(f"     Threat Count: {feed['threat_count']}")
        print(f"     Last Update: {feed['last_update']}")
    
    # Test 6: Recommended Actions
    print_section("Test 6: Recommended Actions")
    actions = tis.get_recommended_actions()
    print("\n💡 Recommended Actions:")
    for i, action in enumerate(actions[:5], 1):
        priority_icon = {
            'High': '🔴',
            'Medium': '🟡',
            'Low': '🟢'
        }.get(action['priority'], '⚪')
        print(f"  {i}. {priority_icon} {action['action']}")
        print(f"     Priority: {action['priority']}")
        print(f"     Reason: {action['reason']}")
    
    # Test 7: Active Threats List
    print_section("Test 7: Active Threats List")
    print(f"\n⚠️  Active Threats ({len(tis.active_threats)}):")
    if tis.active_threats:
        for i, threat in enumerate(tis.active_threats[:5], 1):
            severity_icon = {
                'Critical': '🔴',
                'High': '🟠',
                'Medium': '🟡',
                'Low': '🟢'
            }.get(threat['severity'], '⚪')
            print(f"\n  {i}. {severity_icon} {threat['type'].title()} ({threat['severity']})")
            print(f"     Description: {threat['description']}")
            print(f"     Threat Score: {threat.get('threat_score', 0):.2f}")
            print(f"     Timestamp: {threat['timestamp']}")
            if 'indicators' in threat:
                print(f"     Indicators: {', '.join(threat['indicators'])}")
    else:
        print("  ℹ️  No active threats detected yet")
    
    print("\n" + "="*60)
    print("  ✅ Threat Intelligence Testing Complete!")
    print("="*60)

def test_through_streamlit_ui():
    """Guide for testing through Streamlit UI"""
    print_header("Testing Through Streamlit UI")
    
    print("""
📋 Step-by-Step Guide:
    
1. 🚀 Start the Streamlit Application:
   python -m streamlit run streamlit_app.py

2. 🔍 Navigate to Threat Intelligence:
   - Open the sidebar
   - Click on "🛡️ Threat Intelligence" button

3. 📝 Test Text Analysis:
   - Enter suspicious text in the "Enter text to analyze for threats" field
   - Click "🔍 Analyze Text for Threats" button
   - View detected threats

4. 📊 View Threat Intelligence Summary:
   - Check "Active Threats" metric
   - Check "Average Threat Score" metric
   - Check "Active Feeds" metric
   - Review threat categories

5. 💡 View Recommended Actions:
   - Scroll down to see recommended actions
   - Actions are prioritized by severity

6. 🔄 Test with Different Texts:
   Try these test cases:
   
   Phishing:
   - "urgent verify your account immediately"
   - "click here to verify your payment"
   - "your account has been suspended"
   
   Social Engineering:
   - "trust me, I'm from the bank"
   - "authority figure requesting information"
   
   Malware:
   - "download this file immediately"
   - "install this software now"

7. 📈 Monitor Real-Time Updates:
   - Analyze multiple texts
   - Check how threat summary updates
   - Observe threat categories grow
   """)

def test_scenarios():
    """Test with realistic fraud scenarios"""
    print_header("Realistic Fraud Scenarios Testing")
    
    tis = ThreatIntelligenceSystem()
    
    scenarios = [
        {
            "name": "Phishing Email",
            "text": "URGENT: Your account has been suspended. Click here to verify immediately: http://fake-bank.com/verify"
        },
        {
            "name": "Voice Spoofing Warning",
            "text": "We received a call from someone claiming to be from your bank asking for verification"
        },
        {
            "name": "Suspicious Transaction",
            "text": "Unusual transaction detected. Verify your account details and payment information"
        },
        {
            "name": "Social Engineering Attempt",
            "text": "Trust me, I'm calling from customer service. I need your account number to verify"
        }
    ]
    
    print("\n🎭 Testing Realistic Fraud Scenarios:\n")
    
    for scenario in scenarios:
        print(f"Scenario: {scenario['name']}")
        print(f"Text: '{scenario['text']}'")
        threats = tis.analyze_text_for_threats(scenario['text'])
        
        if threats:
            print(f"✅ Threats Detected: {len(threats)}")
            for threat in threats:
                print(f"   - {threat['type']} ({threat['severity']})")
        else:
            print("ℹ️  No threats detected")
        
        print()
    
    # Show final summary
    summary = tis.get_threat_intelligence_summary()
    print(f"\n📊 Final Summary:")
    print(f"   Total Threats: {summary['total_active_threats']}")
    print(f"   Average Score: {summary['average_threat_score']:.2f}")
    print(f"   Categories: {len(summary['threat_categories'])}")

if __name__ == "__main__":
    print("\n" + "🔒"*30)
    print("  VOXCRYPT Threat Intelligence Testing Suite")
    print("🔒"*30)
    
    # Run comprehensive tests
    test_threat_intelligence()
    
    print("\n")
    test_scenarios()
    
    print("\n")
    test_through_streamlit_ui()
    
    print("\n" + "="*60)
    print("  🎉 All Tests Complete!")
    print("="*60)
    print("\n💡 Tips:")
    print("   - Run tests multiple times to see threat accumulation")
    print("   - Check threat summary after each test")
    print("   - Try combining multiple threat indicators in one text")
    print("   - Monitor how threat categories change over time")
    print("\n")
