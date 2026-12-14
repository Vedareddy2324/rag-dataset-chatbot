# RAG-Based College FAQ Chatbot – Test Report

## 1. Project Information

- **Project:** RAG-Based Dataset Chatbot
- **Dataset:** SMU FAQ Dataset
- **Total FAQ Records:** 250
- **Embedding Model:** all-MiniLM-L6-v2
- **Vector Database:** FAISS
- **LLM:** Groq – openai/gpt-oss-120b
- **Frontend:** Streamlit

## 2. Testing Objective

To verify that the chatbot retrieves relevant information from the college FAQ dataset, generates grounded answers, and returns the specified fallback message when information is unavailable.

## 3. Test Cases and Results

| Test ID | Test Question | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | How can I arrange a campus tour? | Relevant FAQ answer | Relevant answer generated | PASS |
| TC02 | Where can I find the academic calendar? | Academic calendar information | Relevant answer generated | PASS |
| TC03 | Can I get a residence tour before moving in? | Residence tour information | Relevant answer generated | PASS |
| TC04 | How can I apply for a room change? | Room change information | Relevant answer generated | PASS |
| TC05 | Where can I find information about living off-campus? | Off-campus housing information | Relevant answer generated | PASS |
| TC06 | When can I register for classes? | Registration information | Relevant answer generated | PASS |
| TC07 | When will the exam schedule be posted? | Exam schedule information | Relevant answer generated | PASS |
| TC08 | How do I view my class schedule? | Class schedule information | Relevant answer generated | PASS |
| TC09 | What is the admission procedure for Harvard University? | Exact fallback message | Fallback message returned | PASS |
| TC10 | What is the weather today? | Exact fallback message | Fallback message returned | PASS |

## 4. Test Summary

- Total test cases: 10
- Passed: 10
- Failed: 0
- Overall pass percentage: 100%

## 5. Conclusion

The RAG-based college FAQ chatbot successfully retrieved relevant FAQ records and generated answers using the provided dataset. It also correctly handled unsupported questions by returning the predefined fallback message.

The testing results demonstrate that the application performs the expected retrieval and response-generation workflow.
