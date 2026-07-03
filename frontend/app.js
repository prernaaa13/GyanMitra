/* ==========================================================================
   Gyanmitra — frontend app logic
   Talks to the FastAPI backend for content, answer-checking, progress and
   the AI chat endpoint. Uses the browser's Web Speech API for the voice
   chatbot (speech-to-text for the child, text-to-speech for Miko) so voice
   works with zero extra backend cost.
   ========================================================================== */

const API_BASE = ""; // same-origin, backend serves the frontend too

const WORLD_EMOJI = { sprout: "🌼", jungle: "🌴", galaxy: "🚀" };
const WORLD_THEME_CLASS = { sprout: "theme-sprout", jungle: "theme-jungle", galaxy: "theme-galaxy" };

const state = {
  studentName: localStorage.getItem("gm_student") || "",
  worlds: [],
  currentWorld: null,
  currentTopic: null,
  currentDifficulty: null,
  questions: [],
  currentIndex: 0,
  score: 0,
  points: 0,
};

/* ---------------------------- Boot ---------------------------- */

document.addEventListener("DOMContentLoaded", async () => {
  document.getElementById("studentNameInput").value = state.studentName;
  document.getElementById("studentNameInput").addEventListener("change", (e) => {
    state.studentName = e.target.value.trim();
    localStorage.setItem("gm_student", state.studentName);
  });

  await loadWorlds();
  updateHeaderPoints();
  initSpeech();
});

async function api(path, opts = {}) {
  const res = await fetch(API_BASE + path, {
    headers: { "Content-Type": "application/json" },
    ...opts,
  });
  if (!res.ok) throw new Error(`API error ${res.status} on ${path}`);
  return res.json();
}

/* ---------------------------- Landing / world map ---------------------------- */

async function loadWorlds() {
  try {
    state.worlds = await api("/api/worlds");
  } catch (e) {
    console.error(e);
    return;
  }
  const map = document.getElementById("journeyMap");
  map.innerHTML = state.worlds
    .sort((a, b) => a.level - b.level)
    .map(
      (w) => `
      <button class="world-card ${WORLD_THEME_CLASS[w.id] || ""}" onclick="enterWorld('${w.id}')">
        <div>
          <div class="world-emoji">${WORLD_EMOJI[w.id] || "🗺️"}</div>
          <span class="age-tag">Ages ${w.age_range}</span>
          <h3>${w.name}</h3>
          <p class="desc">${w.tagline}</p>
        </div>
        <div class="enter-hint">Enter world →</div>
      </button>`
    )
    .join("");
}

function goHome() {
  showScreen("screen-landing");
}

function showScreen(id) {
  document.querySelectorAll(".screen").forEach((s) => s.classList.add("hidden"));
  document.getElementById(id).classList.remove("hidden");
  window.scrollTo({ top: 0, behavior: "smooth" });
}

/* ---------------------------- World screen ---------------------------- */

async function enterWorld(worldId) {
  const world = await api(`/api/worlds/${worldId}`);
  state.currentWorld = world;
  state.currentTopic = world.topics_detail[0].id;

  const themeClass = WORLD_THEME_CLASS[worldId] || "";
  const banner = document.getElementById("worldBanner");
  banner.className = "world-banner " + themeClass;
  document.getElementById("worldTitle").textContent = `${WORLD_EMOJI[worldId] || ""} ${world.name}`;
  document.getElementById("worldTagline").textContent = world.tagline;

  renderTopicChips(world.topics_detail);
  showScreen("screen-world");

  // Non-readers: greet them out loud automatically
  if (world.age_range === "3-5") {
    speak(world.mascot_line);
  }
  addBotMessageSilently(world.mascot_line);
}

function renderTopicChips(topics) {
  const list = document.getElementById("topicList");
  list.innerHTML = topics
    .map(
      (t) => `<button class="topic-chip ${t.id === state.currentTopic ? "active" : ""}"
                id="chip-${t.id}" onclick="selectTopic('${t.id}')">${t.label}</button>`
    )
    .join("");
}

function selectTopic(topicId) {
  state.currentTopic = topicId;
  document.querySelectorAll(".topic-chip").forEach((c) => c.classList.remove("active"));
  document.getElementById(`chip-${topicId}`).classList.add("active");
}

function goToWorld() {
  if (state.currentWorld) {
    showScreen("screen-world");
  } else {
    goHome();
  }
}

/* ---------------------------- Difficulty + quiz ---------------------------- */

