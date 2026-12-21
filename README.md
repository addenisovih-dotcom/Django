## Перевірка функціоналу (Query Parameters та маршрути)

- Усі товари: `/products/`
- Товари в наявності: `/products/available/`
- Редирект на каталог: `/products/catalog/` -> `/products/`
- Сортування за назвою: `/products/?sort=name`
- Зворотне сортування за ціною: `/products/?sort=-price`
- Сортування за кількістю: `/products/?sort=quantity`
- Пошук за назвою: `/products/?search=mouse`
- Фільтр за мінімальною ціною: `/products/?min_price=100`
- Фільтр за максимальною ціною: `/products/?max_price=500`
- Діапазон цін: `/products/?min_price=100&max_price=500`
- Комбінування параметрів:
  - `/products/?min_price=50&sort=-price`
  - `/products/?search=mouse&sort=price`
  - `/products/available/?max_price=500&sort=-quantity`
- Помилки:
  - `400 Bad Request`: `/products/?sort=unknown`, `/products/?min_price=abc`, `/products/?min_price=-10`, `/products/?min_price=500&max_price=100`
  - `404 Not Found`: `/products/999999/`
