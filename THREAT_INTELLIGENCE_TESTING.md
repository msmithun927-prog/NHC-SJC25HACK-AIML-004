# 🔒 VOXCRYPT Threat Intelligence Testing Guide

## Quick Start

### Method 1: Python Script Testing
```bash
python test_threat_intelligence_guide.py
```

### Method 2: Streamlit UI Testing
1. Start Streamlit: `python -m streamlit run streamlit_app.py`
2. Open sidebar → Click "🛡️ Threat Intelligence"
3. Enter text → Click "🔍 Analyze Text for Threats"

---

## 🧪 Test Cases

### Phishing Detection
Try these texts:
- `"urgent verify your account immediately"`
- `"click here to verify your payment"`
- `"your account has been suspended, verify now"`
- `"immediate action required"`

**Expected Result**: High severity phishing threats detected

### Social Engineering Detection
Try these texts:
- `"trust me, I'm from the bank"`
- `"I need your help to verify"`
- `"authority figure requesting information"`

**Expected Result**: Medium severity social engineering threats detected

### Financial Fraud Detection
Try these texts:
- `"click here to verify your payment"`
- `"unusual transaction detected, verify account details"`
- `"suspicious payment, verify immediately"`

**Expected Result**: Critical severity financial fraud threats detected

### Voice Spoofing Detection
Try these texts:
- `"we received a call from someone claiming to be from your bank"`
- `"voice verification required"`
- `"trust me, I'm calling from customer service"`

**Expected Result**: Medium severity voice spoofing threats detected

---

## 📊 What to Check

### 1. Threat Detection
- ✅ Threats are detected correctly
- ✅ Threat severity matches threat type
- ✅ Threat descriptions are clear

### 2. Threat Intelligence Summary
- ✅ Active Threats count matches detected threats
- ✅ Average Threat Score is calculated correctly
- ✅ Active Feeds show 3/4 (realistic data)
- ✅ Threat Categories are properly categorized

### 3. Threat Feeds
- ✅ VOXCRYPT Internal Feed is active
- ✅ CISA Threat Feed is active
- ✅ Community Security Reports is active
- ✅ External Threat Intelligence is inactive

### 4. Recommended Actions
- ✅ Actions are prioritized by severity
- ✅ Actions match threat types detected
- ✅ Reasons are clear and actionable

---

## 🔍 Verification Checklist

After running tests, verify:

- [ ] Threats are detected when suspicious text is entered
- [ ] Threat summary updates after each analysis
- [ ] Active Threats count increases with each detection
- [ ] Threat categories are properly assigned
- [ ] Threat scores are between 0.0 and 1.0
- [ ] Recommended actions are relevant
- [ ] Threat feeds show realistic data
- [ ] No duplicate threats are added

---

## 🐛 Troubleshooting

### Issue: No threats detected
**Solution**: Check if text contains threat indicators (urgent, verify, click, etc.)

### Issue: Summary shows 0 threats
**Solution**: This was fixed! Detected threats are now automatically added to active threats list.

### Issue: Threat feeds showing 0/0
**Solution**: Fixed! Threat feeds are now initialized with realistic data.

### Issue: Inconsistent threat counts
**Solution**: Refresh the page or re-run the analysis to see updated counts.

---

## 📈 Advanced Testing

### Test Threat Accumulation
Run multiple analyses to see how threats accumulate:
```python
from src.threat_intelligence_system import ThreatIntelligenceSystem

tis = ThreatIntelligenceSystem()

# Analyze multiple texts
texts = [
    "urgent verify account",
    "click here to verify",
    "trust me I'm from bank"
]

for text in texts:
    threats = tis.analyze_text_for_threats(text)
    summary = tis.get_threat_intelligence_summary()
    print(f"Text: {text}")
    print(f"Threats: {summary['total_active_threats']}\n")
```

### Test Threat Categories
Monitor how threat categories change:
```python
summary = tis.get_threat_intelligence_summary()
print(f"Categories: {summary['threat_categories']}")
```

### Test Threat Scores
Check threat score distribution:
```python
for threat in tis.active_threats:
    print(f"{threat['type']}: {threat.get('threat_score', 0):.2f}")
```

---

## 🎯 Expected Results

After running comprehensive tests:
- ✅ 10+ threats detected
- ✅ Average threat score: 0.4-0.6
- ✅ 3/4 active feeds
- ✅ Multiple threat categories
- ✅ Severity distribution: High > Medium > Critical
- ✅ Recommended actions generated

---

## 💡 Tips

1. **Combine Threats**: Use texts with multiple threat indicators to test detection of multiple threat types
2. **Monitor Trends**: Check threat trend direction (increasing/stable/decreasing)
3. **Check Categories**: Verify threats are categorized correctly (Social Engineering, Malware, etc.)
4. **Review Actions**: Ensure recommended actions are relevant to detected threats
5. **Test Edge Cases**: Try empty text, normal text, and borderline suspicious text

---

## 📝 Notes

- Threats are stored in memory and persist during the session
- Old threats (>7 days) are automatically cleaned up
- Maximum 50 active threats are kept to prevent memory issues
- Threat scores are calculated based on indicators found
- Each threat has a unique ID to prevent duplicates

---

**Last Updated**: 2025-10-29
**Status**: ✅ All Tests Passing
