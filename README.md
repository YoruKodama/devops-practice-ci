# Практическая работа №2.2 (файл преподавателя «ПР №3»)
Елисеев Юрий Сергеевич, ЭФБО-17-24.

Проверки отклоняют недопустимое значение как первого, так и второго кубика.

Этот каталог — содержимое отдельного учебного репозитория.
При загрузке из родительского каталога пути workflow нужно адаптировать.

1. Создать пустой репозиторий GitHub, скопировать сюда его HTTPS URL.
2. В этом каталоге выполнить `git init -b main`, `git add .`,
   `git commit -m "chore: initialize python project"`,
   `git remote add origin URL`, `git push -u origin main`.
3. `git switch -c dev`, `git push -u origin dev`.
4. `git switch -c feat/dice-checks`.
5. Добавить в dice.py строку `SIDES = 6` и заменить верхнюю границу
   проверки на SIDES. Выполнить `python -m unittest discover -v`.
6. `git add dice.py`, `git commit -m "refactor: name dice sides constant"`,
   `git push -u origin feat/dice-checks`.
7. Создать PR с base=dev, compare=feat/dice-checks. Дождаться зелёного
   Python checks / test. Сохранить URL PR и Actions, снимки веток,
   настроек workflow и успешного задания. Слияние не требуется заданием.

В отличие от примера с `pylint ... || true`, workflow действительно
завершается ошибкой при провале проверки. Локальная команда проверки:
`python -m unittest discover -v`.
