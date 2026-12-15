
const tg = window.Telegram.WebApp;

tg.ready();
tg.expand();

const content = document.getElementById("app-content");

const genres = [
    { id: "rock", name: "Рок", icon: "🎸" },
    { id: "pop", name: "Поп", icon: "🎤" },
    { id: "rap", name: "Рэп", icon: "🎧" },
    { id: "electronic", name: "Электронная музыка", icon: "🎹" },
    { id: "jazz", name: "Джаз", icon: "🎷" },
    { id: "classical", name: "Классика", icon: "🎻" }
];

let selectedGenre = null;

const recommendations = {
    rock: {
        artist: "Queen",
        song: "Bohemian Rhapsody",
        advice: "Начни знакомство с классическим роком с легендарной композиции Queen. Обрати внимание на смену музыкальных частей и вокальные гармонии."
    },

    pop: {
        artist: "The Weeknd",
        song: "Blinding Lights",
        advice: "Попробуй послушать Blinding Lights. Это отличный пример сочетания современной поп-музыки и ретро-звучания."
    },

    rap: {
        artist: "Eminem",
        song: "Lose Yourself",
        advice: "Послушай Lose Yourself. Обрати внимание на ритм, рифмы и подачу текста."
    },

    electronic: {
        artist: "Avicii",
        song: "The Nights",
        advice: "Начни с The Nights. Композиция отлично передаёт атмосферу мелодичной электронной музыки."
    },

    jazz: {
        artist: "Louis Armstrong",
        song: "What a Wonderful World",
        advice: "Попробуй классический джаз Louis Armstrong. Обрати внимание на тембр голоса и инструментальное сопровождение."
    },

    classical: {
        artist: "Ludwig van Beethoven",
        song: "Moonlight Sonata",
        advice: "Послушай Лунную сонату. Это хорошее знакомство с выразительной классической музыкой."
    }
};

function showGenres() {
    content.innerHTML = `
        <h2 class="section-title">Выбери музыкальный жанр</h2>

        <p class="section-description">
            Получи персональную музыкальную рекомендацию
            и открой для себя новых исполнителей.
        </p>

        <div class="genre-grid">
            ${genres.map(genre => `
                <div class="genre-card"
                     onclick="selectGenre('${genre.id}')"
                     style="height:130px; background:#242435;
                     display:flex; align-items:center;
                     justify-content:center;
                     border:2px solid ${selectedGenre === genre.id ? '#a855f7' : 'transparent'}">

                    <div style="text-align:center">
                        <div style="font-size:35px">${genre.icon}</div>
                        <h3>${genre.name}</h3>
                    </div>
                </div>
            `).join("")}
        </div>

        <div style="margin-top:30px">
            <button id="recommend-button"
                    class="recommend-button"
                    onclick="getRecommendation()"
                    disabled>
                ♫ Получить рекомендацию
            </button>
        </div>

        <p class="section-description" style="margin-top:15px">
            Выбери жанр и нажми кнопку, чтобы получить
            музыкальный совет прямо в Telegram.
        </p>
    `;

    updateButton();
}

function selectGenre(id) {
    selectedGenre = id;
    showGenres();
}

function updateButton() {
    const button = document.getElementById("recommend-button");

    if (button) {
        button.disabled = !selectedGenre;
    }
}

function getRecommendation() {
    if (!selectedGenre) return;

    const genre = genres.find(g => g.id === selectedGenre);
    const recommendation = recommendations[selectedGenre];

    const result = {
        type: "recommendation",
        genre: genre.name,
        artist: recommendation.artist,
        song: recommendation.song,
        advice: recommendation.advice
    };

    tg.sendData(JSON.stringify(result));
}

showGenres();
