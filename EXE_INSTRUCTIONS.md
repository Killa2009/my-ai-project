# ИНСТРУКЦИЯ: Как создать EXE файл

## БЫСТРЫЙ СТАРТ (рекомендуется)

### Шаг 1: Откройте командную строку
Нажмите `Win + R`, введите `cmd` и нажмите Enter

### Шаг 2: Перейдите в папку с программой
```cmd
cd C:\Users\Student
```

### Шаг 3: Запустите создание EXE
```cmd
pyinstaller --name "QuadraticSolver" --windowed --onefile --noconsole --hidden-import numpy --hidden-import matplotlib --hidden-import matplotlib.backends.backend_tkagg quadratic_solver.py
```

### Шаг 4: Дождитесь завершения
Процесс займет 2-5 минут. Дождитесь сообщения "Building EXE completed successfully"

### Шаг 5: Найдите EXE файл
Готовый файл будет здесь:
```
C:\Users\Student\dist\QuadraticSolver.exe
```

---

## АЛЬТЕРНАТИВНЫЙ СПОСОБ (через .spec файл)

Если первый способ не работает:

```cmd
cd C:\Users\Student
pyinstaller quadratic_solver.spec
```

---

## ЕЩЕ ПРОЩЕ (через batch файл)

Просто дважды кликните на файл `create_quadratic_exe.bat`

---

## ЧТО ДЕЛАТЬ, ЕСЛИ НЕ РАБОТАЕТ

### Ошибка: "pyinstaller не найден"

**Решение:** Установите PyInstaller
```cmd
pip install pyinstaller
```

### Ошибка: "numpy не найден"

**Решение:** Установите зависимости
```cmd
pip install numpy matplotlib
```

### Ошибка: "Permission denied"

**Решение:** Запустите командную строку от имени администратора
1. Нажмите правой кнопкой на иконку cmd
2. Выберите "Запуск от имени администратора"
3. Повторите команду

### Ошибка: "No module named tkinter"

**Решение:** Tkinter обычно идет с Python, но если его нет:
- Переустановите Python с опцией "tcl/tk and IDLE"
- Или установите: `pip install tk`

---

## РЕЗУЛЬТАТ

После успешного создания:
- ✅ Файл: `C:\Users\Student\dist\QuadraticSolver.exe`
- ✅ Размер: ~50-100 MB (зависит от matplotlib и numpy)
- ✅ Работает без установки Python!

---

## ТЕСТИРОВАНИЕ

1. Перейдите в папку `dist`
2. Запустите `QuadraticSolver.exe`
3. Должно открыться окно программы

---

## ВОЗМОЖНЫЕ ПРОБЛЕМЫ ПРИ ЗАПУСКЕ EXE

### Антивирус блокирует
- Добавьте файл в исключения антивируса
- Или отключите антивирус на время запуска

### Ошибка "Failed to execute script"
- Попробуйте запустить через командную строку, чтобы увидеть полную ошибку
- Возможно, не хватает каких-то DLL

### Медленный запуск
- Первый запуск может занять 10-20 секунд (распаковка)
- Последующие запуски будут быстрее

---

## СОВЕТЫ

1. **Не переименовывайте** файл quadratic_solver.py перед созданием EXE
2. **Закройте** все лишние программы перед созданием EXE
3. **Проверьте**, что хватает места на диске (нужно ~200 MB свободного места)

---

## ГОТОВЫЕ КОМАНДЫ (скопируйте и вставьте)

**Для установки зависимостей:**
```cmd
pip install numpy matplotlib pyinstaller
```

**Для создания EXE:**
```cmd
cd C:\Users\Student && pyinstaller --name "QuadraticSolver" --windowed --onefile --noconsole --hidden-import numpy --hidden-import matplotlib --hidden-import matplotlib.backends.backend_tkagg quadratic_solver.py
```

**Для проверки:**
```cmd
dir C:\Users\Student\dist\QuadraticSolver.exe
```

---

## ЕСЛИ ВСЕ ПРОПАЛО

Свяжитесь со мной и я помогу создать EXE файл!
