AI Perspective Matcher: Final Technical Specifications

เอกสารสรุปสถาปัตยกรรมทางเทคนิคสำหรับระบบจับคู่ทัศนคติงานด้วย AI (FastAPI + Next.js + Pinecone)

⚠️ Remark: ในระยะเริ่มต้น (Initial Phase) จะยังไม่มีการพัฒนา Dashboard หรือ UI สำหรับฝั่งบริษัท (Recruiter) โดยข้อมูลชุดคำถามและคำตอบในอุดมคติของแต่ละบริษัทจะถูก Mock (Hardcoded) ไว้ในฐานข้อมูลเพื่อใช้ในการทดสอบระบบ Matching

1. Stack เทคโนโลยี (Final Tech Stack)

Frontend: Next.js 14+, Tailwind CSS, shadcn/ui

State Management: Zustand หรือ React Context (สำหรับจัดการ LocalStorage)

Backend: FastAPI (Python 3.10+)

Vector Database: Pinecone (Serverless)

Embedding: Pinecone Inference API (multilingual-e5-large)

Reasoning AI: Gemini 1.5 Pro (Google Generative AI)

2. โครงสร้าง API และการรับ-ส่งข้อมูล

Endpoint 1: GET /api/questions

ดึงชุดคำถามมาตรฐาน 10 ข้อ เพื่อนำไปแสดงผลบน Frontend

Response:

{
  "questions": [
    { "id": 1, "text": "...", "category": "Work Ethics", "bubbles": ["...", "..."] },
    ...
  ]
}


Endpoint 2: POST /api/submit

รับคำตอบทั้งหมด 10 ข้อ เพื่อประมวลผล Similarity และส่งให้ AI วิเคราะห์

Request:

{
  "user_id": "uuid-string",
  "answers": [
    { "question_no": 1, "text": "คำตอบข้อที่ 1..." },
    ...
  ]
}


Backend Logic:

Loop 1-10: ส่งคำตอบแต่ละข้อไปที่ Pinecone พร้อม Filter question_no เทียบกับข้อมูลบริษัทที่ Mock ไว้

Score Aggregation: รวมคะแนน Cosine Similarity ของแต่ละบริษัท

Ranking: ดึงรายชื่อบริษัทที่มีคะแนนรวมสูงสุด 3 อันดับแรก

AI Reasoning: ส่งคำตอบผู้ใช้ + คำตอบบริษัทที่ชนะ ไปให้ Gemini เพื่อขอเหตุผลการ Match

Response: คืนค่า Ranking และผลวิเคราะห์จาก AI

3. กลยุทธ์การจัดการข้อมูล (Data & Caching)

Frontend: LocalStorage Continuity

เมื่อผู้ใช้ตอบคำถามแต่ละข้อ ระบบจะเก็บไว้ใน localStorage ทันที (เช่น survey_cache: { "1": "ans", "2": "ans" })

Resume Logic: เมื่อโหลดหน้าเว็บ Next.js จะเช็กว่าข้อล่าสุดที่มีข้อมูลคือข้อไหน และข้ามไปแสดงผลข้อถัดไปทันที (เช่น มี 1-4 แล้ว ระบบจะโชว์ UI ข้อ 5 ทันที)

Final Step: เมื่อครบ 10 ข้อ จึงจะเปิดปุ่ม "Submit" เพื่อยิง API เส้นใหญ่

Backend & Database (Mock Setup)

Company Mocking: ข้อมูล "คำตอบที่บริษัทชอบ" จะถูกเตรียมไว้ใน Pinecone ล่วงหน้าผ่านสคริปต์ Manual Setup เพื่อให้ระบบพร้อมทำ Similarity Search ทันที

Embedding: ใช้ multilingual-e5-large ผ่าน Pinecone Inference (ส่ง Text ภาษาไทยเข้าไปตรงๆ)

Prefix Padding: เพื่อแก้ปัญหาประโยคสั้น (Short Chunk) ระบบจะเติม Prefix ก่อน Embed:

query: Perspective on [Category]: [User Answer]

4. มาตรวัดความแม่นยำ (Matching Metrics)

Vector Dimension: 1024 (E5-large)

Similarity Metric: Cosine Similarity

Scoring Logic: คะแนนรวม = sum(similarity_score_q1...q10)

5. แผนการแสดงผล (User Experience)

Question State: แสดง Choice Bubbles ลอยๆ และช่อง Text Area (shadcn/ui Textarea)

Progress State: แถบแสดงความคืบหน้า 1/10 ถึง 10/10

Loading State: แสดง Skeleton Screen หรือ Loading Animation ระหว่างที่ AI (Gemini) กำลังวิเคราะห์ผล

Result State: การ์ดแสดงผลบริษัทที่ Match พร้อมปุ่มดู "เหตุผลที่เลือกคุณ" จาก AI