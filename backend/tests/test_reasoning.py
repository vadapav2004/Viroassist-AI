from app.reasoning.engine import ClinicalReasoningEngine


engine = ClinicalReasoningEngine()

question = """
Based on the patient's report, what condition is most strongly suggested,
what evidence supports it, and what warning signs should be monitored?
"""

response = engine.answer(question)

print("\n===== VIROASSIST RESPONSE =====\n")
print(response)
