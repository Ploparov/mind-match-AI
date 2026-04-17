# MindMatch AI: Project Documentation

ระบบจับคู่ทัศนคติระหว่างผู้หางานและองค์กรผ่านคำถาม 10 ข้อ โดยใช้ Vector Search และ AI ในการวิเคราะห์เชิงลึก

## 1. แนวคิดหลัก (Core Concept)
เปลี่ยนการจับคู่จาก Resume แบบเดิม เป็นการวัดความสอดคล้องทางความคิด (Perspective Matching) แบบข้อต่อข้อ (Question-by-Question) เพื่อหาบริษัทที่มีวัฒนธรรมและมุมมองที่ตรงกับผู้ใช้มากที่สุด

## 2. โครงสร้างเทคโนโลยี (Tech Stack)
- **Frontend:** Next.js 14, Tailwind CSS, shadcn/ui, Zustand, Framer Motion
- **Backend:** FastAPI (Python 3.9+)
- **Vector DB:** Pinecone (Serverless) ผ่าน Inference API (`multilingual-e5-large`)
- **Reasoning AI:** Gemini 1.5 Pro / Flash (Configurable)

## 3. ขั้นตอนการทำงาน (System Workflow)

### ฝั่งข้อมูล (Data Setup)
- **Company Data:** ข้อมูลคำตอบอุดมคติของบริษัทจะถูกเตรียมไว้ใน Pinecone โดยแยกตาม **Namespace (1-10)** เพื่อแยกประเภทของคำถามอย่างชัดเจน
- **Embedding:** ใช้โมเดล `multilingual-e5-large` รองรับภาษาไทยได้แม่นยำ

### ฝั่งผู้ใช้งาน (User Flow)
- **Answer Journey:** ผู้ใช้ตอบคำถามทีละข้อผ่าน UI แบบ Choice Bubbles ที่ช่วยเติมข้อความลงใน Text Area เพื่อเน้นให้ผู้ใช้พิมพ์อธิบายเพิ่มเติม
- **Persistence:** ระบบเก็บคำตอบและสถานะการทำแบบทดสอบไว้ใน `localStorage` (Zustand Persist) เพื่อความต่อเนื่อง
- **Submit:** เมื่อครบ 10 ข้อ ระบบจะส่งคำตอบทั้งหมดไปที่ Backend พร้อม `sessionId` แบบสุ่ม

### การประมวลผล (Processing Logic)
- **Stage 1 (Search):** ค้นหาความคล้ายคลึง (Cosine Similarity) แบบแยกทีละข้อโดยระบุ `namespace` ตามเลขข้อ เพื่อป้องกันการชนกันของข้อมูลต่างหมวดหมู่
- **Stage 2 (Score Aggregation):** รวมคะแนนจากทั้ง 10 ข้อเพื่อหาบริษัทที่เป็น Top 3
- **Stage 3 (Reasoning):** ส่งข้อมูลผู้ใช้และบริษัท Top 3 ให้ Gemini วิเคราะห์เชิงลึกและสรุปเหตุผลการจับคู่เป็นภาษาไทยด้วย Markdown

## 4. รายละเอียด API
- **GET /api/questions**: ดึงชุดคำถาม 10 ข้อ พร้อมตัวเลือก Bubble
- **POST /api/submit**: รับ `user_id` (`sessionId`) และ `answers` คืนค่ารายการบริษัทที่แนะนำพร้อมบทวิเคราะห์

## 5. กลยุทธ์การจัดการข้อมูล (Data Strategy)
- **Short Text Optimization:** ใช้เทคนิค Prefix Padding เช่น `Perspective on [Category]: [Answer]` เพื่อเพิ่ม Context ให้กับ Vector Search
- **Context Isolation:** ใช้ **Pinecone Namespaces ("1" - "10")** เพื่อบังคับให้เปรียบเทียบข้อมูลเฉพาะในข้อเดียวกันเท่านั้น
