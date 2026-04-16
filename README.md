AI Perspective Matcher: Project Documentation

โปรเจคระบบจับคู่ทัศนคติระหว่างผู้หางานและองค์กรผ่านคำถาม 10 ข้อ โดยใช้ Vector Search และ AI ในการวิเคราะห์เชิงลึก

1. แนวคิดหลัก (Core Concept)

เปลี่ยนการจับคู่จาก Resume แบบเดิม เป็นการวัดความสอดคล้องทางความคิด (Perspective Matching) แบบข้อต่อข้อ (Question-by-Question) เพื่อหาบริษัทที่มีวัฒนธรรมและมุมมองที่ตรงกับผู้ใช้มากที่สุด

2. โครงสร้างเทคโนโลยี (Tech Stack)

Frontend: Next.js 14, Tailwind CSS, shadcn/ui

Backend: FastAPI

Vector DB: Pinecone (Serverless) ผ่าน Inference API (multilingual-e5-large)

Reasoning AI: Gemini 1.5 Pro

3. ขั้นตอนการทำงาน (System Workflow)

ฝั่งข้อมูล (Data Setup)

Company Data: ข้อมูลคำตอบอุดมคติของบริษัทจะถูก Mock และเตรียมไว้ใน Pinecone ล่วงหน้า

Embedding: ใช้โมเดล multilingual-e5-large รองรับภาษาไทยได้แม่นยำแม้ข้อความจะสั้น

ฝั่งผู้ใช้งาน (User Flow)

Answer Journey: ผู้ใช้ตอบคำถามทีละข้อผ่าน UI แบบ Choice Bubbles หรือพิมพ์เอง

Persistence: ระบบเก็บคำตอบไว้ใน localStorage เพื่อความต่อเนื่อง (Resume Logic)

Submit: เมื่อครบ 10 ข้อ ระบบจะส่งคำตอบทั้งหมดไปที่ Backend

การประมวลผล (Processing Logic)

Stage 1 (Search): ค้นหาความคล้ายคลึง (Cosine Similarity) แบบแยกทีละข้อผ่าน Pinecone และรวบรวมคะแนนเพื่อหาบริษัทที่เป็น Top K

Stage 2 (Reasoning): ส่งข้อมูล Top K ให้ Gemini วิเคราะห์เชิงลึกและคัดเลือกเป็น Top N

Result: แสดงผลบริษัทที่แนะนำพร้อมเหตุผลสนับสนุนจาก AI

4. รายละเอียด API

GET /api/questions

ดึงชุดคำถาม 10 ข้อ พร้อมตัวเลือก Bubble

POST /api/submit

รับ user_id และ answers (Array 10 ข้อ)

คืนค่ารายการบริษัทที่แนะนำ (Top N) พร้อมเหตุผลและคะแนนสรุป

5. กลยุทธ์การจัดการข้อมูล (Data Strategy)

Short Text Optimization: ใช้เทคนิค Prefix Padding เช่น query: Perspective on the topic: [Answer] เพื่อเพิ่ม Context ให้กับ Vector Search ในภาษาไทย

Context Isolation: ใช้ Metadata Filter question_no ใน Pinecone เพื่อบังคับให้เปรียบเทียบข้อมูลเฉพาะในข้อเดียวกันเท่านั้น