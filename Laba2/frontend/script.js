const button = document.getElementById("loadBtn");
const result = document.getElementById("result");

button.addEventListener("click", async () => {
    result.textContent = "Загрузка...";

    try {
        const response = await fetch("/api/ip");
        const data = await response.json();

        if (data.myIP) {
            result.textContent = `Ваш IP: ${data.myIP}`;
        } else {
            result.textContent = "Ошибка получения IP";
        }
    } catch (error) {
        result.textContent = "Сервер недоступен";
    }
});
