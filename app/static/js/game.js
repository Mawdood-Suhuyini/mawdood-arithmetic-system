// ELEMENTS

const answerDisplay =
    document.getElementById("answer-display");

const timerDisplay =
    document.getElementById("timer");

const scoreDisplay =
    document.getElementById("score");

const questionDisplay =
    document.getElementById("question");

const questionNumberDisplay =
    document.getElementById("question-number");

const feedbackDisplay =
    document.getElementById("feedback");

const correctSound =
    document.getElementById("correct-sound");

const wrongSound =
    document.getElementById("wrong-sound");

const backgroundSound =
    document.getElementById("background-sound");

const keys =
    document.querySelectorAll(".key");


// GAME VARIABLES

let currentAnswer = "";

let correctAnswer = null;

let score = 0;

let questionNumber = 1;

let correctAnswers = 0;

let wrongAnswers = 0;

let totalQuestions = 0;

let timeRemaining =
    Number(gameSettings.duration);

let timerInterval;

let gameFinished = false;


// BACKGROUND SOUND

function setupBackgroundSound() {

    if (gameSettings.sound === "mute") {

        console.log("Background sound is muted.");

        return;
    }


    const soundFiles = {

        sound1:
            "/static/audio/sound1.mp3",

        sound2:
            "/static/audio/sound2.mp3",

        sound3:
            "/static/audio/sound3.mp3"

    };


    const selectedSound =
        soundFiles[gameSettings.sound];


    if (!selectedSound) {

        console.log(
            "No valid background sound selected."
        );

        return;
    }


    backgroundSound.src =
        selectedSound;

    backgroundSound.loop = true;

    backgroundSound.volume = 0.25;


    console.log(
        "Selected background sound:",
        selectedSound
    );

}


// START BACKGROUND SOUND

function startBackgroundSound() {

    if (
        gameSettings.sound === "mute" ||
        !backgroundSound.src
    ) {

        return;
    }


    backgroundSound.play()
        .then(function () {

            console.log(
                "Background sound started."
            );

        })
        .catch(function (error) {

            console.log(
                "Browser blocked automatic audio:",
                error
            );

        });

}


// LOAD QUESTION

async function loadQuestion() {

    try {

        questionDisplay.textContent =
            "Loading...";


        const url =
            `/api/question?operation=${encodeURIComponent(gameSettings.operation)}&level=${encodeURIComponent(gameSettings.level)}`;


        console.log(
            "Requesting question:",
            url
        );


        const response =
            await fetch(url);


        if (!response.ok) {

            throw new Error(
                `Server returned ${response.status}`
            );

        }


        const data =
            await response.json();


        console.log(
            "Received question:",
            data
        );


        questionDisplay.textContent =
            data.question;


        correctAnswer =
            Number(data.answer);


        currentAnswer = "";

        updateAnswerDisplay();


        questionNumberDisplay.textContent =
            questionNumber;


        feedbackDisplay.textContent = "";

    }

    catch (error) {

        console.error(
            "QUESTION ERROR:",
            error
        );


        questionDisplay.textContent =
            "Unable to load question";


        feedbackDisplay.textContent =
            "Please refresh the game.";

    }

}


// KEYPAD

keys.forEach(function (key) {

    key.addEventListener(
        "click",
        function () {

            if (gameFinished) {

                return;

            }


            // Start music after
            // user's first interaction

            startBackgroundSound();


            const value =
                key.textContent.trim();


            // DELETE

            if (value === "←") {

                currentAnswer =
                    currentAnswer.slice(0, -1);

                updateAnswerDisplay();

                return;

            }


            // SUBMIT

            if (value === "✓") {

                submitAnswer();

                return;

            }


            // NUMBER

            if (
                value >= "0" &&
                value <= "9"
            ) {

                if (
                    currentAnswer.length < 6
                ) {

                    currentAnswer += value;

                    updateAnswerDisplay();

                }

            }

        }
    );

});


