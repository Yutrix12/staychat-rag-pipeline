# StayChat RAG TASK Pipeline

This is my submission for the StayChat RAG pipeline assessment. It's a local RAG system built to answer customer questions using a dataset of hotel policies, amenities, and reviews.

## Architecture Overview
The flow is pretty straightforward:
1. **Dataset Generation:** I included a `generate_dataset.py` script that creates the synthetic hotel data (policies, reviews, amenities) so the entire project is reproducible from scratch.
2. **Preprocessing:** I load the raw JSON data, run a regex cleaner to strip out any stray HTML or weird formatting, and split the text using LangChain's `RecursiveCharacterTextSplitter`.
3. **Vector DB:** I embed the text chunks using a lightweight HuggingFace model and store them locally in ChromaDB.
4. **Retrieval:** When a query comes in, the system runs a similarity search to grab the top 3 most relevant chunks.
5. **Generation:** I pass those chunks as context to Llama 3.1 (via the Groq API) with a strict prompt so the model only answers based on the retrieved text and doesn't hallucinate.

## Tools Used
* **Python 3.10+**
* **LangChain:** Used to handle the chunking and tie the retrieval/LLM steps together.
* **ChromaDB:** Chose this for super easy local vector storage.
* **HuggingFace (sentence-transformers):** Used `all-MiniLM-L6-v2` because it's fast and gets the job done for short texts.
* **Groq API (Llama 3.1 8B):** Used this for the LLM step because the inference speed is blazing fast and it fits the assessment's Llama 3 requirement.

## Setup Instructions

1. Install the dependencies:
   `pip install -r requirements.txt`

2. Set up the API key:
   Rename the `.env.example` file to `.env`, get your **free** Groq API key, and paste it in there.

3. Generate the data:
   `python generate_dataset.py`

4. Make sure `hotel_dataset.json` is generated, then run the Jupyter Notebook top to bottom.

## Known Limitations
* **Hardware Quirk:** My laptop has an RTX 5070, and the stable PyTorch release was throwing CUDA architecture errors. I just forced the embedding model to run on the CPU. Since the dataset is small, it still runs instantly, but I wanted to point that out in case you see `device: 'cpu'` in the code.
* **Subjective Questions:** The system handles concrete policy questions perfectly, but struggles with subjective prompts like "suggest the absolute best hotel." Semantic search just pulls random reviews that contain the word "best". Without a hardcoded numeric rating field (like 1 to 5 stars) to sort by, the LLM can't actually compare the hotels and just gives a generic summary.
* **Evaluation Metric:** I used Precision@3 with flexible keyword matching for the evaluation. It works well enough for this test, but it's a bit rigid compared to using a dedicated LLM-as-a-judge framework.