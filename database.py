import sqlite3

DATABASE_NAME = "data/health_data.db"

def create_database():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id TEXT,
            age INTEGER,
            village TEXT,
            village_id TEXT,
            asha_id TEXT,
            pregnant TEXT,
            cycle_regular TEXT,
            cycle_length INTEGER,
            skipped_periods TEXT,
            heavy_bleeding TEXT,
            excess_hair TEXT,
            acne TEXT,
            hair_thinning TEXT,
            acanthosis TEXT,
            hemoglobin REAL,
            fatigue TEXT,
            dizziness TEXT,
            breathlessness TEXT
        )
    """)

    connection.commit()
    connection.close()

def get_all_patients():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM patients")

    patients = cursor.fetchall()

    connection.close()

    return patients

def save_patient(data):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO patients (
            patient_id,
            aadhaar,
            age,
            village,
            village_id,
            asha_id,
            pregnant,
            cycle_regular,
            cycle_length,
            skipped_periods,
            heavy_bleeding,
            excess_hair,
            acne,
            hair_thinning,
            acanthosis,
            hemoglobin,
            fatigue,
            dizziness,
            breathlessness
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["patient_id"],
        data["aadhaar"],
        data["age"],
        data["village"],
        data["village_id"],
        data["asha_id"],
        data["pregnant"],
        data["cycle_regular"],
        data["cycle_length"],
        data["skipped_periods"],
        data["heavy_bleeding"],
        data["excess_hair"],
        data["acne"],
        data["hair_thinning"],
        data["acanthosis"],
        data["hemoglobin"],
        data["fatigue"],
        data["dizziness"],
        data["breathlessness"]
    ))

    connection.commit()
    connection.close()

def save_patient(data):
    connection = sqlite3.connect(DATABASE_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO patients (
            patient_id,
            aadhaar,
            age,
            village,
            village_id,
            asha_id,
            pregnant,
            cycle_regular,
            cycle_length,
            skipped_periods,
            heavy_bleeding,
            excess_hair,
            acne,
            hair_thinning,
            acanthosis,
            hemoglobin,
            fatigue,
            dizziness,
            breathlessness
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["patient_id"],
        data["aadhaar"],
        data["age"],
        data["village"],
        data["village_id"],
        data["asha_id"],
        data["pregnant"],
        data["cycle_regular"],
        data["cycle_length"],
        data["skipped_periods"],
        data["heavy_bleeding"],
        data["excess_hair"],
        data["acne"],
        data["hair_thinning"],
        data["acanthosis"],
        data["hemoglobin"],
        data["fatigue"],
        data["dizziness"],
        data["breathlessness"]
    ))

    connection.commit()
    connection.close()



def add_demo_patients():

    demo_patients = [
    
    {
        "patient_id": "sitara",
        "age": 21,
        "village": "anna nagar",
        "village_id": "V004",
        "asha_id": "ASHA010",
        "pregnant": "No",
        "cycle_regular": "No",
        "cycle_length": 45,
        "skipped_periods": "Yes",
        "heavy_bleeding": "No",
        "excess_hair": "Yes",
        "acne": "Yes",
        "hair_thinning": "No",
        "acanthosis": "Yes",
        "hemoglobin": 9.2,
        "fatigue": "Yes",
        "dizziness": "Yes",
        "breathlessness": "No",
        "aadhaar": "XXXX XXXX 1001",
        "followup_date": "2026-10-07",
        "followup_status": "Pending",
        "asha_notes": "Irregular cycles and fatigue reported. Follow-up recommended.",
        "doctor_visit_date": "2026-10-08",
        "doctor_report": "Clinical evaluation recommended for menstrual irregularity and low Hb.",
        "medicines": "Iron and folic acid",
        "medicine_instructions": "As prescribed by doctor",
        "next_doctor_followup": "2026-11-08",
        "doctor_notes": "Monitor Hb and menstrual pattern."
    },

    {
        "patient_id": "sasha",
        "age": 24,
        "village": "mylapore",
        "village_id": "V006",
        "asha_id": "ASHA016",
        "pregnant": "No",
        "cycle_regular": "Yes",
        "cycle_length": 29,
        "skipped_periods": "No",
        "heavy_bleeding": "No",
        "excess_hair": "No",
        "acne": "No",
        "hair_thinning": "No",
        "acanthosis": "No",
        "hemoglobin": 12.8,
        "fatigue": "No",
        "dizziness": "No",
        "breathlessness": "No",
        "aadhaar": "XXXX XXXX 1002",
        "followup_date": "2026-10-10",
        "followup_status": "Completed",
        "asha_notes": "Routine screening completed. No major concerns reported.",
        "doctor_visit_date": "2026-10-10",
        "doctor_report": "Routine health review. No immediate concerns.",
        "medicines": "None",
        "medicine_instructions": "No medication prescribed.",
        "next_doctor_followup": "2027-01-10",
        "doctor_notes": "Continue routine monitoring."
    },

    {
        "patient_id": "nishika",
        "age": 27,
        "village": "ramapuram",
        "village_id": "V002",
        "asha_id": "ASHA004",
        "pregnant": "No",
        "cycle_regular": "No",
        "cycle_length": 50,
        "skipped_periods": "Yes",
        "heavy_bleeding": "Yes",
        "excess_hair": "Yes",
        "acne": "Yes",
        "hair_thinning": "Yes",
        "acanthosis": "Yes",
        "hemoglobin": 8.5,
        "fatigue": "Yes",
        "dizziness": "Yes",
        "breathlessness": "Yes",
        "aadhaar": "XXXX XXXX 1003",
        "followup_date": "2026-10-06",
        "followup_status": "Pending",
        "asha_notes": "Multiple symptoms with low Hb. Priority follow-up required.",
        "doctor_visit_date": "",
        "doctor_report": "",
        "medicines": "",
        "medicine_instructions": "",
        "next_doctor_followup": "",
        "doctor_notes": "Doctor consultation pending."
    },

    {
        "patient_id": "shalini",
        "age": 19,
        "village": "velachery",
        "village_id": "V003",
        "asha_id": "ASHA007",
        "pregnant": "No",
        "cycle_regular": "No",
        "cycle_length": 38,
        "skipped_periods": "Yes",
        "heavy_bleeding": "No",
        "excess_hair": "Yes",
        "acne": "No",
        "hair_thinning": "No",
        "acanthosis": "No",
        "hemoglobin": 11.5,
        "fatigue": "Yes",
        "dizziness": "No",
        "breathlessness": "No",
        "aadhaar": "XXXX XXXX 1004",
        "followup_date": "2026-10-12",
        "followup_status": "Pending",
        "asha_notes": "Irregular cycle and fatigue reported.",
        "doctor_visit_date": "",
        "doctor_report": "",
        "medicines": "",
        "medicine_instructions": "",
        "next_doctor_followup": "",
        "doctor_notes": ""
    },

    {
        "patient_id": "jennifer",
        "age": 32,
        "village": "guindy",
        "village_id": "V001",
        "asha_id": "ASHA001",
        "pregnant": "No",
        "cycle_regular": "Yes",
        "cycle_length": 30,
        "skipped_periods": "No",
        "heavy_bleeding": "Yes",
        "excess_hair": "No",
        "acne": "No",
        "hair_thinning": "No",
        "acanthosis": "No",
        "hemoglobin": 10.2,
        "fatigue": "Yes",
        "dizziness": "Yes",
        "breathlessness": "No",
        "aadhaar": "XXXX XXXX 1005",
        "followup_date": "2026-10-09",
        "followup_status": "Completed",
        "asha_notes": "Heavy bleeding and mild anemia indicators observed.",
        "doctor_visit_date": "2026-10-09",
        "doctor_report": "Low Hb observed. Further monitoring advised.",
        "medicines": "Iron supplement",
        "medicine_instructions": "As prescribed by doctor",
        "next_doctor_followup": "2026-11-09",
        "doctor_notes": "Repeat Hb test during next visit."
    },

    {
        "patient_id": "abirami",
        "age": 26,
        "village": "guindy",
        "village_id": "V001",
        "asha_id": "ASHA002",
        "pregnant": "No",
        "cycle_regular": "No",
        "cycle_length": 42,
        "skipped_periods": "Yes",
        "heavy_bleeding": "No",
        "excess_hair": "Yes",
        "acne": "Yes",
        "hair_thinning": "No",
        "acanthosis": "Yes",
        "hemoglobin": 12.1,
        "fatigue": "No",
        "dizziness": "No",
        "breathlessness": "No",
        "aadhaar": "XXXX XXXX 1006",
        "followup_date": "2026-10-15",
        "followup_status": "Pending",
        "asha_notes": "Irregular cycle with PCOS-associated symptoms.",
        "doctor_visit_date": "",
        "doctor_report": "",
        "medicines": "",
        "medicine_instructions": "",
        "next_doctor_followup": "",
        "doctor_notes": ""
    },

    {
        "patient_id": "sanjana",
        "age": 35,
        "village": "adyar",
        "village_id": "V005",
        "asha_id": "ASHA013",
        "pregnant": "No",
        "cycle_regular": "Yes",
        "cycle_length": 28,
        "skipped_periods": "No",
        "heavy_bleeding": "Yes",
        "excess_hair": "No",
        "acne": "No",
        "hair_thinning": "No",
        "acanthosis": "No",
        "hemoglobin": 7.6,
        "fatigue": "Yes",
        "dizziness": "Yes",
        "breathlessness": "Yes",
        "aadhaar": "XXXX XXXX 1007",
        "followup_date": "2026-10-06",
        "followup_status": "Pending",
        "asha_notes": "Very low Hb with fatigue, dizziness and breathlessness. Urgent medical follow-up recommended.",
        "doctor_visit_date": "",
        "doctor_report": "",
        "medicines": "",
        "medicine_instructions": "",
        "next_doctor_followup": "",
        "doctor_notes": "Doctor consultation pending."
    },

    {
        "patient_id": "ayushi",
        "age": 22,
        "village": "ramapuram",
        "village_id": "V002",
        "asha_id": "ASHA005",
        "pregnant": "No",
        "cycle_regular": "No",
        "cycle_length": 47,
        "skipped_periods": "Yes",
        "heavy_bleeding": "No",
        "excess_hair": "Yes",
        "acne": "Yes",
        "hair_thinning": "Yes",
        "acanthosis": "No",
        "hemoglobin": 10.8,
        "fatigue": "Yes",
        "dizziness": "Yes",
        "breathlessness": "No",
        "aadhaar": "XXXX XXXX 1008",
        "followup_date": "2026-10-11",
        "followup_status": "Pending",
        "asha_notes": "Irregular cycles and multiple associated symptoms.",
        "doctor_visit_date": "",
        "doctor_report": "",
        "medicines": "",
        "medicine_instructions": "",
        "next_doctor_followup": "",
        "doctor_notes": ""
    }
]

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    for patient in demo_patients:

        cursor.execute(
            "SELECT id FROM patients WHERE patient_id = ?",
            (patient["patient_id"],)
        )

        existing = cursor.fetchone()

        if existing is None:
            cursor.execute("""
                INSERT INTO patients (
                patient_id,
                age,
                village,
                village_id,
                asha_id,
                pregnant,
                cycle_regular,
                cycle_length,
                skipped_periods,
                heavy_bleeding,
                excess_hair,
                acne,
                hair_thinning,
                acanthosis,
                hemoglobin,
                fatigue,
                dizziness,
                breathlessness,
                aadhaar,
                followup_date,
                followup_status,
                asha_notes,
                doctor_visit_date,
                doctor_report,
                medicines,
                medicine_instructions,
                next_doctor_followup,
                doctor_notes
            )
                
                VALUES ( ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                patient["patient_id"],
                patient["age"],
                patient["village"],
                patient["village_id"],
                patient["asha_id"],
                patient["pregnant"],
                patient["cycle_regular"],
                patient["cycle_length"],
                patient["skipped_periods"],
                patient["heavy_bleeding"],
                patient["excess_hair"],
                patient["acne"],
                patient["hair_thinning"],
                patient["acanthosis"],
                patient["hemoglobin"],
                patient["fatigue"],
                patient["dizziness"],
                patient["breathlessness"],
                patient["aadhaar"],
                patient["followup_date"],
                patient["followup_status"],
                patient["asha_notes"],
                patient["doctor_visit_date"],
                patient["doctor_report"],
                patient["medicines"],
                patient["medicine_instructions"],
                patient["next_doctor_followup"],
                patient["doctor_notes"]
            ))

    connection.commit()
    connection.close()

