<img src="./dawn.gif" width="100%" alt="Sai Praneeth Reddy • Backend Engineering • Aspiring AI/ML Engineer">

<p align="center">
  <a href="https://saipraneethreddyalchuri.qzz.io/">Portfolio</a>
  &nbsp; · &nbsp;
  <a href="https://www.linkedin.com/in/alchuri-sai-praneeth-reddy/">LinkedIn</a>
  &nbsp; · &nbsp;
  <a href="https://leetcode.com/u/praneethalchuri/">LeetCode</a>
  &nbsp; · &nbsp;
  <a href="mailto:praneethalchuri@gmail.com">Email</a>
</p>

## About me

I’m **Sai Praneeth Reddy**, an Integrated M.Tech CSE student at **VIT-AP** in India. I focus on **backend engineering**, REST APIs and relational databases. I’m exploring machine learning as I work toward becoming an AI/ML engineer.

I like tracing a request from an API endpoint to a SQL query and back. [Watch a book lookup in 12 seconds ↗](./request.mp4) · MP4

## Featured projects

| Project | What happens behind the scenes |
| :--- | :--- |
| [**OpenShelf**](https://github.com/saipran23/OpenShelf) | Readers search the Open Library API, save books and track their reading. PostgreSQL stores reading status, ratings and notes. |
| [**DriveBox**](https://github.com/saipran23/Drivebox) | A file workspace brings multiple storage accounts together. The backend checks available space to choose where to upload a file and supports resumable uploads. |

<details>
<summary><b>Inside OpenShelf</b> · How many books does a reader have in each reading status?</summary>

Here’s an example query using OpenShelf’s PostgreSQL schema. The application passes the reader’s ID as `$1`.

```sql
SELECT reading_status, COUNT(*) AS book_count
FROM books
WHERE user_id = $1
GROUP BY reading_status
ORDER BY book_count DESC;
```

Filtering by reader before grouping keeps the counts specific to one library.

</details>

## Tech stack

| Area | Technologies |
| :--- | :--- |
| **Languages** | Java · JavaScript · TypeScript · Python |
| **Backend** | Node.js · Express |
| **Databases** | PostgreSQL · MySQL |
| **Web** | HTML · CSS |
| **Tools** | Git · GitHub · Postman · VS Code |

## GitHub analytics

**Contribution timeline** · [Repositories](https://github.com/saipran23?tab=repositories) · [Achievements](https://github.com/saipran23?tab=achievements)

<p align="center">
  <a href="https://github.com/saipran23">
    <img src="./activity.gif" width="100%" alt="GitHub contributions, active days and longest streak">
  </a>
</p>

## CS foundations

| Subject | How I practice it |
| :--- | :--- |
| **Data Structures & Algorithms (DSA)** | Solve tree, graph and dynamic programming problems on LeetCode. |
| **Object-Oriented Programming (OOP)** | Use Java classes and interfaces to separate responsibilities. |
| **Database Management Systems (DBMS)** | Design tables, normalize data and write SQL joins. |
| **Computer Networks** | Trace HTTP requests and responses over TCP/IP. |
| **Operating Systems** | Study how processes share memory and threads coordinate access to data. |

## Let’s connect

I’m open to **software engineering and backend internships**.

Reach me at [praneethalchuri@gmail.com](mailto:praneethalchuri@gmail.com) or on [LinkedIn](https://www.linkedin.com/in/alchuri-sai-praneeth-reddy/).
