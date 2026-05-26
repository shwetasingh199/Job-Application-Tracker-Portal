# 💼 Job Application Tracker Portal

An industry-level **Job Application Tracking System** built using **Streamlit, Python, and MongoDB** to help students and professionals efficiently manage job applications, interview stages, resumes, and analytics.

---

# 🚀 Features

✅ User Authentication (Login/Register)  
✅ Add Job Applications  
✅ Edit/Delete Applications  
✅ Search & Filter Applications  
✅ Resume Upload & Download  
✅ Dashboard Analytics  
✅ Interactive Charts with Plotly  
✅ ATS-Style Kanban Pipeline  
✅ MongoDB Database Integration  
✅ Responsive Professional UI  
✅ Secure Password Hashing with Bcrypt  

---

# 🖥️ Tech Stack

| Technology | Usage |
|------------|-------|
| Python | Backend Logic |
| Streamlit | Frontend UI |
| MongoDB Atlas | Database |
| PyMongo | Database Connectivity |
| Plotly | Data Visualization |
| Pandas | Data Handling |
| Bcrypt | Password Security |
| CSS | UI Styling |

---

# 📂 Project Structure

```bash
Job-Application-Tracker-Portal/
│
├── auth/
│   ├── login.py
│   ├── register.py
│
├── database/
│   └── mongodb.py
│
├── pages/
│   ├── dashboard.py
│   ├── add_job.py
│   ├── applications.py
│   ├── analytics.py
│   └── kanban.py
│
├── assets/
│   └── styles.css
│
├── uploads/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/Job-Application-Tracker-Portal.git

cd Job-Application-Tracker-Portal
```

---

## 2️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Setup MongoDB

Create `.env` file:

```env
MONGO_URI=your_mongodb_connection_string
DB_NAME=job_tracker
```

---

## 5️⃣ Run Application

```bash
streamlit run app.py
```

---

# 🌐 Local URL

```bash
http://localhost:8501
```

---

# 📊 Dashboard Features

- Total Applications
- Offers Received
- Rejections
- Interview Tracking
- Recent Applications
- Status Analytics

---

# 📌 Application Pipeline

Applications are categorized into:

```text
Applied → Interview → Offer → Rejected
```

using a Kanban-style workflow.

---

# 🔐 Authentication

The system includes:

- User Registration
- Secure Login
- Password Hashing using Bcrypt
- Session-based Authentication

---

# 📈 Analytics

Interactive charts include:

✅ Pie Chart  
✅ Bar Graph  
✅ Status Distribution  
✅ Company-wise Analysis  

---

# 📤 Resume Upload System

Users can:

- Upload resumes
- Download resumes
- Store resume paths in MongoDB

---

# 🧠 Industry-Level Concepts Used

- CRUD Operations
- Database Management
- Authentication
- Session Handling
- Data Visualization
- File Handling
- UI/UX Design
- Search & Filtering
- Modular Architecture

---

# 📷 Screenshots

## 📝 Register Page

<img width="1838" height="798" alt="P1 O s1" src="https://github.com/user-attachments/assets/db3be176-4c79-43ff-8c44-15c6bcf038ce" />

---

## 🔑 Login Page

<img width="1841" height="839" alt="P1 O s2" src="https://github.com/user-attachments/assets/dcbfa290-4c4b-4c36-99ba-4edbc06d8303" />

---

## 📊 Dashboard

<img width="1914" height="830" alt="P1 O s3" src="https://github.com/user-attachments/assets/1ca12272-0e99-4b5e-8c15-70c99ce40784" />


---

## 📋Add Job

<img width="1428" height="844" alt="P1 O s4" src="https://github.com/user-attachments/assets/221fead0-d16c-4414-9dbd-292d2721c54b" />

---

## 📋 Applications Page


<img width="1901" height="828" alt="P1 O s5" src="https://github.com/user-attachments/assets/f891f6cd-0800-4e44-a12a-dc99116e89e6" />

## Edit application

<img width="1550" height="856" alt="P1 O s6" src="https://github.com/user-attachments/assets/900332a2-fbef-4237-99f2-30d7b6c55c07" />

---

## 📈 Analytics

<img width="1891" height="894" alt="P1 O s7" src="https://github.com/user-attachments/assets/f2072b39-e723-42aa-81d8-c77e52458b4f" />

## Applications by company

<img width="1478" height="652" alt="P1 O s8" src="https://github.com/user-attachments/assets/9ed15898-1fce-49ce-aa7e-4dedb316de0e" />

## Statistics

<img width="1882" height="543" alt="P1 O s9" src="https://github.com/user-attachments/assets/4c1b192f-7387-4c87-9a93-6880af8f427f" />

---

## 🧩 Kanban Board

<img width="1867" height="848" alt="P1 O s10" src="https://github.com/user-attachments/assets/489daf8f-1403-45b0-8642-87328f3bb919" />

---

## Mongodb

<img width="1871" height="952" alt="P1 O s11" src="https://github.com/user-attachments/assets/fd3e998d-b498-4ee8-b187-55f1456e6dd5" />

---

# 🛠️ Future Improvements

- Email Notifications
- AI Resume Matching
- Job Description Keyword Extraction
- Resume ATS Score
- Calendar Reminders
- Streamlit Cloud Deployment
- Multi-user Admin Panel

---

# 🧪 Testing Checklist

✅ Registration Working  
✅ Login Working  
✅ MongoDB Connected  
✅ CRUD Operations Working  
✅ Analytics Working  
✅ Resume Upload Working  
✅ Filters Working  
✅ Kanban Board Working  

---

# 📚 Learning Outcomes

This project helped in understanding:

- Full Stack Development
- Database Connectivity
- Python Web Apps
- Streamlit Framework
- MongoDB CRUD
- Authentication Systems
- Data Analytics
- Real-world Project Architecture

---

# 💡 Real World Applications

- Student Placement Tracking
- Internship Management
- Career Progress Monitoring
- Lightweight ATS Systems
- Recruitment Workflow Management

---

# 👩‍💻 Author

Shweta Singh

---

# ⭐ Support

If you liked this project:

⭐ Star the repository  
🍴 Fork the project  
📢 Share with others  

---

# 📄 License

This project is developed for educational and portfolio purposes.