def update_demo_patient_details():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    demo_updates = {
        "sitara": (
            "XXXX XXXX 1001",
            "2026-10-07",
            "Pending",
            "Irregular cycles and fatigue reported.",
            "2026-10-08",
            "Clinical evaluation recommended for menstrual irregularity and low Hb.",
            "Iron and folic acid",
            "As prescribed by doctor",
            "2026-11-08",
            "Monitor Hb and menstrual pattern."
        ),

        "sasha": (
            "XXXX XXXX 1002",
            "2026-10-10",
            "Completed",
            "Routine screening completed. No major concerns reported.",
            "2026-10-10",
            "Routine health review. No immediate concerns.",
            "None",
            "No medication prescribed.",
            "2027-01-10",
            "Continue routine monitoring."
        ),

        "nishika": (
            "XXXX XXXX 1003",
            "2026-10-06",
            "Pending",
            "Multiple symptoms with low Hb. Priority follow-up required.",
            "",
            "",
            "",
            "",
            "",
            "Doctor consultation pending."
        ),

        "shalini": (
            "XXXX XXXX 1004",
            "2026-10-12",
            "Pending",
            "Irregular cycle and fatigue reported.",
            "",
            "",
            "",
            "",
            "",
            ""
        ),

        "jennifer": (
            "XXXX XXXX 1005",
            "2026-10-09",
            "Completed",
            "Heavy bleeding and mild anemia indicators observed.",
            "2026-10-09",
            "Low Hb observed. Further monitoring advised.",
            "Iron supplement",
            "As prescribed by doctor",
            "2026-11-09",
            "Repeat Hb test during next visit."
        ),

        "abirami": (
            "XXXX XXXX 1006",
            "2026-10-15",
            "Pending",
            "Irregular cycle with PCOS-associated symptoms.",
            "",
            "",
            "",
            "",
            "",
            ""
        ),

        "sanjana": (
            "XXXX XXXX 1007",
            "2026-10-06",
            "Pending",
            "Very low Hb with fatigue, dizziness and breathlessness. Urgent medical follow-up recommended.",
            "",
            "",
            "",
            "",
            "",
            "Doctor consultation pending."
        ),

        "ayushi": (
            "XXXX XXXX 1008",
            "2026-10-11",
            "Pending",
            "Irregular cycles and multiple associated symptoms.",
            "",
            "",
            "",
            "",
            "",
            ""
        )
    }

    for patient_id, details in demo_updates.items():

        cursor.execute("""
            UPDATE patients
            SET
                aadhaar = ?,
                followup_date = ?,
                followup_status = ?,
                asha_notes = ?,
                doctor_visit_date = ?,
                doctor_report = ?,
                medicines = ?,
                medicine_instructions = ?,
                next_doctor_followup = ?,
                doctor_notes = ?
            WHERE patient_id = ?
        """, (
            details[0],
            details[1],
            details[2],
            details[3],
            details[4],
            details[5],
            details[6],
            details[7],
            details[8],
            details[9],
            patient_id
        ))

    connection.commit()
    connection.close()
    
