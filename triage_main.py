from triage_system import TriageSystem

# Test patient data
patients = [
    ("Sofia", 5),
    ("Bob", 2),
    ("Charlie", 4),
    ("Diana", 3),
    ("Eli", 1),
    ("Tom", 4),
    ("Alice", 5),
    ("Rachel", 4)
]

# Initialize triage system
triage = TriageSystem()
for name, severity in patients:
    triage.AddPatient(name, severity)

# Process patients
print("Processing patients:")
while not triage.IsEmpty():
    name, sev = triage.ProcessNext()
    print(f"Now treating: {name} (Severity {sev})")
