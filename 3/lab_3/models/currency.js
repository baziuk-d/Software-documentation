const fs = require("fs"); // модуль для роботи з файловою системою

const FILE = "data.json"; 

class CurrencyModel {

    // читаємо файл і перетворюємо текст із json у масив обєктів
    static getAll() {
        return JSON.parse(fs.readFileSync(FILE));
    }

    // записуємо весь масив даних назад у файл у форматі json
    static saveAll(data) {
        fs.writeFileSync(FILE, JSON.stringify(data, null, 2));
    }

    // отримуємо всі дані додаємо нову валюту в кінець і зберігаємо
    static add(currency) {
        const data = this.getAll();
        data.push(currency);
        this.saveAll(data);
    }

    // видаляємо валюту за її індексом у масиві
    static delete(index) {
        const data = this.getAll();
        data.splice(index, 1); // вирізаємо 1 елемент
        this.saveAll(data);
    }

    // оновлюємо дані валюти за індексом
    static update(index, newData) {
        const data = this.getAll();
        data[index] = newData; // замінюємо старі дані на нові
        this.saveAll(data);
    }
}

module.exports = CurrencyModel;