def remove_duplicate_demo_data():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM patients
        WHERE id NOT IN (
            SELECT MIN(id)
            FROM patients
            GROUP BY patient_id
        )
    """)

    connection.commit()
    connection.close()

def update_database():

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    columns = [
        ("aadhaar", "TEXT"),
        ("village_id", "TEXT"),
        ("asha_id", "TEXT"),
        ("asha_worker", "TEXT"),
        ("followup_date", "TEXT"),
        ("followup_status", "TEXT"),
        ("asha_notes", "TEXT"),
        ("doctor_visit_date", "TEXT"),
        ("doctor_report", "TEXT"),
        ("medicines", "TEXT"),
        ("medicine_instructions", "TEXT"),
        ("next_doctor_followup", "TEXT"),
        ("doctor_notes", "TEXT")
    ]

    for column_name, column_type in columns:

        cursor.execute("PRAGMA table_info(patients)")
        existing_columns = [row[1] for row in cursor.fetchall()]

        if column_name not in existing_columns:
            cursor.execute(
                f"ALTER TABLE patients ADD COLUMN {column_name} {column_type}"
            )

    connection.commit()
    connection.close()

def create_villages_table():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS villages (
            village_id TEXT PRIMARY KEY,
            village_name TEXT NOT NULL,
            district TEXT,
            state TEXT
        )
    """)

    connection.commit()
    connection.close()


