let currentState = null;
let correctCount = 0;
let totalCount = 0;
let allStatesData = {};
let currentHintIndex = 0;

// Load all states data when page loads
async function loadStatesData() {
    try {
        const response = await fetch('/api/states');
        allStatesData = await response.json();
        populateStatesList();
    } catch (error) {
        console.error('Error loading states data:', error);
    }
}

// Tab switching
function showTab(tabName) {
    // Hide all tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Show selected tab
    if (tabName === 'quiz') {
        document.getElementById('quiz-mode').classList.add('active');
        document.querySelector('.tab-btn').classList.add('active');
    } else if (tabName === 'browse') {
        document.getElementById('browse-mode').classList.add('active');
        document.querySelectorAll('.tab-btn')[1].classList.add('active');
    }
}

// Quiz Mode Functions
async function loadRandomState() {
    try {
        const response = await fetch('/api/random');
        const data = await response.json();
        currentState = data;
        currentHintIndex = 0;

        document.getElementById('current-state').textContent = data.state;
        document.getElementById('answer-input').value = '';
        document.getElementById('result-area').classList.add('hidden');
        document.getElementById('hint-display').classList.add('hidden');
        document.getElementById('hint-btn').textContent = '💡 Hint';
        document.getElementById('hint-btn').disabled = false;
        document.getElementById('answer-input').focus();
    } catch (error) {
        console.error('Error loading state:', error);
    }
}

function getHint() {
    if (!currentState || !currentState.hints) return;

    if (currentHintIndex < currentState.hints.length) {
        const hintDisplay = document.getElementById('hint-display');
        hintDisplay.textContent = currentState.hints[currentHintIndex];
        hintDisplay.classList.remove('hidden');

        currentHintIndex++;

        // Update button text
        if (currentHintIndex >= currentState.hints.length) {
            document.getElementById('hint-btn').textContent = '💡 No more hints!';
            document.getElementById('hint-btn').disabled = true;
        } else {
            document.getElementById('hint-btn').textContent = `💡 Hint (${currentHintIndex + 1}/4)`;
        }
    }
}

function normalizeString(str) {
    return str.toLowerCase().trim().replace(/[^a-z\s]/g, '');
}

function checkAnswer() {
    const userAnswer = document.getElementById('answer-input').value;
    const correctCapital = currentState.capital;

    if (!userAnswer.trim()) {
        alert('Please enter an answer!');
        return;
    }

    const isCorrect = normalizeString(userAnswer) === normalizeString(correctCapital);

    totalCount++;
    if (isCorrect) {
        correctCount++;
    }

    updateScore();
    displayResult(isCorrect);
}

function showAnswer() {
    totalCount++;
    updateScore();
    displayResult(false, true);
}

function displayResult(isCorrect, showOnly = false) {
    const resultArea = document.getElementById('result-area');
    const resultMessage = document.getElementById('result-message');

    resultArea.classList.remove('hidden');

    if (showOnly) {
        resultMessage.textContent = 'Here\'s the answer:';
        resultMessage.className = '';
        resultMessage.style.background = '#e7f3ff';
        resultMessage.style.color = '#004085';
    } else if (isCorrect) {
        resultMessage.textContent = 'Correct!';
        resultMessage.className = 'correct';
    } else {
        resultMessage.textContent = 'Not quite right.';
        resultMessage.className = 'incorrect';
    }

    document.getElementById('correct-capital').textContent = currentState.capital;
    document.getElementById('capital-reason').textContent = currentState.reason;
}

function updateScore() {
    document.getElementById('correct-count').textContent = correctCount;
    document.getElementById('total-count').textContent = totalCount;
}

function nextQuestion() {
    loadRandomState();
}

// Allow Enter key to submit answer
document.addEventListener('DOMContentLoaded', function() {
    const answerInput = document.getElementById('answer-input');
    if (answerInput) {
        answerInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                checkAnswer();
            }
        });
    }
});

// Browse Mode Functions
function populateStatesList() {
    const statesList = document.getElementById('states-list');
    statesList.innerHTML = '';

    Object.keys(allStatesData).sort().forEach(state => {
        const stateData = allStatesData[state];
        const card = document.createElement('div');
        card.className = 'state-card';
        card.innerHTML = `
            <h3>${state}</h3>
            <div class="capital">Capital: ${stateData.capital}</div>
            <div class="reason">${stateData.reason}</div>
        `;
        statesList.appendChild(card);
    });
}

function filterStates() {
    const searchTerm = normalizeString(document.getElementById('search-input').value);
    const cards = document.querySelectorAll('.state-card');

    cards.forEach(card => {
        const stateName = normalizeString(card.querySelector('h3').textContent);
        const capital = normalizeString(card.querySelector('.capital').textContent);

        if (stateName.includes(searchTerm) || capital.includes(searchTerm)) {
            card.style.display = 'block';
        } else {
            card.style.display = 'none';
        }
    });
}

// Initialize the app
loadStatesData();
loadRandomState();