async function selectDifficulty(difficulty) {
  state.currentDifficulty = difficulty;
  const questions = await api(`/api/questions/${state.currentTopic}/${difficulty}`);
  state.questions = questions;
  state.currentIndex = 0;
  state.score = 0;
  state.points = 0;
  showScreen("screen-quiz");
  renderQuestion();
}

function renderQuestion() {
  const q = state.questions[state.currentIndex];
  document.getElementById("quizVisual").textContent = q.visual || "❓";
  document.getElementById("quizPrompt").textContent = q.prompt;
  document.getElementById("quizFeedback").textContent = "";
  document.getElementById("quizFeedback").className = "quiz-feedback";

  const total = state.questions.length;
  document.getElementById("quizProgressLabel").textContent = `Question ${state.currentIndex + 1} of ${total}`;
  document.getElementById("quizProgressFill").style.width = `${(state.currentIndex / total) * 100}%`;
  document.getElementById("quizPoints").textContent = state.points;

  const optWrap = document.getElementById("quizOptions");
  optWrap.className = "quiz-options grid-3";
  optWrap.innerHTML = q.options
    .map(
      (opt, i) => `
      <button class="option-btn" id="opt-${i}" onclick="answerQuestion(${i})">
        ${opt.emoji ? `<span class="opt-emoji">${opt.emoji}</span>` : ""}
        <span>${opt.label}</span>
      </button>`
    )
    .join("");

  // Auto-read aloud for the youngest, pre-reading group
  if (state.currentWorld && state.currentWorld.age_range === "3-5") {
    speakCurrentQuestion();
  }
}

function speakCurrentQuestion() {
  const q = state.questions[state.currentIndex];
  if (!q) return;
  const optionText = q.options.map((o) => o.label).join(", or ");
  speak(`${q.prompt} Your choices are: ${optionText}`);
}

async function answerQuestion(index) {
  const q = state.questions[state.currentIndex];
  document.querySelectorAll(".option-btn").forEach((b) => (b.disabled = true));

  let result;
  try {
    result = await api("/api/check-answer", {
      method: "POST",
      body: JSON.stringify({
        question_id: q.id,
        topic: state.currentTopic,
        difficulty: state.currentDifficulty,
        selected_index: index,
      }),
    });
  } catch (e) {
    console.error(e);
    document.querySelectorAll(".option-btn").forEach((b) => (b.disabled = false));
    return;
  }

  const feedback = document.getElementById("quizFeedback");
  document.getElementById(`opt-${index}`).classList.add(result.correct ? "correct" : "incorrect");
  if (!result.correct) {
    document.getElementById(`opt-${result.correct_index}`).classList.add("correct");
  }

  if (result.correct) {
    state.score += 1;
    state.points += result.points;
    feedback.textContent = "Yes! Well done! ⭐";
    feedback.className = "quiz-feedback good";
    speak("Yes! Well done!");
  } else {
    feedback.textContent = "Almost — let's remember this for next time.";
    feedback.className = "quiz-feedback bad";
    speak("Good try. Let's remember this for next time.");
  }

  document.getElementById("quizPoints").textContent = state.points;

  setTimeout(() => {
    state.currentIndex += 1;
    if (state.currentIndex < state.questions.length) {
      document.querySelectorAll(".option-btn").forEach((b) => (b.disabled = false));
      renderQuestion();
    } else {
      finishQuiz();
    }
  }, 1400);
}

async function finishQuiz() {
  document.getElementById("quizProgressFill").style.width = "100%";
  const total = state.questions.length;

  document.getElementById("resultsSummary").textContent =
    `${state.studentName || "Champion"}, you got ${state.score} out of ${total} correct and earned ${state.points} stars!`;

  const starCount = Math.max(1, Math.round((state.score / total) * 5));
  document.getElementById("resultsStars").textContent = "⭐".repeat(starCount) + "☆".repeat(5 - starCount);

  const headline = document.getElementById("resultsHeadline");
  if (state.score === total) headline.textContent = "Perfect score! 🎉";
  else if (state.score >= total / 2) headline.textContent = "Great work!";
  else headline.textContent = "Nice try — let's practice more!";

  showScreen("screen-results");
  speak(document.getElementById("resultsSummary").textContent);

  addPoints(state.points);

  if (state.studentName) {
    try {
      await api("/api/progress", {
        method: "POST",
        body: JSON.stringify({
          student_name: state.studentName,
          world_id: state.currentWorld.id,
          topic: state.currentTopic,
          difficulty: state.currentDifficulty,
          score: state.score,
          total,
          points: state.points,
        }),
      });
    } catch (e) {
      console.error("Could not save progress", e);
    }
  }
}

