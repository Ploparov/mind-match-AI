import os
import json
from pinecone import Pinecone
from dotenv import load_dotenv

# Load .env from backend directory
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")

if not PINECONE_API_KEY or not PINECONE_INDEX_NAME:
    print("Error: Missing PINECONE_API_KEY or PINECONE_INDEX_NAME in environment.")
    exit(1)

# Initialize Pinecone
pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(PINECONE_INDEX_NAME)

# Mock Data
companies = [
    {"id": "COMP_A", "name": "Creative Innovators"},
    {"id": "COMP_B", "name": "Global Solutions Corp"},
    {"id": "COMP_C", "name": "Startup Spark"}
]

questions = [
    {"id": 1, "category": "Teamwork", "answers": {
        "COMP_A": "เราเน้นการทำงานเป็นทีมแบบระดมสมองและแบ่งปันไอเดียอย่างอิสระ",
        "COMP_B": "เราเน้นโครงสร้างการทำงานที่ชัดเจนและมีลำดับการบังคับบัญชาที่เหมาะสม",
        "COMP_C": "เราทำงานแบบ Agile ทุกคนคือผู้นำในหน้าที่ของตัวเอง"
    }},
    {"id": 2, "category": "Conflict Resolution", "answers": {
        "COMP_A": "เน้นการคุยกันเพื่อหาจุดสมดุลและความเข้าใจซึ่งกันและกัน",
        "COMP_B": "ยึดตามกฎระเบียบและเป้าหมายขององค์กรเป็นหลักในการตัดสินใจ",
        "COMP_C": "เผชิญหน้ากับปัญหาอย่างตรงไปตรงมาเพื่อหาทางออกที่รวดเร็วที่สุด"
    }},
    {"id": 3, "category": "Work Value", "answers": {
        "COMP_A": "ความคิดสร้างสรรค์และการสร้างผลกระทบเชิงบวก",
        "COMP_B": "ความมั่นคงและความก้าวหน้าตามสายงาน",
        "COMP_C": "ความยืดหยุ่นและการเติบโตแบบก้าวกระโดด"
    }},
    {"id": 4, "category": "Environment", "answers": {
        "COMP_A": "ออฟฟิศแบบเปิดโล่ง มีพื้นที่พักผ่อนและพื้นที่ใช้ความคิด",
        "COMP_B": "พื้นที่ทำงานที่เป็นระเบียบ มีอุปกรณ์อำนวยความสะดวกครบครัน",
        "COMP_C": "ทำงานแบบ Remote-first เน้นผลลัพธ์มากกว่าเวลาเข้าออฟฟิศ"
    }},
    {"id": 5, "category": "Leadership", "answers": {
        "COMP_A": "ผู้นำที่เป็น Mentor คอยสนับสนุนและผลักดันไอเดีย",
        "COMP_B": "ผู้นำที่ตัดสินใจเฉียบขาดและมีวิสัยทัศน์ที่ชัดเจน",
        "COMP_C": "ผู้นำที่ทำงานเคียงบ่าเคียงไหล่กับทีมและให้อำนาจการตัดสินใจ"
    }},
    {"id": 6, "category": "Stress Management", "answers": {
        "COMP_A": "เรามีกิจกรรมสันทนาการเพื่อลดความตึงเครียดของพนักงาน",
        "COMP_B": "เราเน้นการวางแผนงานอย่างเป็นระบบเพื่อลดปัญหาความเร่งด่วน",
        "COMP_C": "เราเชื่อในการเปลี่ยนความกดดันให้เป็นพลังสร้างสรรค์"
    }},
    {"id": 7, "category": "Learning", "answers": {
        "COMP_A": "สนับสนุนการเรียนรู้ตลอดเวลาผ่านคอร์สเรียนและ workshop",
        "COMP_B": "มีแผนการฝึกอบรมที่เป็นขั้นตอนตามระดับพนักงาน",
        "COMP_C": "เน้นการเรียนรู้จากการลงมือทำจริงและลองผิดลองถูก"
    }},
    {"id": 8, "category": "Punctuality", "answers": {
        "COMP_A": "เน้นความรับผิดชอบมากกว่าการตอกบัตร",
        "COMP_B": "ความตรงต่อเวลาเป็นพื้นฐานสำคัญของความเป็นมืออาชีพ",
        "COMP_C": "เน้นการส่งงานให้ทันตามกำหนด (Deadline-driven)"
    }},
    {"id": 9, "category": "Communication", "answers": {
        "COMP_A": "สื่อสารแบบเปิดกว้าง ทุกคนสามารถพูดคุยกับผู้บริหารได้โดยตรง",
        "COMP_B": "สื่อสารผ่านช่องทางที่เป็นทางการเพื่อความถูกต้องของข้อมูล",
        "COMP_C": "เน้นการสื่อสารผ่านเครื่องมือดิจิทัลที่รวดเร็วและมีประสิทธิภาพ"
    }},
    {"id": 10, "category": "Ambition", "answers": {
        "COMP_A": "มุ่งเน้นการเป็นผู้นำด้านนวัตกรรมที่เปลี่ยนแปลงโลก",
        "COMP_B": "มุ่งเน้นการเป็นองค์กรระดับโลกที่มีความมั่นคงสูงสุด",
        "COMP_C": "มุ่งเน้นการเป็น Unicorn ตัวใหม่ในอุตสาหกรรม"
    }}
]

def seed():
    for q in questions:
        q_id = q["id"]
        category = q["category"]
        namespace = str(q_id)
        
        print(f"Processing Question {q_id}: {category}...")
        
        vectors_to_upsert = []
        for comp in companies:
            comp_id = comp["id"]
            comp_name = comp["name"]
            answer = q["answers"][comp_id]
            
            # Use Prefix Padding as per specification
            query_text = f"Perspective on {category}: {answer}"
            
            # Embed
            emb = pc.inference.embed(
                model="multilingual-e5-large",
                inputs=[query_text],
                parameters={"input_type": "passage"}
            )
            
            vectors_to_upsert.append({
                "id": f"{comp_id}_{q_id}",
                "values": emb[0].values,
                "metadata": {
                    "company_id": comp_id,
                    "company_name": comp_name,
                    "original_text": answer
                }
            })
            
        # Upsert into specific namespace
        index.upsert(vectors=vectors_to_upsert, namespace=namespace)
        print(f"  Successfully upserted {len(vectors_to_upsert)} vectors into namespace '{namespace}'.")

if __name__ == "__main__":
    seed()
    print("Seeding complete!")
