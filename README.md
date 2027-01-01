SocialSphere – Social Media Platform

A Full-Stack Social Networking Application Built Using Python Flask and MongoDB.

A modern social media web application developed using Python Flask and MongoDB. SocialSphere allows users to create accounts, share posts, interact with other users, and build their online community.

Project Overview

SocialSphere is a web-based social networking platform designed to provide users with an interactive space to connect and communicate. The application uses MongoDB to store user information, posts, likes, comments, and follow relationships.

Dashboard Preview

![SpaceSphere Dashboard](1798816705201.png)


Key Features

- User Registration and Login
- Secure Password Hashing
- Create and Publish Posts
- Share Posts with Images
- Like and Unlike Posts
- Comment on Posts
- Delete Your Own Posts
- User Profile Management
- Follow and Unfollow Users
- Community News Feed
- MongoDB Database Integration
- Responsive User Interface

Technologies Used

Frontend

- HTML5
- CSS3
- JavaScript

Backend

- Python
- Flask

Database

- MongoDB
- PyMongo

Development Tools

- Visual Studio Code
- Git
- GitHub

MongoDB Implementation

MongoDB is used as the primary database for storing and managing application data.

The project includes the following collections:

1. Users Collection

- User ID
- Username
- Email
- Password
- Followers
- Following
- Account Creation Date

2. Posts Collection

- Post ID
- User ID
- Post Content
- Image URL
- Likes
- Comments
- Post Creation Date

MongoDB provides flexible document-based storage for managing social media information.

Application Workflow

1. Users register or log in to the platform.
2. User information is stored in MongoDB.
3. Authenticated users can create and publish posts.
4. Other users can like and comment on posts.
5. Users can explore profiles and follow other members.
6. The community feed displays published posts.

Project Structure

SocialSphere/
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   └── profile.html
│
└── static/
    └── css/
        └── style.css

Installation and Setup

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Navigate to the Project Folder

cd SocialSphere

Step 3: Create a Virtual Environment

python -m venv venv

Step 4: Activate the Environment

venv\Scripts\activate

Step 5: Install Dependencies

pip install -r requirements.txt

Step 6: Configure MongoDB

Configure your local MongoDB server or MongoDB Atlas connection string using the MONGO_URI environment variable.

Step 7: Run the Application

python app.py

Open your browser and visit:

http://127.0.0.1:5000

Future Enhancements

- Real-time Chat and Messaging
- Notifications System
- Profile Picture Upload
- Search Users and Posts
- Image Storage Integration
- Improved Feed Recommendations

Learning Outcomes

- Practical implementation of MongoDB.
- Understanding NoSQL database architecture.
- Flask backend development.
- Database connectivity using PyMongo.
- User authentication and session management.
- CRUD operations using MongoDB.
- Full-stack web application development.

Author

Syeda Sanobar

GitHub: "Add Your GitHub Profile Link" (https://github.com/)

---

Developed as a practical project to explore MongoDB database integration and full-stack web development.
