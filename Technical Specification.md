# MindMatch AI: Final Technical Specifications

เอกสารสรุปสถาปัตยกรรมทางเทคนิคสำหรับระบบจับคู่ทัศนคติงานด้วย AI (FastAPI + Next.js + Pinecone)

## 1. Stack เทคโนโลยี
- **Frontend:** Next.js 14+, Tailwind CSS, shadcn/ui
- **State Management:** Zustand (พร้อม Persist Middleware สำหรับ LocalStorage)
- **Backend:** FastAPI (Python 3.9+)
- **Vector Database:** Pinecone (Serverless)
- **Embedding:** Pinecone Inference API (`multilingual-e5-large`)
- **Reasoning AI:** Google Generative AI (Gemini 1.5 Pro/Flash)

## 2. โครงสร้าง API และการรับ-ส่งข้อมูล

### Endpoint 1: GET /api/questions
ดึงชุดคำถามมาตรฐาน 10 ข้อ
**Response:**
```json
{
  "questions": [
    { "id": 1, "text": "...", "category": "Work Ethics", "bubbles": ["...", "..."] },
    ...
  ]
}
```

### Endpoint 2: POST /api/submit
รับคำตอบ 10 ข้อ และประมวลผล Matching
**Request:**
```json
{
  "user_id": "session-uuid",
  "answers": [
    { "question_no": 1, "text": "..." },
    ...
  ]
}
```

### Backend Logic (Aggregation):
1. **Loop 1-10:** ส่งคำตอบแต่ละข้อไปที่ Pinecone โดยกำหนด `namespace` ให้ตรงกับ `question_no`
2. **Score Aggregation:** รวมคะแนน Cosine Similarity จากทุก Namespace สำหรับแต่ละบริษัท
3. **Ranking:** คัดเลือกบริษัทที่มีคะแนนรวมสูงสุด 3 อันดับแรก
4. **AI Reasoning:** ส่งคำตอบผู้ใช้และข้อมูลบริษัทที่ Match ให้ Gemini สรุปผลด้วย Markdown

## 3. กลยุทธ์การจัดการข้อมูล
- **Namespaces:** ใช้ Namespace 1 ถึง 10 ใน Pinecone เพื่อแยกข้อมูลคำตอบของแต่ละคำถามอย่างเด็ดขาด เพิ่มความแม่นยำในการค้นหา
- **Prefix Padding:** เพิ่ม Prefix ก่อนทำ Embedding เพื่อเพิ่มบริบทให้กับภาษาไทย:
  `Perspective on [Category]: [Answer]`
- **CORS:** Backend เปิดการอนุญาต Cross-Origin สำหรับการดึงข้อมูลจาก Frontend

## 4. มาตรวัดความแม่นยำ
- **Vector Dimension:** 1024 (E5-large)
- **Similarity Metric:** Cosine Similarity
- **Scoring Logic:** ผลรวมของความคล้ายคลึงจากคำถามทั้ง 10 ข้อ
