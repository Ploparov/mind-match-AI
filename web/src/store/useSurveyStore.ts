import { create } from 'zustand';
import { persist } from 'zustand/middleware';

export interface Question {
  id: number;
  text: string;
  category: string;
  bubbles: string[];
}

interface SurveyState {
  currentStep: number;
  answers: Record<number, string>;
  questions: Question[];
  isAnalyzing: boolean;
  result: any | null;
  sessionId: string | null;
  
  setQuestions: (questions: Question[]) => void;
  setAnswer: (questionId: number, answer: string) => void;
  setSessionId: (id: string) => void;
  nextStep: () => void;
  prevStep: () => void;
  setAnalyzing: (isAnalyzing: boolean) => void;
  setResult: (result: any) => void;
  reset: () => void;
}

export const useSurveyStore = create<SurveyState>()(
  persist(
    (set) => ({
      currentStep: 0, // 0 is landing/start
      answers: {},
      questions: [],
      isAnalyzing: false,
      result: null,
      sessionId: null,

      setQuestions: (questions) => set({ questions }),
      setAnswer: (questionId, answer) => 
        set((state) => ({ 
          answers: { ...state.answers, [questionId]: answer } 
        })),
      setSessionId: (sessionId) => set({ sessionId }),
      nextStep: () => set((state) => ({ currentStep: state.currentStep + 1 })),
      prevStep: () => set((state) => ({ currentStep: Math.max(0, state.currentStep - 1) })),
      setAnalyzing: (isAnalyzing) => set({ isAnalyzing }),
      setResult: (result) => set({ result }),
      reset: () => set({ currentStep: 0, answers: {}, isAnalyzing: false, result: null, sessionId: null }),
    }),
    {
      name: 'aiorme-survey-storage',
      partialize: (state) => ({ 
        currentStep: state.currentStep, 
        answers: state.answers,
        questions: state.questions,
        sessionId: state.sessionId,
        result: state.result
      }),
    }
  )
);
