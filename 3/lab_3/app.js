const express = require("express"); // підключаємо фреймворк для сервера
const bodyParser = require("body-parser"); // модуль щоб діставати дані з форм
const app = express();

const CurrencyController = require("./controllers/currencyController");

// налаштовуємо ejs як двигун для малювання сторінок (view engine)
app.set("view engine", "ejs");

// дозволяємо серверу розуміти дані які приходять з html-форм
app.use(bodyParser.urlencoded({ extended: true }));

// МАРШРУТИ (ROUTES)

// головна сторінка
app.get("/", CurrencyController.index);

// маршрути для додавання (get — відкрити сторінку, post — відправити дані)
app.get("/add", CurrencyController.showAdd);
app.post("/add", CurrencyController.add);

// маршрути для редагування конкретної валюти по її id
app.get("/edit/:id", CurrencyController.showEdit);
app.post("/edit/:id", CurrencyController.edit);

// маршрути для видалення
app.get("/delete/:id", CurrencyController.showDelete);
app.post("/delete/:id", CurrencyController.delete);

// запускаємо сервер на 3000 порту
app.listen(3000, () => {
    console.log("http://localhost:3000");
});