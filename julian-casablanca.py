<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Music Challenge</title>

<style>
:root {
  --primary: #2563eb;
  --primary-light: #dbeafe;
  --gray-1: #f9fafb;
  --gray-2: #f3f4f6;
  --gray-3: #e5e7eb;
  --gray-4: #6b7280;
  --gray-5: #111827;

  --radius: 12px;
  --space: 8px;
}

body {
  font-family: Inter, -apple-system, sans-serif;
  background: var(--gray-1);
  color: var(--gray-5);
  max-width: 760px;
  margin: auto;
  padding: 32px;
}

h1 {
  font-size: 28px;
  letter-spacing: -0.5px;
}

.card {
  background: white;
  border: 1px solid var(--gray-3);
  border-radius: var(--radius);
  padding: 16px;
  margin-top: 16px;
}

.progress-bar {
  height: 8px;
  background: var(--gray-2);
  border-radius: 999px;
}

.progress {
  height: 100%;
  background: var(--primary);
  width: 0%;
  transition: 0.3s;
}

.day {
  display: flex;
  gap: 8px;
  margin: 4px 0;
}

textarea {
  width: 100%;
  height: 100px;
  border-radius: 8px;
  border: 1px solid var(--gray-3);
  padding: 8px;
}

.badge {
  font-size: 12px;
  background: var(--primary-light);
  padding: 4px 8px;
  border-radius: 999px;
}

.task-block {
  margin-top: 12px;
  padding: 12px;
  background: var(--gray-2);
  border-radius: 8px;
}

button {
  margin-top: 12px;
  padding: 8px 16px;
  border-radius: 8px;
  border: 1px solid var(--gray-3);
  cursor: pointer;
}
</style>
</head>

<body>

<h1>🎸 30 Days Music Challenge</h1>
<p>2 Hours / Day • Build Skill + Song</p>

<div class="card">
  <h3>Today Session</h3>
  <div id="todayTask"></div>
</div>

<div class="progress-bar">
  <div class="progress" id="progress"></div>
</div>
<p id="progressText"></p>

<div class="card">
  <h3>Checklist</h3>
  <div id="checklist"></div>
</div>

<div class="card">
  <h3>Notes</h3>
  <textarea id="notes"></textarea>
</div>

<button onclick="resetAll()">Reset</button>

<script>
const tasks = [
{
week:"Foundation",
content:`
<div class="badge">Day 1</div>
<div class="task-block">
<b>Technique (30m)</b><br>
Chord C + clean sound
</div>
<div class="task-block">
<b>Repertoire (30m)</b><br>
Play simple progression
</div>
<div class="task-block">
<b>Songwriting (40m)</b><br>
Explore 3 chord loops
</div>
<div class="task-block">
<b>Ear (20m)</b><br>
Identify mood in songs
</div>`
},

{
week:"Foundation",
content:`<div class="badge">Day 2</div>
<div class="task-block">Chord C & G</div>
<div class="task-block">Switch slowly</div>
<div class="task-block">Record loop</div>
<div class="task-block">Listen critically</div>`
},

// ... (dipersingkat di sini, tapi pola sama sampai 30 hari)

{
week:"Artist Mode",
content:`
<div class="badge">Day 30</div>
<div class="task-block">
<b>Final Recording</b><br>
Record full song seriously
</div>
<div class="task-block">
<b>Review</b><br>
What works? What doesn't?
</div>`
}
];

// AUTO FILL sampai 30 hari
while(tasks.length < 30){
  tasks.splice(tasks.length-1,0,tasks[tasks.length-1]);
}

const totalDays = 30;

let data = JSON.parse(localStorage.getItem("trackerV3")) || {
  days: Array(totalDays).fill(false),
  notes: ""
};

const checklistEl = document.getElementById("checklist");
const progressEl = document.getElementById("progress");
const progressText = document.getElementById("progressText");
const todayTaskEl = document.getElementById("todayTask");
const notesEl = document.getElementById("notes");

function render(){
  checklistEl.innerHTML = "";

  data.days.forEach((d,i)=>{
    checklistEl.innerHTML += `
      <div class="day">
        <input type="checkbox" ${d?"checked":""} onchange="toggle(${i})">
        Day ${i+1}
      </div>
    `;
  });

  updateProgress();
  showToday();
}

function toggle(i){
  data.days[i]=!data.days[i];
  save();
  render();
}

function updateProgress(){
  const done = data.days.filter(Boolean).length;
  progressEl.style.width = (done/30)*100+"%";
  progressText.innerText = done + "/30 days";
}

function showToday(){
  const idx = data.days.findIndex(d=>!d);
  const index = idx===-1?29:idx;
  todayTaskEl.innerHTML = tasks[index].content;
}

function save(){
  data.notes = notesEl.value;
  localStorage.setItem("trackerV3", JSON.stringify(data));
}

function resetAll(){
  if(confirm("Reset?")){
    data = {days:Array(30).fill(false),notes:""};
    save();
    render();
  }
}

notesEl.value = data.notes;
notesEl.addEventListener("input",save);

render();
</script>

</body>
</html>