function retryDifficulty() {
  selectDifficulty(state.currentDifficulty);
}

/* ---------------------------- Points (local header badge) ---------------------------- */

function addPoints(n) {
  const current = parseInt(localStorage.getItem("gm_points") || "0", 10);
  localStorage.setItem("gm_points", current + n);
  updateHeaderPoints();
}

function updateHeaderPoints() {
  const current = parseInt(localStorage.getItem("gm_points") || "0", 10);
  document.getElementById("studentPointsHeader").textContent = `${current} ⭐`;
}

/* ---------------------------- Progress screen ---------------------------- */

async function showProgress() {
  if (!state.studentName) {
    goHome();
    document.getElementById("studentNameInput").focus();
    return;
  }
  const data = await api(`/api/progress/${encodeURIComponent(state.studentName)}`);
  document.getElementById("progressStudentLine").textContent = `Showing progress for ${data.student_name}`;
  document.getElementById("progressTotal").textContent = `Total stars earned: ${data.total_points} ⭐`;

  const list = document.getElementById("progressHistory");
  if (data.history.length === 0) {
    list.innerHTML = `<p>No activities completed yet — go explore a world!</p>`;
  } else {
    list.innerHTML = data.history
      .map(
        (h) => `
        <div class="progress-row">
          <div><span class="tag">${h.world_id} · ${h.topic}</span><br>${h.score}/${h.total} correct</div>
          <div><span class="tag">${h.difficulty}</span><br>+${h.points} ⭐</div>
        </div>`
      )
      .join("");
  }
  showScreen("screen-progress");
}

/* ============================================================
   Voice-enabled AI chatbot (Miko)
   Uses Web Speech API: SpeechRecognition for the child's voice input,
   SpeechSynthesis for Miko's spoken replies. Falls back to text-only
   input if the browser doesn't support recognition.
   ============================================================ */

let recognition = null;
let isListening = false;

function initSpeech() {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) {
    document.getElementById("chatHint").textContent = "Voice input isn't supported in this browser — type instead!";
    document.getElementById("micBtn").disabled = true;
    return;
  }
  recognition = new SR();
  recognition.lang = "en-IN";
  recognition.interimResults = false;
  recognition.maxAlternatives = 1;

  recognition.onresult = (event) => {
    const transcript = event.results[0][0].transcript;
    document.getElementById("chatTextInput").value = transcript;
    sendChatText();
  };
  recognition.onend = () => setListening(false);
  recognition.onerror = () => setListening(false);
}

function toggleListening() {
  if (!recognition) return;
  if (isListening) {
    recognition.stop();
  } else {
    setListening(true);
    recognition.start();
  }
}

function setListening(value) {
  isListening = value;
  document.getElementById("micBtn").classList.toggle("listening", value);
  document.getElementById("chatHint").textContent = value ? "Listening... speak now!" : "Tap the mic and ask Miko anything!";
}

function toggleChat() {
  document.getElementById("chatPanel").classList.toggle("hidden");
}

function sendChatText() {
  const input = document.getElementById("chatTextInput");
  const message = input.value.trim();
  if (!message) return;
  input.value = "";
  addChatMessage(message, "user");
  sendMessageToBot(message);
}

function addChatMessage(text, who) {
  const wrap = document.getElementById("chatMessages");
  const div = document.createElement("div");
  div.className = `chat-msg ${who}`;
  div.textContent = text;
  wrap.appendChild(div);
  wrap.scrollTop = wrap.scrollHeight;
}

function addBotMessageSilently(text) {
  // Used for automatic greetings without triggering a network round-trip
  document.getElementById("chatPanel"); // ensure panel exists
  addChatMessage(text, "bot");
}

async function sendMessageToBot(message) {
  const ageGroup = state.currentWorld ? state.currentWorld.age_range : "6-9";
  const worldName = state.currentWorld ? state.currentWorld.name : null;
  const topic = state.currentTopic;

  try {
    const data = await api("/api/chat", {
      method: "POST",
      body: JSON.stringify({ message, age_group: ageGroup, world_name: worldName, topic }),
    });
    addChatMessage(data.reply, "bot");
    speak(data.reply);
  } catch (e) {
    console.error(e);
    addChatMessage("Oops, I couldn't hear that. Can you try again?", "bot");
  }
}

function speak(text) {
  if (!window.speechSynthesis) return;
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(text);
  utter.rate = 0.95;
  utter.pitch = 1.15;
  window.speechSynthesis.speak(utter);
}
