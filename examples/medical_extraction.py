"""
Medical Text Extraction with LangExtract
Demonstrates extraction of medical information from clinical notes and reports.
Shows the library's capabilities in healthcare applications.
"""

import os
import json
from dotenv import load_dotenv
from langextract import extract

# Load environment variables
load_dotenv()

def clinical_note_extraction():
    """Extract structured medical information from clinical notes."""
    
    # Sample clinical note
    clinical_text = """
    PATIENT: John Smith, DOB: 03/15/1965, MRN: 123456789
    DATE OF SERVICE: 08/15/2025
    PROVIDER: Dr. Sarah Johnson, MD - Internal Medicine
    
    CHIEF COMPLAINT:
    Patient presents with chest pain and shortness of breath for the past 3 days.
    
    HISTORY OF PRESENT ILLNESS:
    58-year-old male with a history of hypertension and diabetes mellitus type 2 
    presents with acute onset chest pain. Pain is substernal, 7/10 intensity, 
    radiating to left arm. Associated with diaphoresis and nausea. No alleviating factors.
    
    PAST MEDICAL HISTORY:
    - Hypertension (diagnosed 2010)
    - Type 2 Diabetes Mellitus (diagnosed 2015)
    - Hyperlipidemia
    - Former smoker (quit 2018, 30 pack-year history)
    
    MEDICATIONS:
    - Lisinopril 10mg daily
    - Metformin 1000mg twice daily
    - Atorvastatin 40mg daily
    - Aspirin 81mg daily
    
    ALLERGIES:
    Penicillin (rash)
    
    VITAL SIGNS:
    BP: 165/95 mmHg
    HR: 102 bpm
    RR: 22/min
    O2 Sat: 94% on room air
    Temp: 98.6°F
    
    PHYSICAL EXAMINATION:
    General: Patient appears anxious and diaphoretic
    Cardiovascular: Tachycardic, regular rhythm, no murmurs
    Pulmonary: Bilateral crackles at bases
    
    ASSESSMENT AND PLAN:
    Acute coronary syndrome, likely STEMI. Patient will be admitted to CCU.
    1. Cardiology consult
    2. Cardiac catheterization
    3. Serial troponins and ECGs
    4. Heparin protocol
    5. Beta-blocker when stable
    
    DISCHARGE MEDICATIONS (when stable):
    - Clopidogrel 75mg daily
    - Metoprolol 50mg twice daily
    - Continue current medications
    """
    
    # Medical extraction schema
    medical_schema = [
        {
            "patient_info": {
                "name": "Jane Doe",
                "dob": "01/20/1980",
                "mrn": "987654321",
                "age": "43"
            },
            "visit_info": {
                "date_of_service": "2025-08-10",
                "provider": "Dr. Michael Chen, MD",
                "specialty": "Cardiology"
            },
            "chief_complaint": "Chest pain and difficulty breathing",
            "symptoms": [
                "chest pain",
                "shortness of breath",
                "nausea"
            ],
            "symptom_details": {
                "pain_intensity": "8/10",
                "duration": "2 days",
                "location": "substernal",
                "radiation": "left arm"
            },
            "medical_history": [
                "hypertension",
                "diabetes type 2",
                "hyperlipidemia"
            ],
            "medications": [
                {
                    "name": "Lisinopril",
                    "dose": "5mg",
                    "frequency": "daily"
                },
                {
                    "name": "Metformin",
                    "dose": "500mg",
                    "frequency": "twice daily"
                }
            ],
            "allergies": [
                {
                    "allergen": "Sulfa",
                    "reaction": "rash"
                }
            ],
            "vital_signs": {
                "blood_pressure": "140/90 mmHg",
                "heart_rate": "85 bpm",
                "respiratory_rate": "18/min",
                "oxygen_saturation": "98%",
                "temperature": "99.1°F"
            },
            "physical_exam_findings": [
                "regular heart rhythm",
                "clear lungs",
                "no edema"
            ],
            "diagnosis": "Acute myocardial infarction",
            "treatment_plan": [
                "cardiology consultation",
                "cardiac catheterization",
                "medication adjustment"
            ],
            "discharge_medications": [
                {
                    "name": "Aspirin",
                    "dose": "81mg",
                    "frequency": "daily"
                }
            ]
        }
    ]
    
    print("🏥 Medical Document Analysis")
    print("=" * 50)
    print(f"📋 Processing clinical note ({len(clinical_text)} characters)")
    
    try:
        # Extract medical information
        results = extract(
            text=clinical_text,
            schema=medical_schema,
            model="gemini-1.5-flash",
            api_key=os.getenv("GOOGLE_API_KEY")
        )
        
        print("\n✅ Medical extraction completed!")
        
        # Display results in medical format
        for i, result in enumerate(results, 1):
            print(f"\n--- Clinical Data Extraction {i} ---")
            
            # Patient information
            if 'patient_info' in result:
                print(f"\n👤 Patient Information:")
                for key, value in result['patient_info'].items():
                    print(f"  {key.replace('_', ' ').title()}: {value}")
            
            # Visit details
            if 'visit_info' in result:
                print(f"\n📅 Visit Information:")
                for key, value in result['visit_info'].items():
                    print(f"  {key.replace('_', ' ').title()}: {value}")
            
            # Clinical presentation
            if 'chief_complaint' in result:
                print(f"\n🩺 Chief Complaint: {result['chief_complaint']}")
            
            if 'symptoms' in result:
                print(f"\n📝 Symptoms:")
                for symptom in result['symptoms']:
                    print(f"  • {symptom}")
            
            # Vital signs
            if 'vital_signs' in result:
                print(f"\n🌡️ Vital Signs:")
                for vital, value in result['vital_signs'].items():
                    print(f"  {vital.replace('_', ' ').title()}: {value}")
            
            # Medical history
            if 'medical_history' in result:
                print(f"\n📖 Medical History:")
                for condition in result['medical_history']:
                    print(f"  • {condition}")
            
            # Current medications
            if 'medications' in result:
                print(f"\n💊 Current Medications:")
                for med in result['medications']:
                    if isinstance(med, dict):
                        print(f"  • {med.get('name', 'Unknown')} {med.get('dose', '')} {med.get('frequency', '')}")
                    else:
                        print(f"  • {med}")
            
            # Allergies
            if 'allergies' in result:
                print(f"\n⚠️  Allergies:")
                for allergy in result['allergies']:
                    if isinstance(allergy, dict):
                        print(f"  • {allergy.get('allergen', 'Unknown')} - {allergy.get('reaction', 'Unknown reaction')}")
                    else:
                        print(f"  • {allergy}")
            
            # Diagnosis and treatment
            if 'diagnosis' in result:
                print(f"\n🔍 Diagnosis: {result['diagnosis']}")
            
            if 'treatment_plan' in result:
                print(f"\n📋 Treatment Plan:")
                for treatment in result['treatment_plan']:
                    print(f"  • {treatment}")
        
        # Save medical results
        output_file = "output/medical_extraction_results.json"
        with open(output_file, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n💾 Medical data saved to {output_file}")
        
        return results
        
    except Exception as e:
        print(f"❌ Error during medical extraction: {str(e)}")
        return None

def medication_extraction_example():
    """Focused extraction of medication information."""
    
    medication_text = """
    MEDICATION RECONCILIATION - Updated 08/15/2025
    
    Patient: Mary Williams (DOB: 07/22/1955)
    
    CURRENT MEDICATIONS:
    1. Amlodipine 5mg tablet - Take 1 tablet by mouth daily for blood pressure
    2. Simvastatin 20mg tablet - Take 1 tablet by mouth at bedtime for cholesterol
    3. Gabapentin 300mg capsule - Take 1 capsule by mouth three times daily for neuropathy
    4. Insulin glargine 100 units/mL - Inject 25 units subcutaneously at bedtime
    5. Metformin ER 1000mg tablet - Take 1 tablet by mouth twice daily with meals
    
    RECENTLY DISCONTINUED:
    - Hydrochlorothiazide 25mg (discontinued due to hyponatremia)
    - Tramadol 50mg (discontinued due to dizziness)
    
    NEW PRESCRIPTIONS:
    - Lisinopril 10mg tablet - Start 1 tablet daily, may increase to 20mg
    - Pregabalin 75mg capsule - Replace gabapentin, take twice daily
    
    ALLERGIES:
    - Sulfa drugs: Stevens-Johnson syndrome
    - Codeine: severe nausea and vomiting
    """
    
    medication_schema = [
        {
            "patient_name": "John Smith",
            "current_medications": [
                {
                    "medication_name": "Lisinopril",
                    "strength": "10mg",
                    "form": "tablet",
                    "dosage": "1 tablet",
                    "route": "by mouth",
                    "frequency": "daily",
                    "indication": "blood pressure"
                }
            ],
            "discontinued_medications": [
                {
                    "medication_name": "Aspirin",
                    "reason": "GI bleeding risk"
                }
            ],
            "new_prescriptions": [
                {
                    "medication_name": "Atorvastatin",
                    "strength": "40mg",
                    "instructions": "Take at bedtime"
                }
            ],
            "drug_allergies": [
                {
                    "allergen": "Penicillin",
                    "reaction": "rash"
                }
            ]
        }
    ]
    
    print("\n💊 Medication Extraction Analysis")
    print("=" * 50)
    
    try:
        results = extract(
            text=medication_text,
            schema=medication_schema,
            model="gemini-1.5-flash",
            api_key=os.getenv("GOOGLE_API_KEY")
        )
        
        print("✅ Medication extraction completed!")
        
        for result in results:
            if 'current_medications' in result:
                print(f"\n💊 Current Medications:")
                for med in result['current_medications']:
                    name = med.get('medication_name', 'Unknown')
                    strength = med.get('strength', '')
                    frequency = med.get('frequency', '')
                    indication = med.get('indication', '')
                    print(f"  • {name} {strength} - {frequency} for {indication}")
            
            if 'new_prescriptions' in result:
                print(f"\n🆕 New Prescriptions:")
                for med in result['new_prescriptions']:
                    name = med.get('medication_name', 'Unknown')
                    instructions = med.get('instructions', '')
                    print(f"  • {name} - {instructions}")
        
        return results
        
    except Exception as e:
        print(f"❌ Medication extraction error: {str(e)}")
        return None

if __name__ == "__main__":
    print("🏥 LangExtract Medical Analysis")
    print("Demonstrating healthcare applications")
    print("=" * 60)
    
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Please set your GOOGLE_API_KEY in the .env file")
    else:
        # Run clinical note extraction
        clinical_results = clinical_note_extraction()
        
        if clinical_results:
            # Run medication extraction
            medication_results = medication_extraction_example()
            
            print("\n🎉 Medical analysis completed!")
            print("\n🏥 Healthcare use cases:")
            print("  • Clinical note structuring")
            print("  • Medication reconciliation")
            print("  • Adverse event extraction")
            print("  • Lab result parsing")
            print("  • Insurance claim processing")
            print("  • Medical coding assistance")
