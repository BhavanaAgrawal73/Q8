"""
E-commerce Retention Analysis - 2024
Contact: 21f2000670@ds.study.iitm.ac.in
"""

import matplotlib.pyplot as plt

# Quarterly data
quarters = ["Q1", "Q2", "Q3", "Q4"]
rates = [69.44, 68.46, 76.71, 75.77]
industry_target = 85.0

# Average
avg = round(sum(rates) / len(rates), 2)

# Plot trend
plt.plot(quarters, rates, marker="o", label="Retention Rate")
plt.axhline(industry_target, linestyle="--", color="r", label="Industry Target (85)")
plt.title("Customer Retention Rate – 2024")
plt.xlabel("Quarter")
plt.ylabel("Retention Rate")
plt.legend()
plt.savefig("trend.png")
plt.close()

# Plot gap
gaps = [industry_target - r for r in rates]
plt.bar(quarters, gaps, color="orange")
plt.title("Gap to Industry Target (85)")
plt.xlabel("Quarter")
plt.ylabel("Points Below Target")
plt.savefig("gap.png")
plt.close()

# Data story (README-style)
story = f"""
# Customer Retention Performance – 2024

**Verification Email:** 21f2000670@ds.study.iitm.ac.in

- Average retention: **{avg}** vs. industry target **85**
- Weak H1 (Q1 {rates[0]}, Q2 {rates[1]}), recovery in H2 (Q3 {rates[2]}, Q4 {rates[3]})
- Gap to target: needs +{industry_target - avg:.2f} uplift (~{(industry_target - avg)/avg*100:.2f}% improvement)

## Key Insight
Retention improved in H2 but still **below industry benchmark** → risk to CLV and long-term growth.

## Recommendation
Implement **targeted retention campaigns**:
1. Better onboarding nudges
2. Win-back for dormant users
3. Loyalty tiers & personalization

## Visuals
- trend.png (quarterly trend + benchmark)
- gap.png (gap to target by quarter)
"""

print(story)

