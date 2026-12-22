<img src="./dawn.gif" width="100%" alt="Sai Praneeth Reddy • Backend Engineering • Aspiring AI/ML Engineer">

<p align="center">
  <img src="./profile/intro.svg" width="500" alt="Backend engineering · REST APIs · Databases">
</p>

<p align="center"><a href="https://saipraneethreddyalchuri.qzz.io/"><img alt="Portfolio" src="./profile/portfolio.svg" /></a> <a href="https://www.linkedin.com/in/alchuri-sai-praneeth-reddy/"><img alt="LinkedIn" src="./profile/linkedin.svg" /></a> <a href="https://leetcode.com/u/praneethalchuri/"><img alt="LeetCode" src="./profile/leetcode.svg" /></a> <a href="mailto:praneethalchuri@gmail.com"><img alt="Email" src="./profile/email.svg" /></a></p>

## About me

I’m **Sai Praneeth Reddy**, an Integrated M.Tech CSE student at **VIT-AP** in India. I focus on **backend engineering**, REST APIs and relational databases. I enjoy tracing a request from an API endpoint to a SQL query and back. I’m exploring **machine learning** as I work toward becoming an AI/ML engineer.

## Featured projects

<table>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/saipran23/OpenShelf">OpenShelf ↗</a></h3>
<img src="./profile/shelf.gif" width="100%" alt="Search Open Library, save a book and add notes">
<p>A personal library for tracking reading progress, ratings and notes. Book searches use the Open Library API.</p>
<code>Node.js</code> <code>Express</code> <code>PostgreSQL</code>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/saipran23/Drivebox">DriveBox ↗</a></h3>
<img src="./profile/drive.gif" width="100%" alt="Select a file, check available space and route the upload">
<p>A file workspace that checks free space across accounts before routing an upload. It also supports resumable transfers.</p>
<code>TypeScript</code> <code>Express</code> <code>MySQL</code>
</td>
</tr>
</table>

<details>
<summary>Preview the OpenShelf dashboard</summary>

<img src="https://github.com/user-attachments/assets/62295c0f-030e-46a6-9832-54fc5a46804d" alt="OpenShelf dashboard with reading statistics and books" width="100%">

</details>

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

| Area | Tools and languages |
| :--- | :--- |
| **Languages** | <img height="32" src="https://skillicons.dev/icons?i=java,js,ts,py&amp;theme=light" alt=""> <br> Java · JavaScript · TypeScript · Python |
| **Backend** | <img height="32" src="https://skillicons.dev/icons?i=nodejs,express&amp;theme=light" alt=""> <br> Node.js · Express |
| **Databases** | <img height="32" src="https://skillicons.dev/icons?i=postgres,mysql&amp;theme=light" alt=""> <br> PostgreSQL · MySQL |
| **Web** | <img height="32" src="https://skillicons.dev/icons?i=html,css&amp;theme=light" alt=""> <br> HTML · CSS |
| **Tools** | <img height="32" src="https://skillicons.dev/icons?i=git,github,postman,vscode&amp;theme=light" alt=""> <br> Git · GitHub · Postman · VS Code |

## How a book lookup works

<img src="./profile/api.gif" width="100%" alt="A client requests book 42. Express queries PostgreSQL, then returns the title as JSON.">

[Watch the 12-second walkthrough](./request.mp4) · MP4

## GitHub analytics

[Repositories](https://github.com/saipran23?tab=repositories) · [Pull requests](https://github.com/pulls?q=is%3Apr+author%3Asaipran23) · [Achievements](https://github.com/saipran23?tab=achievements)

<img src="./summary.svg" width="100%" alt="Public repositories, commits, pull requests, current streak and top languages by repository">
<img src="./activity.gif" width="100%" alt="Contribution timeline with animated snake, active days and longest streak">

<sub>Commits, pull requests and streaks cover the period shown above. Repository counts reflect public work.</sub>

<details>
<summary>🏆 GitHub trophies and profile views</summary>

[Pair Extraordinaire](https://github.com/saipran23?achievement=pair-extraordinaire&tab=achievements) · [Pull Shark](https://github.com/saipran23?achievement=pull-shark&tab=achievements) · [YOLO](https://github.com/saipran23?achievement=yolo&tab=achievements)

![Profile views](https://komarev.com/ghpvc/?username=saipran23&color=467e98&style=flat-square)

</details>

## Problem solving

<a href="https://leetcode.com/u/praneethalchuri/"><img src="https://leetcard.jacoblin.cool/praneethalchuri?theme=light&amp;ext=heatmap" width="520" alt="LeetCode problems solved by difficulty and activity calendar"></a>

[View my LeetCode profile ↗](https://leetcode.com/u/praneethalchuri/)

## CS foundations

| Subject | How I practice it |
| :--- | :--- |
| **Data Structures & Algorithms (DSA)** | Solve tree, graph and dynamic programming problems on LeetCode. |
| **Object-Oriented Programming (OOP)** | Use Java classes and interfaces to separate responsibilities. |
| **Database Management Systems (DBMS)** | Design tables, normalize data and write SQL joins. |
| **Computer Networks** | Trace HTTP requests and responses over TCP/IP. |
| **Operating Systems** | Study how processes share memory and threads coordinate access to data. |

<details>
<summary>Developer quote</summary>

![Rotating developer quote](https://quotes-github-readme.vercel.app/api?type=horizontal&theme=light)

</details>

## Let’s connect

I’m open to **software engineering and backend internships**.

Reach me at [praneethalchuri@gmail.com](mailto:praneethalchuri@gmail.com) or on [LinkedIn](https://www.linkedin.com/in/alchuri-sai-praneeth-reddy/).

<img src="./profile/footer.svg" width="100%" alt="">
