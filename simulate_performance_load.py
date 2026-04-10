import os
import django
import random
from django.utils import timezone

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diagnosis_project.settings')
django.setup()

from django.contrib.auth.models import User
from diagnosis_app.models import DiagnosisCase, PredictionResult

def simulate_load(count=100):
    print(f"🚀 Starting performance simulation: Generating {count} cases...")
    
    # Get or create a test doctor
    doctor, created = User.objects.get_or_create(username='perf_doctor')
    if created:
        doctor.set_password('password')
        doctor.save()
        from diagnosis_app.models import UserProfile
        profile = doctor.userprofile
        profile.role = 'DOCTOR'
        profile.save()
        print(f"✅ Created performance test doctor: {doctor.username}")

    diseases = ['DIABETES', 'HEART', 'KIDNEY', 'LIVER']
    labels = ["مصاب", "غير مصاب"]
    
    cases_to_create = []
    for i in range(count):
        disease = random.choice(diseases)
        case = DiagnosisCase(
            doctor=doctor,
            patient_name=f"Patient {i+1000}",
            patient_age=random.randint(20, 90),
            patient_gender=random.choice(['1', '0']),
            disease_type=disease,
            input_data={"simulated": True, "load_test": True},
            created_at=timezone.now()
        )
        cases_to_create.append(case)
    
    # Bulk create cases
    created_cases = DiagnosisCase.objects.bulk_create(cases_to_create)
    print(f"✅ Bulk created {len(created_cases)} DiagnosisCase records.")

    # Create results for them
    results_to_create = []
    for case in created_cases:
        prob = random.uniform(10, 95)
        result = PredictionResult(
            case=case,
            prediction_label=random.choice(labels),
            prediction_probability=prob
        )
        results_to_create.append(result)
    
    PredictionResult.objects.bulk_create(results_to_create)
    print(f"✅ Bulk created {len(results_to_create)} PredictionResult records.")
    print("🏁 Simulation complete. System ready for performance profiling.")

if __name__ == "__main__":
    simulate_load(120)
