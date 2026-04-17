"use client";

import { useEffect, useState } from "react";
import { useSurveyStore } from "@/store/useSurveyStore";
import { fetchQuestions, submitAnswers } from "@/lib/api";
import { Hero } from "@/components/landing/Hero";
import { Stats } from "@/components/landing/Stats";
import { motion, AnimatePresence } from "framer-motion";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

export default function Home() {
  const { 
    currentStep, 
    questions, 
    setQuestions, 
    answers, 
    setAnswer, 
    nextStep, 
    prevStep,
    isAnalyzing,
    setAnalyzing,
    result,
    setResult,
    reset,
    sessionId,
    setSessionId
  } = useSurveyStore();

  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
    const loadQuestions = async () => {
      if (questions.length === 0) {
        try {
          const data = await fetchQuestions();
          setQuestions(data);
        } catch (err) {
          console.error("Failed to load questions", err);
        }
      }
    };
    loadQuestions();
  }, [questions.length, setQuestions]);

  if (!mounted) return null;

  const startNewSurvey = () => {
    reset();
    const newSessionId = Math.random().toString(36).substring(2, 15);
    setSessionId(newSessionId);
    nextStep();
  };

  const handleChoiceClick = (text: string) => {
    const question = questions[currentStep - 1];
    const currentText = answers[question.id] || "";
    const newText = currentText ? `${currentText} ${text}` : text;
    setAnswer(question.id, newText);
  };

  const handleTextChange = (e: React.ChangeEvent<HTMLTextAreaElement>) => {
    const question = questions[currentStep - 1];
    setAnswer(question.id, e.target.value);
  };

  const handleSubmit = async () => {
    setAnalyzing(true);
    try {
      const formattedAnswers = Object.entries(answers).map(([id, text]) => ({
        question_no: parseInt(id),
        text
      }));
      const res = await submitAnswers(sessionId || "anonymous-user", formattedAnswers);
      setResult(res);
    } catch (err) {
      console.error("Submission failed", err);
    } finally {
      setAnalyzing(false);
    }
  };

  if (currentStep === 0) {
    return (
      <main className="min-h-screen bg-navy text-white font-sans overflow-x-hidden pb-20">
        <Hero />
        <div className="container mx-auto px-6 text-center -mt-10 mb-20 relative z-10">
          {Object.keys(answers).length > 0 && (
            <div className="inline-flex flex-col sm:flex-row gap-4 p-4 bg-navy-light/80 backdrop-blur-md rounded-2xl border border-white/10 shadow-2xl">
              <p className="text-gray-300 py-2 px-4">คุณมีแบบทดสอบที่ค้างอยู่...</p>
              <div className="flex gap-2">
                <button 
                  onClick={nextStep}
                  className="px-6 py-2 bg-white text-navy rounded-xl font-bold hover:bg-gray-200 transition-colors"
                >
                  ทำต่อจากเดิม
                </button>
                <button 
                  onClick={startNewSurvey}
                  className="px-6 py-2 border border-white/20 rounded-xl font-bold hover:bg-white/5 transition-colors"
                >
                  เริ่มใหม่
                </button>
              </div>
            </div>
          )}
        </div>
        <Stats />
      </main>
    );
  }

  const currentQuestion = questions[currentStep - 1];

  return (
    <main className="min-h-screen bg-navy text-white font-sans p-6 lg:p-20">
      <div className="max-w-3xl mx-auto">
        <div className="flex justify-between items-center mb-10">
          <div className="text-xl font-black tracking-tighter">
            Mind<span className="text-aiorme-red">Match</span> <span className="text-aiorme-cyan">AI</span>
          </div>
          <button 
            onClick={reset}
            className="text-gray-500 hover:text-aiorme-red text-sm font-bold uppercase tracking-widest transition-colors"
          >
            เริ่มใหม่
          </button>
        </div>
        <div className="text-center mb-10">
          <div className="flex gap-2 justify-center mb-4">
            {questions.map((_, i) => (
              <div 
                key={i} 
                className={`h-1.5 flex-1 rounded-full transition-colors ${i < currentStep - 1 ? 'bg-aiorme-red' : i === currentStep - 1 ? 'bg-white' : 'bg-gray-800'}`} 
              />
            ))}
          </div>
        </div>

        <AnimatePresence mode="wait">
          {!isAnalyzing && !result && currentQuestion && (
            <motion.div 
              key={currentStep}
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              exit={{ opacity: 0, x: -20 }}
              className="space-y-8"
            >
              <div className="space-y-2">
                <span className="text-aiorme-red font-semibold text-sm tracking-widest uppercase">Question {currentStep} of 10</span>
                <h2 className="text-3xl lg:text-4xl font-bold leading-tight">{currentQuestion.text}</h2>
              </div>

              <div className="flex flex-wrap gap-3">
                {currentQuestion.bubbles.map((bubble, i) => (
                  <button
                    key={i}
                    onClick={() => handleChoiceClick(bubble)}
                    className="px-6 py-3 rounded-full bg-navy-light border-2 border-gray-800 hover:border-aiorme-red transition-all text-base font-medium shadow-sm hover:shadow-aiorme-red/20"
                  >
                    {bubble}
                  </button>
                ))}
              </div>

              <textarea
                value={answers[currentQuestion.id] || ""}
                onChange={handleTextChange}
                placeholder="พิมพ์รายละเอียดคำตอบของคุณเพื่อการวิเคราะห์ที่แม่นยำขึ้น..."
                className="w-full h-52 bg-navy-light border-2 border-gray-800 rounded-3xl p-8 focus:border-aiorme-red outline-none transition-all resize-none text-lg leading-relaxed shadow-inner"
              />

              <div className="flex justify-between items-center pt-8 border-t border-gray-800/50">
                <button 
                  onClick={prevStep}
                  className="px-8 py-3 text-gray-500 hover:text-white transition-colors font-bold uppercase tracking-widest text-sm"
                >
                  ← ย้อนกลับ
                </button>
                {currentStep < 10 ? (
                  <button 
                    disabled={!answers[currentQuestion.id]}
                    onClick={nextStep}
                    className="px-12 py-5 bg-aiorme-red text-white rounded-2xl font-bold text-lg disabled:opacity-30 disabled:grayscale hover:scale-105 transition-all shadow-xl shadow-aiorme-red/20"
                  >
                    ถัดไป →
                  </button>
                ) : (
                  <button 
                    disabled={!answers[currentQuestion.id]}
                    onClick={handleSubmit}
                    className="px-12 py-5 bg-gradient-to-r from-aiorme-red to-aiorme-orange text-white rounded-2xl font-bold text-lg disabled:opacity-30 disabled:grayscale hover:scale-105 transition-all shadow-xl shadow-aiorme-red/20"
                  >
                    ดูผลลัพธ์ 🎯
                  </button>
                )}
              </div>
            </motion.div>
          )}

          {/* Rest of the states (Analyzing, Result) remain the same... */}
          {isAnalyzing && (
            <motion.div 
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              className="text-center py-20 space-y-10"
            >
              <div className="relative w-32 h-32 mx-auto">
                <div className="absolute inset-0 border-4 border-gray-800 rounded-full" />
                <div className="absolute inset-0 border-4 border-t-aiorme-red rounded-full animate-spin" />
                <div className="absolute inset-4 border-4 border-gray-800 rounded-full" />
                <div className="absolute inset-4 border-4 border-b-aiorme-orange rounded-full animate-[spin_1.5s_linear_infinite_reverse]" />
              </div>
              <div className="space-y-4">
                <h2 className="text-3xl lg:text-4xl font-bold">กำลังวิเคราะห์ Career DNA ของคุณ...</h2>
                <p className="text-gray-400 text-lg max-w-md mx-auto">AI กำลังประมวลผลคำตอบและมองหาบริษัทที่มีวัฒนธรรมและทัศนคติที่ตรงกับคุณที่สุด</p>
              </div>
            </motion.div>
          )}

          {result && (
            <motion.div 
              initial={{ opacity: 0, scale: 0.95 }}
              animate={{ opacity: 1, scale: 1 }}
              className="space-y-12"
            >
              <div className="text-center space-y-4">
                <motion.div
                  initial={{ opacity: 0, y: -20 }}
                  animate={{ opacity: 1, y: 0 }}
                  className="inline-block px-4 py-1 rounded-full bg-aiorme-cyan/10 text-aiorme-cyan text-sm font-bold tracking-widest uppercase mb-4"
                >
                  Analysis Complete
                </motion.div>
                <h2 className="text-4xl lg:text-5xl font-extrabold tracking-tight">ผลลัพธ์การจับคู่ 🧬</h2>
                <p className="text-gray-400 text-lg lg:text-xl">เราพบ 3 บริษัทที่มี "ความสอดคล้องทางความคิด" สูงที่สุด</p>
              </div>

              <div className="grid gap-6">
                {result.top_matches.map((match: any, i: number) => (
                  <motion.div 
                    key={i} 
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: i * 0.1 }}
                    className="group bg-navy-light/50 border border-gray-800 rounded-3xl p-8 lg:p-10 flex flex-col hover:border-aiorme-red/50 transition-all shadow-xl hover:shadow-aiorme-red/5"
                  >
                    <div className="space-y-4">
                      <div className="flex items-center justify-between w-full">
                        <div className="flex items-center gap-3">
                          <span className="bg-aiorme-red text-white text-xs font-black w-6 h-6 rounded-full flex items-center justify-center">
                            {i + 1}
                          </span>
                          <div className="text-aiorme-red font-black text-sm uppercase tracking-widest">BEST MATCH</div>
                        </div>
                        <p className="text-gray-500 font-medium text-xs">Ref ID: {match.company_id}</p>
                      </div>
                      
                      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
                        <h3 className="text-3xl lg:text-4xl font-black">{match.company_name}</h3>
                        <div className="flex gap-1">
                          {[...Array(5)].map((_, starIdx) => (
                            <span 
                              key={starIdx} 
                              className={`text-2xl ${starIdx < match.star_rating ? 'text-aiorme-yellow' : 'text-gray-800'}`}
                            >
                              ★
                            </span>
                          ))}
                        </div>
                      </div>
                      
                      <div className="text-gray-300 leading-relaxed text-lg border-t border-gray-800 pt-6 mt-4">
                        <ReactMarkdown remarkPlugins={[remarkGfm]}>
                          {match.reasoning}
                        </ReactMarkdown>
                      </div>

                      {match.score_insight && (
                        <div className="text-xs text-gray-600 italic mt-4">
                          Technical Note: {match.score_insight}
                        </div>
                      )}
                    </div>
                  </motion.div>
                ))}
              </div>

              {result.overall_analysis && (
                <motion.div 
                  initial={{ opacity: 0, y: 30 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ delay: 0.4 }}
                  className="bg-navy-light border-2 border-aiorme-red/20 rounded-[40px] p-8 lg:p-16 relative overflow-hidden shadow-2xl"
                >
                  <div className="relative z-10">
                    <div className="flex items-center gap-4 mb-8">
                      <div className="w-12 h-12 bg-aiorme-red rounded-2xl flex items-center justify-center text-2xl shadow-lg shadow-aiorme-red/40">
                        🧠
                      </div>
                      <h3 className="text-2xl lg:text-3xl font-bold tracking-tight">สรุปภาพรวมตัวตนของคุณ</h3>
                    </div>
                    <div className="text-gray-300 leading-[1.8] text-lg lg:text-xl font-medium prose prose-invert max-w-none prose-p:leading-relaxed">
                      <ReactMarkdown remarkPlugins={[remarkGfm]}>
                        {result.overall_analysis}
                      </ReactMarkdown>
                    </div>
                  </div>
                  <div className="absolute top-0 right-0 w-[500px] h-[500px] bg-aiorme-red/5 rounded-full blur-[120px] -mr-64 -mt-64" />
                  <div className="absolute bottom-0 left-0 w-64 h-64 bg-aiorme-orange/5 rounded-full blur-[80px] -ml-32 -mb-32" />
                </motion.div>
              )}

              <div className="text-center pt-10 space-y-6">
                <button 
                  onClick={reset}
                  className="px-12 py-5 bg-white text-navy rounded-2xl font-black text-lg hover:scale-105 transition-transform shadow-2xl"
                >
                  ← ทำแบบทดสอบใหม่อีกครั้ง
                </button>
                <p className="text-gray-500 text-sm font-medium uppercase tracking-widest">Your data will be cleared on reset</p>
              </div>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </main>
  );
}
