# 🤖 AI-Powered Website Chatbot

## 📌 Project Overview

The **AI-Powered Website Chatbot** is an intelligent customer support system designed to provide instant responses to user queries on websites.

The chatbot uses a **Retrieval-Based Natural Language Processing (NLP) approach**, where user questions are matched with predefined intents and responses stored in a training dataset (`intents.json`).

This project demonstrates how AI chatbots can improve customer engagement by providing fast, accurate, and automated assistance for common business inquiries.

---

# 🎯 Project Objectives

The main objectives of this project are:

- Design an AI-powered chatbot using a retrieval-based model.
- Provide instant responses to website visitors.
- Train the chatbot using predefined user input patterns.
- Integrate the chatbot into a website interface.
- Test and optimize chatbot accuracy and user experience.

---

# ✨ Features

## 💬 Intelligent Conversation

The chatbot can understand and respond to common user questions related to:

- Company information
- Services
- Pricing
- Contact details
- Business hours
- Location
- Appointment requests
- Payment methods
- Technical support
- Technology information

---

## 🧠 Retrieval-Based AI Model

The chatbot uses predefined:

- **Intents**
- **User patterns**
- **Responses**

Example:

User Input:

```
What services do you offer?
```

Detected Intent:

```
services
```

Chatbot Response:

```
We offer Web Development, Mobile App Development,
UI/UX Design, Database Solutions, and IT Consulting.
```

---

# 🏗️ System Architecture

```
User
 |
 |
Website Chat Interface
 |
 |
Backend Server
 |
 |
NLP Intent Recognition
 |
 |
intents.json Dataset
 |
 |
Response Generation
 |
 |
Chatbot Reply
```

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application framework |
| NLP | Language understanding |
| JSON | Chatbot training data |
| HTML | User interface |
| CSS | Interface styling |
| JavaScript | Frontend interaction |

---

## 📁 Project Structure

```text
CHATBOT/
│
├── README.md
├── requirements.txt
│
└── main/
    ├── app.py
    ├── chatbot.py
    ├── intents.json
    │
    ├── screenshots/
    │   ├── chatbot_messages.png
    │   └── interface.png
    │
    ├── static/
    │   ├── script.js
    │   └── style.css
    │
    └── templates/
        └── index.html
---

# 📚 Training Dataset

The chatbot is trained using an `intents.json` file.

Each intent contains:

### Tag
Defines the purpose of the conversation.

Example:

```json
{
 "tag": "services"
}
```

### Patterns
Possible user questions.

Example:

```json
[
"What services do you offer?",
"List your services"
]
```

### Responses
Possible chatbot answers.

Example:

```json
[
"We offer Web Development and IT Consulting services."
]
```

---

# 🤖 Supported Chatbot Intents

The chatbot currently supports:

| Intent | Description |
|---|---|
| Greeting | Welcome messages |
| About Company | Company information |
| Services | Available services |
| Business Hours | Working schedule |
| Location | Office location |
| Contact | Email and phone details |
| Pricing | Service cost information |
| Appointment | Meeting requests |
| Payment | Payment methods |
| Support | Customer assistance |
| Technology | Technology stack |
| Fallback | Unknown questions |

---

# 🧪 Testing and Evaluation

The chatbot was tested using different user queries.

Example:

### Test 1
```
User: Hello
Bot: Hello! Welcome to our website. How can I help you today?
```
```
### Test 2
User: What services do you offer?
Bot: We offer Web Development, Mobile App Development, UI/UX Design, Database Solutions, and IT Consulting.

```
```
### Test 3
User: What are your business hours?
Bot: Our business hours are Monday to Friday from 8:00 AM to 5:00 PM.
```
```
### Test 4
User: Where is your office?
Bot: Our office is located in Mogadishu, Somalia.
```
```
### Test 5
User: What is your email?
Bot: You can contact us via email at info@company.com or call +252 61 1234567.
```
```
### Test 6
```
User: How much does a website cost?
Bot: The price depends on your project requirements. Please contact us for a customized quotation.
```
###Test 7
```
User: What technologies do you use?
Bot: We use technologies such as Python, JavaScript, React, Flask, MySQL, and PostgreSQL.
```
### Test 8 (Fallback)
```
User: Who is the president of France?
Bot: Sorry, I don't understand your question. Please ask something related to our services.
```
# ✅ Final Testing Result

The chatbot successfully passed all testing scenarios.
```
---

# 📸 Screenshots



## Chatbot Interface
![Chatbot Interface](main/screenshots/interface.png)

## Chat Conversation Example
![Chat Example](main/screenshots/chatbot_messages.png)

# 🚀 Installation and Setup

## 1. Clone Repository

```bash
git clone https://github.com/Said-Abdi/AI-Chatbot.git
```

## 2. Install Requirements

```bash
pip install -r requirements.txt
```
```bash
python -c "import nltk; nltk.download('punkt_tab')"
```
## 3. Run Application
```bash
cd main

```bash
python app.py
```

## 4. Open Browser

```
http://localhost:5000
```

---

# 🔮 Future Improvements

Future versions can include:

- Generative AI integration
- Voice chatbot support
- Multi-language support
- Database conversation history
- User authentication
- Analytics dashboard
- Integration with WhatsApp and Messenger

---

# 📈 Business Value

This chatbot helps businesses by:

✅ Reducing customer support workload  
✅ Providing 24/7 assistance  
✅ Improving customer response time  
✅ Increasing user engagement  
✅ Automating frequently asked questions  


###  🏁 Conclusion

This project successfully implements an AI-powered website chatbot using a retrieval-based NLP model.

The system satisfies the CodeAlpha internship Task 4 requirements by providing instant responses, predefined training patterns, website integration, and chatbot testing for accuracy and user engagement.

The chatbot demonstrates how artificial intelligence can improve customer communication and automate business support services.
---

# 👨‍💻 Developer

**Said Abdisalam Ali**

Developed by Said Abdisalam Ali as part of the CodeAlpha Cloud Computing Internship.

# 📄 License

This project was developed for educational purposes as part of the CodeAlpha Cloud computing Internship.

