import { useSurveyStore } from "@/store/useSurveyStore";
import { motion } from "framer-motion";

export const Hero = () => {
  const { nextStep, reset, setSessionId, answers } = useSurveyStore();

  const handleStart = () => {
    if (Object.keys(answers).length > 0) {
      nextStep();
    } else {
      const newSessionId = Math.random().toString(36).substring(2, 15);
      setSessionId(newSessionId);
      nextStep();
    }
  };

  return (
    <section className="relative py-20 lg:py-32 overflow-hidden text-center">
      <div className="container mx-auto px-6 relative z-10">
        <motion.span 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="inline-block px-4 py-1.5 rounded-full bg-aiorme-red/10 text-aiorme-red text-sm font-semibold mb-6"
        >
          AI Perspective Matcher Platform
        </motion.span>
        
        <motion.h1 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="text-4xl lg:text-7xl font-bold leading-tight mb-6 tracking-tight"
        >
          คุณเหมาะกับวัฒนธรรมองค์กร<br />
          <span className="bg-gradient-to-r from-aiorme-red via-aiorme-orange to-aiorme-yellow bg-clip-text text-transparent">
            แบบไหนกันแน่?
          </span>
        </motion.h1>

        <motion.p 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
          className="text-gray-400 text-lg lg:text-xl max-w-2xl mx-auto mb-10 leading-relaxed"
        >
          จับคู่งานผ่าน "ทัศนคติและวิสัยทัศน์" ไม่ใช่แค่ Resume หาองค์กรที่ตรงกับวิธีคิดและคุณค่าในการทำงานของคุณผ่านคำถามเพียง 10 ข้อ
        </motion.p>

        <motion.div 
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
          className="flex flex-col sm:flex-row gap-4 justify-center"
        >
          <button 
            onClick={handleStart}
            className="px-8 py-4 bg-gradient-to-r from-aiorme-red to-aiorme-orange text-white rounded-xl font-bold text-lg shadow-lg shadow-aiorme-red/20 hover:scale-105 transition-transform"
          >
            🧠 {Object.keys(answers).length > 0 ? 'ทำแบบทดสอบต่อ' : 'เริ่มค้นหาองค์กรที่ใช่'}
          </button>
          <a 
            href="#how" 
            className="px-8 py-4 bg-transparent border-2 border-gray-700 text-white rounded-xl font-bold text-lg hover:border-aiorme-red transition-colors flex items-center justify-center gap-2"
          >
            ดูวิธีทำงาน →
          </a>
        </motion.div>
      </div>

      {/* Background glow */}
      <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[800px] h-[800px] bg-aiorme-red/10 rounded-full blur-[120px] -z-10 pointer-events-none" />
    </section>
  );
};
