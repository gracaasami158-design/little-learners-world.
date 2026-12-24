import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Little Learners World",
    page_icon="🌈",
    layout="wide"
)

html_code = """
<!DOCTYPE html>
<html>
<head>
<style>
body {
    font-family: 'Comic Sans MS', sans-serif;
    background: linear-gradient(135deg, #ffe0f0, #dff5ff);
    text-align: center;
    color: #493568;
}

h1 {
    color: #ff55a5;
    font-size: 42px;
}

h2 {
    color: #8055d9;
}

.card {
    background: white;
    border-radius: 20px;
    padding: 20px;
    margin: 12px;
    box-shadow: 0 4px 10px #0001;
}

button {
    background: #ff79b8;
    color: white;
    border: none;
    border-radius: 15px;
    padding: 13px 18px;
    margin: 6px;
    font-size: 17px;
    cursor: pointer;
}

button:hover {
    background: #c46bff;
}

.letter {
    background: #ffffff;
    color: #8055d9;
    font-size: 25px;
    width: 65px;
    height: 65px;
    border-radius: 15px;
    border: 2px solid #ffb5d8;
}

.big {
    font-size: 65px;
    color: #ff55a5;
}

#message {
    font-size: 23px;
    color: #ff55a5;
}

</style>
</head>

<body>

<h1>🌈 Little Learners World 🌈</h1>
<h3>✨ Learn, Sing, Play and Have Fun! ✨</h3>

<div class="card">
<h2>🔤 Learn the Alphabet</h2>
<p>Click any letter to hear its name and an example word!</p>
<div id="alphabet"></div>
<div class="big" id="letterDisplay">A</div>
<h2 id="wordDisplay">A is for Apple 🍎</h2>
<button onclick="speak(currentLetter + ' is for ' + currentWord)">
🔊 Hear Letter
</button>
</div>

<div class="card">
<h2>🔢 Learn Numbers</h2>
<p>Choose a number and learn how to say it!</p>
<div id="numbers"></div>
<div class="big" id="numberDisplay">1</div>
<h2 id="numberWord">One ☝️</h2>
<button onclick="speak(currentNumberWord)">
🔊 Hear Number
</button>
</div>

<div class="card">
<h2>🎵 Learning Songs</h2>
<p>Choose a song and sing along!</p>

<button onclick="playSong('abc')">🎶 ABC Song</button>

<button onclick="playSong('count')">🔢 Counting Song</button>

<button onclick="playSong('colors')">🌈 Colors Song</button>

<button onclick="stopSong()">⏹ Stop Song</button>

<p id="songMessage">Choose your favourite song!</p>
</div>

<div class="card">
<h2>🎮 Test Your Knowledge!</h2>
<p id="question">Which letter comes after A?</p>

<button onclick="answer('B')">B</button>
<button onclick="answer('C')">C</button>
<button onclick="answer('D')">D</button>

<p id="message"></p>
<button onclick="newQuestion()">Next Question ⭐</button>
</div>

<div class="card">
<h2>⭐ Great Job, Little Learner!</h2>
<p>Keep learning and collecting stars!</p>
<h1>🌟 🌟 🌟</h1>
</div>

<script>

let alphabet = [
["A","Apple 🍎"], ["B","Ball ⚽"],
["C","Cat 🐱"], ["D","Dog 🐶"],
["E","Elephant 🐘"], ["F","Fish 🐟"],
["G","Grapes 🍇"], ["H","House 🏠"],
["I","Ice cream 🍦"], ["J","Juice 🧃"],
["K","Kite 🪁"], ["L","Lion 🦁"],
["M","Monkey 🐵"], ["N","Nest 🪺"],
["O","Orange 🍊"], ["P","Penguin 🐧"],
["Q","Queen 👑"], ["R","Rabbit 🐰"],
["S","Sun ☀️"], ["T","Tiger 🐯"],
["U","Umbrella ☂️"], ["V","Van 🚐"],
["W","Watermelon 🍉"], ["X","Xylophone 🎼"],
["Y","Yo-yo 🪀"], ["Z","Zebra 🦓"]
];

let currentLetter = "A";
let currentWord = "Apple";

let numbers = [
"One","Two","Three","Four","Five",
"Six","Seven","Eight","Nine","Ten",
"Eleven","Twelve","Thirteen","Fourteen",
"Fifteen","Sixteen","Seventeen","Eighteen",
"Nineteen","Twenty"
];

let currentNumberWord = "One";

let alphabetDiv = document.getElementById("alphabet");

alphabet.forEach(item => {
    let button = document.createElement("button");
    button.className = "letter";
    button.innerText = item[0];

    button.onclick = function() {
        currentLetter = item[0];
        currentWord = item[1].split(" ")[0];

        document.getElementById("letterDisplay").innerText = item[0];
        document.getElementById("wordDisplay").innerText =
            item[0] + " is for " + item[1];

        speak(item[0] + " is for " + currentWord);
    };

    alphabetDiv.appendChild(button);
});

let numberDiv = document.getElementById("numbers");

for(let i = 1; i <= 20; i++) {
    let button = document.createElement("button");

    button.innerText = i;

    button.onclick = function() {
        currentNumberWord = numbers[i-1];

        document.getElementById("numberDisplay").innerText = i;
        document.getElementById("numberWord").innerText =
            numbers[i-1];

        speak(numbers[i-1]);
    };

    numberDiv.appendChild(button);
}

function speak(text) {
    speechSynthesis.cancel();

    let speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-US";
    speech.rate = 0.8;

    speechSynthesis.speak(speech);
}

let songs = {
    abc: "A B C D E F G, sing the alphabet with me! H I J K L M N O P, learning letters is fun for me! Q R S, T U V, W X Y and Z! Now we know our ABCs, come and sing along with me!",

    count: "One two three, count with me! Four five six, happy as can be! Seven eight nine and ten, let's count them all again! Counting numbers is such fun, learning never has to be done!",

    colors: "Red like an apple, blue like the sky, yellow like sunshine way up high! Green like the grass, pink like a flower, colors make our world beautiful every hour!"
};

function playSong(name) {
    speechSynthesis.cancel();

    document.getElementById("songMessage").innerText =
        "🎵 Now singing: " + name + " song!";

    let song = new SpeechSynthesisUtterance(songs[name]);

    song.lang = "en-US";
    song.rate = 0.75;
    song.pitch = 1.3;

    speechSynthesis.speak(song);
}

function stopSong() {
    speechSynthesis.cancel();

    document.getElementById("songMessage").innerText =
        "Song stopped!";
}

let questions = [
{q:"Which letter comes after A?", a:"B", options:["B","C","D"]},
{q:"Which letter comes after C?", a:"D", options:["A","D","F"]},
{q:"What number comes after 4?", a:"5", options:["3","5","8"]},
{q:"What number comes before 10?", a:"9", options:["8","9","11"]},
{q:"Which letter starts Apple?", a:"A", options:["A","B","C"]}
];

let currentQuestion = 0;

function newQuestion() {
    currentQuestion = Math.floor(Math.random() * questions.length);

    let q = questions[currentQuestion];

    document.getElementById("question").innerText = q.q;

    let buttons = document.querySelectorAll(".card:nth-of-type(4) button");

    buttons[0].innerText = q.options[0];
    buttons[0].onclick = () => answer(q.options[0]);

    buttons[1].innerText = q.options[1];
    buttons[1].onclick = () => answer(q.options[1]);

    buttons[2].innerText = q.options[2];
    buttons[2].onclick = () => answer(q.options[2]);

    document.getElementById("message").innerText = "";
}

function answer(choice) {
    let q = questions[currentQuestion];

    if(choice === q.a) {
        document.getElementById("message").innerText =
            "🎉 Correct! Amazing job! ⭐";

        speak("Correct! Amazing job!");
    } else {
        document.getElementById("message").innerText =
            "💗 Try again! You can do it!";
    }
}

</script>

</body>
</html>
"""

components.html(html_code, height=1700, scrolling=True)
