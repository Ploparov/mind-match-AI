export const fetchQuestions = async () => {
  const response = await fetch('http://localhost:8000/api/questions');
  if (!response.ok) throw new Error('Failed to fetch questions');
  return response.json();
};

export const submitAnswers = async (userId: string, answers: { question_no: number; text: string }[]) => {
  const response = await fetch('http://localhost:8000/api/submit', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ user_id: userId, answers }),
  });
  if (!response.ok) throw new Error('Failed to submit answers');
  return response.json();
};