def add_demo_villages():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    villages = [
        ("V001", "Guindy", "Chennai", "Tamil Nadu"),
        ("V002", "Ramapuram", "Chennai", "Tamil Nadu"),
        ("V003", "Velachery", "Chennai", "Tamil Nadu"),
        ("V004", "Anna Nagar", "Chennai", "Tamil Nadu"),
        ("V005", "Adyar", "Chennai", "Tamil Nadu"),
        ("V006", "Mylapore", "Chennai", "Tamil Nadu")
    ]

    for village_id, village_name, district, state in villages:
        cursor.execute("""
            INSERT OR IGNORE INTO villages
            (village_id, village_name, district, state)
            VALUES (?, ?, ?, ?)
        """, (
            village_id,
            village_name,
            district,
            state
        ))

    connection.commit()
    connection.close()


def create_asha_workers_table():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS asha_workers (
            asha_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            village_id TEXT NOT NULL,
            FOREIGN KEY (village_id)
            REFERENCES villages(village_id)
        )
    """)

    connection.commit()
    connection.close()


def add_demo_asha_workers():
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    workers = [
        ("ASHA001", "Priya", "priya", "priya123", "V001"),
        ("ASHA002", "Anitha", "anitha", "anitha123", "V001"),
        ("ASHA003", "Kavitha", "kavitha", "kavitha123", "V001"),

        ("ASHA004", "Meena", "meena", "meena123", "V002"),
        ("ASHA005", "Lakshmi", "lakshmi", "lakshmi123", "V002"),
        ("ASHA006", "Revathi", "revathi", "revathi123", "V002"),

        ("ASHA007", "Divya", "divya", "divya123", "V003"),
        ("ASHA008", "Nandhini", "nandhini", "nandhini123", "V003"),
        ("ASHA009", "Swetha", "swetha", "swetha123", "V003"),

        ("ASHA010", "Pavithra", "pavithra", "pavithra123", "V004"),
        ("ASHA011", "Keerthana", "keerthana", "keerthana123", "V004"),
        ("ASHA012", "Sangeetha", "sangeetha", "sangeetha123", "V004"),

        ("ASHA013", "Asha", "asha", "asha123", "V005"),
        ("ASHA014", "Harini", "harini", "harini123", "V005"),
        ("ASHA015", "Shobana", "shobana", "shobana123", "V005"),

        ("ASHA016", "Janani", "janani", "janani123", "V006"),
        ("ASHA017", "Deepa", "deepa", "deepa123", "V006"),
        ("ASHA018", "Revathi2", "revathi2", "revathi2123", "V006")
    ]

    for asha_id, name, username, password, village_id in workers:
        cursor.execute("""
            INSERT OR IGNORE INTO asha_workers
            (asha_id, name, username, password, village_id)
            VALUES (?, ?, ?, ?, ?)
        """, (
            asha_id,
            name,
            username,
            password,
            village_id
        ))

    connection.commit()
    connection.close()


def verify_asha_login(username, password):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            asha_id,
            name,
            username,
            village_id
        FROM asha_workers
        WHERE username = ?
        AND password = ?
    """, (
        username,
        password
    ))

    worker = cursor.fetchone()

    connection.close()

    return worker

def get_patients_for_asha(asha_id, village_id):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
        WHERE village_id = ?
    """, (village_id,))

    patients = cursor.fetchall()

    connection.close()

    return patients

def update_doctor_care(
    patient_id,
    doctor_visit_date,
    doctor_report,
    medicines,
    medicine_instructions,
    next_doctor_followup,
    doctor_notes,
    asha_notes
):
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE patients
        SET
            doctor_visit_date = ?,
            doctor_report = ?,
            medicines = ?,
            medicine_instructions = ?,
            next_doctor_followup = ?,
            doctor_notes = ?,
            asha_notes = ?
        WHERE patient_id = ?
    """, (
        doctor_visit_date,
        doctor_report,
        medicines,
        medicine_instructions,
        next_doctor_followup,
        doctor_notes,
        asha_notes,
        patient_id
    ))

    connection.commit()
    connection.close()

def delete_patient(patient_id):

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE patient_id = ?",
        (patient_id,)
    )

    connection.commit()
    connection.close()