// ANSWER DISPLAY

function updateAnswerDisplay() {

    answerDisplay.textContent =
        currentAnswer || "_";

}


// SUBMIT ANSWER

function submitAnswer() {

    if (
        currentAnswer === "" ||
        gameFinished ||
        correctAnswer === null
    ) {

        return;

    }


    const userAnswer =
        Number(currentAnswer);


    totalQuestions++;


    // CORRECT

    if (
        userAnswer === correctAnswer
    ) {

        score++;

        correctAnswers++;


        scoreDisplay.textContent =
            score;


        feedbackDisplay.textContent =
            "✓ Correct!";


        feedbackDisplay.style.color =
            "#16a34a";


        playCorrectSound();

    }


    // WRONG

    else {

        wrongAnswers++;


        feedbackDisplay.textContent =
            "✗ Wrong!";


        feedbackDisplay.style.color =
            "#dc2626";


        playWrongSound();

    }


    questionNumber++;

    currentAnswer = "";

    updateAnswerDisplay();


    setTimeout(function () {

        if (!gameFinished) {

            loadQuestion();

        }

    }, 500);

}


// CORRECT SOUND

function playCorrectSound() {

    if (!correctSound) {

        return;

    }


    correctSound.currentTime = 0;


    correctSound.play()
        .catch(function (error) {

            console.log(
                "Correct sound blocked:",
                error
            );

        });

}


// WRONG SOUND

function playWrongSound() {

    if (!wrongSound) {

        return;

    }


    wrongSound.currentTime = 0;


    wrongSound.play()
        .catch(function (error) {

            console.log(
                "Wrong sound blocked:",
                error
            );

        });

}


// TIMER

function startTimer() {

    updateTimerDisplay();


    timerInterval =
        setInterval(function () {

            if (timeRemaining <= 0) {

                clearInterval(
                    timerInterval
                );

                endGame();

                return;

            }


            timeRemaining--;


            updateTimerDisplay();

        }, 1000);

}


// TIMER DISPLAY

function updateTimerDisplay() {

    const minutes =
        Math.floor(
            timeRemaining / 60
        );


    const seconds =
        timeRemaining % 60;


    timerDisplay.textContent =
        String(minutes).padStart(2, "0")
        + ":"
        + String(seconds).padStart(2, "0");

}


// END GAME

function endGame() {

    if (gameFinished) {

        return;

    }


    gameFinished = true;


    clearInterval(
        timerInterval
    );


    if (backgroundSound) {

        backgroundSound.pause();

    }


    const resultsUrl =
        `/results?score=${score}` +
        `&questions=${totalQuestions}` +
        `&correct=${correctAnswers}` +
        `&wrong=${wrongAnswers}` +
        `&operation=${encodeURIComponent(gameSettings.operation)}` +
        `&level=${encodeURIComponent(gameSettings.level)}` +
        `&duration=${gameSettings.duration}` +
        `&player_name=${encodeURIComponent(gameSettings.playerName)}`;

    window.location.href =
        resultsUrl;

}


// KEYBOARD

document.addEventListener(
    "keydown",
    function (event) {

        if (gameFinished) {

            return;

        }


        // Start music after
        // keyboard interaction

        startBackgroundSound();


        // NUMBER

        if (
            event.key >= "0" &&
            event.key <= "9"
        ) {

            if (
                currentAnswer.length < 6
            ) {

                currentAnswer +=
                    event.key;

                updateAnswerDisplay();

            }

        }


        // BACKSPACE

        else if (
            event.key === "Backspace"
        ) {

            currentAnswer =
                currentAnswer.slice(0, -1);

            updateAnswerDisplay();

        }


        // ENTER

        else if (
            event.key === "Enter"
        ) {

            submitAnswer();

        }

    }
);


// INITIALIZE GAME

setupBackgroundSound();

loadQuestion();

startTimer();