# Adapting and Optimizing LLaMA-2-7B for Telecom Customer Support in Afghanistan using QLoRA

This repository contains the dataset, fine-tuning scripts, and deployment code for the paper submitted to **KPU-iJET**: *"Adapting and Optimizing LLaMA-2-7B for Telecom Customer Support in Afghanistan using QLoRA."*

##  Project Showcase (Deployment Interfaces)

To demonstrate the real-world applicability and accessibility of our fine-tuned LLaMA-2 model, we engineered two distinct deployment environments: a dedicated local Web Application and a Telegram Bot interface.

### 1. Telegram Bot Interface
*(The model successfully understands complex, localized queries and returns highly factual responses.)*

![Telegram Bot Interface](assets/telegram_bot.jpg)

### 2. Web Application Interface
*(A custom-built, user-friendly UI for seamless interaction with the fine-tuned model.)*

![Web Application Interface](assets/web_app.jpg)

### 3. Real-time Demonstration Video
*(Please watch the short video below demonstrating the real-time interaction and inference speed of our model.)*

**(دقیقاً در همین خط از محیط گیت‌هاب، ویدیوی خود را Drag & Drop کنید تا آپلود شود و جایگزین این متن فارسی گردد)**

---
---

##   Repository Architecture

To ensure reproducibility and clean software architecture, this project is divided into distinct modules:

*   **`dataset/`**: Contains the processed dataset files (`AFTel-1750-Dataset.jsonl` and `.parquet`). This is the first publicly available English instruction dataset explicitly curated for the Afghan telecommunications domain.
*   **`fine-tuning-code/`**: 
    *   `LLaMA2_QLoRA_Training_Pipeline.ipynb`: Script for data preprocessing and parameter-efficient fine-tuning of `NousResearch/Llama-2-7b-chat-hf` using QLoRA (Matches hyperparameters in Table 1 of the manuscript).
    *   `Final-Comparative-Evaluation-Results.ipynb`: Evaluation script to rigorously calculate ROUGE, BLEU, and BERTScore (Matches Table 2 in the manuscript).
*   **`web-app/`**: Contains the local deployment infrastructure. Includes `TelegramBot.ipynb` and FastAPI files (`app.py`) linked with Ngrok to serve the model locally and connect it to a Telegram interface.
*   **`assets/`**: Contains media assets (screenshots and demonstration videos).
*   **`requirements.txt`**: Complete list of Python dependencies required to reproduce this environment.

##   Note to Peer Reviewers Regarding Evaluation (Section 3.3)
As explicitly detailed in **Section 3.3** of our manuscript, the primary goal of this specific adaptation was to imbue the foundational LLM with localized, highly factual telecom data. Due to severe data scarcity, the entire 1,750-sample dataset was strategically utilized for training. 

The automated evaluation (`Final-Comparative-Evaluation-Results.ipynb`) is intentionally executed on a 300-sample subset of the **training data**. This methodological choice is designed to rigorously quantify the model's **factual recall and memorization** of complex local procedures (e.g., USSD codes, exact pricing, regulatory policies). Generalization capabilities and real-world conversational utility were evaluated separately via the comprehensive Human Evaluation phase described in Section 5.3 of the paper.

##   How to Reproduce

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Fine-Tune the Model:** Open and run the cells in `fine-tuning-code/LLaMA2_QLoRA_Training_Pipeline.ipynb`. *(Note: Requires a GPU with at least 16GB VRAM, e.g., NVIDIA T4/L4/A100).*
3.  **Evaluate:** Run `fine-tuning-code/Final-Comparative-Evaluation-Results.ipynb` to reproduce the automated metrics shown in Table 2.
4.  **Deploy Locally:** Navigate to the `web-app/` directory and execute `Deployment/WebApp/TelegramBot.ipynb` , `app.py` or `bot.py` (inserting your active Ngrok token and Telegrambot token) to start the API endpoint.

##   License
This project is licensed under the MIT License.