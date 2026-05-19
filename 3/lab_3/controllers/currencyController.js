const CurrencyModel = require("../models/currency");

class CurrencyController {

    // показує головну сторінку зі списком усіх валют
    static index(req, res) {
        const data = CurrencyModel.getAll();
        res.render("index", { data });
    }

    // просто відкриває сторінку з формою додавання
    static showAdd(req, res) {
        res.render("add");
    }

    // обробляє дані з форми і додає нову валюту в базу
    static add(req, res) {
        CurrencyModel.add({
            name: req.body.name,
            rate: req.body.rate
        });
        res.redirect("/"); // повертаємо на головну
    }

    // відкриває сторінку редагування для конкретної валюти по id
    static showEdit(req, res) {
        const data = CurrencyModel.getAll();
        res.render("edit", { currency: data[req.params.id], id: req.params.id });
    }

    // зберігає змінені дані валюти
    static edit(req, res) {
        CurrencyModel.update(req.params.id, {
            name: req.body.name,
            rate: req.body.rate
        });
        res.redirect("/");
    }

    // сторінка підтвердження видалення
    static showDelete(req, res) {
        const data = CurrencyModel.getAll();
        res.render("delete", { currency: data[req.params.id], id: req.params.id });
    }

    // видаляє валюту з бази
    static delete(req, res) {
        CurrencyModel.delete(req.params.id);
        res.redirect("/");
    }
}

module.exports = CurrencyController;