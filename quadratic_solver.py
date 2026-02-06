import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import cmath

class QuadraticInequalitySolver:
    def __init__(self, root):
        self.root = root
        self.root.title("Решение квадратных неравенств")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Переменные
        self.a = tk.StringVar(value="1")
        self.b = tk.StringVar(value="0")
        self.c = tk.StringVar(value="0")
        self.inequality_sign = tk.StringVar(value=">=")
        
        self.setup_ui()
        
    def setup_ui(self):
        # Заголовок
        title_label = tk.Label(self.root, text="Решение квадратных неравенств ax² + bx + c",
                              font=('Arial', 16, 'bold'), bg='#f0f0f0', fg='#333')
        title_label.pack(pady=20)
        
        # Фрейм для ввода
        input_frame = tk.Frame(self.root, bg='#f0f0f0')
        input_frame.pack(pady=10)
        
        # Ввод коэффициента a
        tk.Label(input_frame, text="a =", font=('Arial', 12), bg='#f0f0f0').grid(row=0, column=0, padx=5, pady=5)
        self.a_entry = tk.Entry(input_frame, textvariable=self.a, font=('Arial', 12), width=10)
        self.a_entry.grid(row=0, column=1, padx=5, pady=5)
        
        # Ввод коэффициента b
        tk.Label(input_frame, text="b =", font=('Arial', 12), bg='#f0f0f0').grid(row=0, column=2, padx=5, pady=5)
        self.b_entry = tk.Entry(input_frame, textvariable=self.b, font=('Arial', 12), width=10)
        self.b_entry.grid(row=0, column=3, padx=5, pady=5)
        
        # Ввод коэффициента c
        tk.Label(input_frame, text="c =", font=('Arial', 12), bg='#f0f0f0').grid(row=0, column=4, padx=5, pady=5)
        self.c_entry = tk.Entry(input_frame, textvariable=self.c, font=('Arial', 12), width=10)
        self.c_entry.grid(row=0, column=5, padx=5, pady=5)
        
        # Выбор знака неравенства
        tk.Label(input_frame, text="Знак:", font=('Arial', 12), bg='#f0f0f0').grid(row=1, column=0, padx=5, pady=10)
        
        sign_frame = tk.Frame(input_frame, bg='#f0f0f0')
        sign_frame.grid(row=1, column=1, columnspan=5, pady=10)
        
        signs = [
            (">", "Больше"),
            ("<", "Меньше"),
            (">=", "Больше или равно"),
            ("<=", "Меньше или равно")
        ]
        
        for i, (sign, desc) in enumerate(signs):
            btn = tk.Button(sign_frame, text=f"{sign}", font=('Arial', 12, 'bold'),
                          width=8, height=2,
                          command=lambda s=sign: self.set_sign(s),
                          bg='#4CAF50' if sign == self.inequality_sign.get() else '#e0e0e0',
                          fg='white' if sign == self.inequality_sign.get() else 'black')
            btn.grid(row=0, column=i, padx=5)
            setattr(self, f'btn_{sign.replace("<", "lt").replace(">", "gt").replace("=", "eq")}', btn)
        
        # Кнопка решения
        solve_btn = tk.Button(self.root, text="РЕШИТЬ", font=('Arial', 14, 'bold'),
                             bg='#2196F3', fg='white', width=20, height=2,
                             command=self.solve)
        solve_btn.pack(pady=20)
        
        # Фрейм для результатов и графика
        result_frame = tk.Frame(self.root, bg='#f0f0f0')
        result_frame.pack(pady=10, fill=tk.BOTH, expand=True, padx=20)
        
        # Текстовое поле для результатов
        self.result_text = tk.Text(result_frame, font=('Arial', 12), height=8, width=50,
                                  bg='white', relief=tk.SUNKEN, bd=2)
        self.result_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # График
        self.fig = Figure(figsize=(8, 6), dpi=100)
        self.ax = self.fig.add_subplot(111)
        self.canvas = FigureCanvasTkAgg(self.fig, master=result_frame)
        self.canvas.get_tk_widget().pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Кнопка очистки
        clear_btn = tk.Button(self.root, text="Очистить", font=('Arial', 12),
                             bg='#f44336', fg='white', command=self.clear)
        clear_btn.pack(pady=10)
        
        # Примеры
        examples_frame = tk.Frame(self.root, bg='#f0f0f0')
        examples_frame.pack(pady=10)
        
        tk.Label(examples_frame, text="Примеры:", font=('Arial', 11, 'bold'), 
                bg='#f0f0f0').pack()
        
        examples = [
            ("x² - 5x + 6 > 0", "1", "-5", "6", ">"),
            ("-x² + 4x - 3 <= 0", "-1", "4", "-3", "<="),
            ("2x² + 3x + 1 >= 0", "2", "3", "1", ">="),
            ("x² + x + 1 > 0  (D<0)", "1", "1", "1", ">")
        ]
        
        for text, a, b, c, sign in examples:
            btn = tk.Button(examples_frame, text=text, font=('Arial', 10),
                          command=lambda a=a, b=b, c=c, s=sign: self.load_example(a, b, c, s),
                          bg='#FFC107')
            btn.pack(pady=2)
    
    def set_sign(self, sign):
        self.inequality_sign.set(sign)
        # Обновить цвета кнопок
        signs = [">", "<", ">=", "<="]
        for s in signs:
            btn_name = f'btn_{s.replace("<", "lt").replace(">", "gt").replace("=", "eq")}'
            btn = getattr(self, btn_name, None)
            if btn:
                if s == sign:
                    btn.config(bg='#4CAF50', fg='white')
                else:
                    btn.config(bg='#e0e0e0', fg='black')
    
    def load_example(self, a, b, c, sign):
        self.a.set(a)
        self.b.set(b)
        self.c.set(c)
        self.set_sign(sign)
        self.solve()
    
    def solve(self):
        try:
            # Получение коэффициентов
            a = float(self.a.get())
            b = float(self.b.get())
            c = float(self.c.get())
            sign = self.inequality_sign.get()
            
            if a == 0:
                messagebox.showerror("Ошибка", "Коэффициент a не может быть равен 0! Это не квадратное неравенство.")
                return
            
            # Вычисление дискриминанта
            discriminant = b**2 - 4*a*c
            
            # Нахождение корней
            complex_roots = None
            if discriminant > 0:
                x1 = (-b + np.sqrt(discriminant)) / (2*a)
                x2 = (-b - np.sqrt(discriminant)) / (2*a)
                roots = sorted([x1, x2])
            elif discriminant == 0:
                x0 = -b / (2*a)
                roots = [x0]
            else:
                # Комплексные корни
                real_part = -b / (2*a)
                imag_part = np.sqrt(-discriminant) / (2*a)
                complex_roots = [
                    complex(real_part, imag_part),
                    complex(real_part, -imag_part)
                ]
                roots = []
            
            # Формирование результата
            result = self.format_result(a, b, c, sign, discriminant, roots, complex_roots)
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, result)
            
            # Построение графика
            self.plot_graph(a, b, c, sign, roots, complex_roots)
            
        except ValueError:
            messagebox.showerror("Ошибка", "Введите числовые значения для коэффициентов!")
    
    def format_result(self, a, b, c, sign, discriminant, roots, complex_roots=None):
        result = f"Уравнение: {a}x² + {b}x + c {sign} 0\n\n"
        result += f"Дискриминант D = {discriminant:.4f}\n\n"
        
        if discriminant > 0:
            x1, x2 = roots
            result += f"Два действительных корня:\n"
            result += f"x₁ = {x1:.4f}\n"
            result += f"x₂ = {x2:.4f}\n\n"
        elif discriminant == 0:
            x0 = roots[0]
            result += f"Один действительный корень (кратности 2):\n"
            result += f"x₀ = {x0:.4f}\n\n"
        else:
            result += "НЕТ ДЕЙСТВИТЕЛЬНЫХ КОРНЕЙ\n"
            result += "(Парабола не пересекает ось X)\n\n"
            
            # Показываем комплексные корни
            if complex_roots:
                result += "КОМПЛЕКСНЫЕ КОРНИ:\n"
                x1_complex, x2_complex = complex_roots
                
                # Форматируем комплексные числа красиво
                def format_complex(z):
                    real = z.real
                    imag = z.imag
                    if abs(imag) < 1e-10:
                        return f"{real:.4f}"
                    elif abs(real) < 1e-10:
                        if abs(imag - 1) < 1e-10:
                            return "i"
                        elif abs(imag + 1) < 1e-10:
                            return "-i"
                        else:
                            return f"{imag:.4f}i"
                    else:
                        sign = "+" if imag > 0 else "-"
                        imag_abs = abs(imag)
                        if abs(imag_abs - 1) < 1e-10:
                            return f"{real:.4f} {sign} i"
                        else:
                            return f"{real:.4f} {sign} {imag_abs:.4f}i"
                
                result += f"x₁ = {format_complex(x1_complex)}\n"
                result += f"x₂ = {format_complex(x2_complex)}\n\n"
                
                result += "Примечание: Комплексные корни не влияют\n"
                result += "на действительные решения неравенства.\n\n"
        
        # Решение неравенства
        result += "РЕШЕНИЕ НЕРАВЕНСТВА:\n"
        
        if a > 0:
            # Парабола ветвями вверх
            if discriminant > 0:
                x1, x2 = roots
                if sign == ">" or sign == ">=":
                    result += f"x ∈ (-∞; {x1:.4f}) ∪ ({x2:.4f}; +∞)"
                else:
                    if sign == "<=":
                        result += f"x ∈ [{x1:.4f}; {x2:.4f}]"
                    else:
                        result += f"x ∈ ({x1:.4f}; {x2:.4f})"
            elif discriminant == 0:
                x0 = roots[0]
                if sign == ">":
                    result += f"x ∈ (-∞; {x0:.4f}) ∪ ({x0:.4f}; +∞)"
                elif sign == ">=":
                    result += f"x ∈ (-∞; +∞)"
                elif sign == "<":
                    result += "Нет решений"
                else:  # <=
                    result += f"x = {x0:.4f}"
            else:
                # D < 0, парабола ветвями вверх
                if sign == ">" or sign == ">=":
                    result += f"x ∈ (-∞; +∞)  (все действительные числа)"
                else:
                    result += "Нет решений  (парабола выше оси X)"
        else:
            # Парабола ветвями вниз
            if discriminant > 0:
                x1, x2 = roots
                if sign == ">" or sign == ">=":
                    if sign == ">=":
                        result += f"x ∈ [{x1:.4f}; {x2:.4f}]"
                    else:
                        result += f"x ∈ ({x1:.4f}; {x2:.4f})"
                else:
                    result += f"x ∈ (-∞; {x1:.4f}) ∪ ({x2:.4f}; +∞)"
            elif discriminant == 0:
                x0 = roots[0]
                if sign == "<":
                    result += f"x ∈ (-∞; {x0:.4f}) ∪ ({x0:.4f}; +∞)"
                elif sign == "<=":
                    result += f"x ∈ (-∞; +∞)"
                elif sign == ">":
                    result += "Нет решений"
                else:  # >=
                    result += f"x = {x0:.4f}"
            else:
                # D < 0, парабола ветвями вниз
                if sign == "<" or sign == "<=":
                    result += f"x ∈ (-∞; +∞)  (все действительные числа)"
                else:
                    result += "Нет решений  (парабола ниже оси X)"
        
        return result
    
    def plot_graph(self, a, b, c, sign, roots, complex_roots=None):
        self.ax.clear()
        
        # Создание точек для графика
        if roots:
            if len(roots) == 2:
                x_min = min(roots) - 2
                x_max = max(roots) + 2
            else:
                x_min = roots[0] - 3
                x_max = roots[0] + 3
        else:
            # При комплексных корнях показываем область вокруг вершины
            vertex_x = -b / (2*a)
            x_min = vertex_x - 5
            x_max = vertex_x + 5
        
        x = np.linspace(x_min, x_max, 1000)
        y = a * x**2 + b * x + c
        
        # Ось X
        self.ax.axhline(y=0, color='black', linewidth=0.8, linestyle='-')
        # Ось Y
        self.ax.axvline(x=0, color='black', linewidth=0.8, linestyle='-')
        
        # Парабола
        self.ax.plot(x, y, 'b-', linewidth=2, label=f'{a}x² + {b}x + {c}')
        
        # Отметка корней
        for root in roots:
            self.ax.plot(root, 0, 'ro', markersize=8)
            self.ax.annotate(f'x = {root:.2f}', 
                           xy=(root, 0), 
                           xytext=(root, -1 if a > 0 else 1),
                           fontsize=10,
                           ha='center',
                           bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.7))
        
        # Отображение комплексных корней (если есть)
        if complex_roots and len(roots) == 0:
            # Добавляем текст о комплексных корнях на график
            x1_complex, x2_complex = complex_roots
            
            def format_complex_short(z):
                real = z.real
                imag = z.imag
                if abs(imag) < 1e-10:
                    return f"{real:.2f}"
                elif abs(real) < 1e-10:
                    return f"{imag:.2f}i"
                else:
                    sign = "+" if imag > 0 else "-"
                    return f"{real:.2f}{sign}{abs(imag):.2f}i"
            
            complex_text = f"Комплексные корни:\nx₁ = {format_complex_short(x1_complex)}\nx₂ = {format_complex_short(x2_complex)}"
            
            # Размещаем текст в верхнем правом углу
            self.ax.text(0.98, 0.98, complex_text,
                        transform=self.ax.transAxes,
                        fontsize=9,
                        verticalalignment='top',
                        horizontalalignment='right',
                        bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))
            
            # Добавляем стрелку к вершине параболы
            vertex_x = -b / (2*a)
            vertex_y = a * vertex_x**2 + b * vertex_x + c
            
            self.ax.annotate('Вершина параболы\n(нет пересечения с OX)',
                           xy=(vertex_x, vertex_y),
                           xytext=(vertex_x + 1, vertex_y + (2 if a > 0 else -2)),
                           fontsize=9,
                           ha='center',
                           arrowprops=dict(arrowstyle='->', color='red'),
                           bbox=dict(boxstyle='round,pad=0.3', facecolor='orange', alpha=0.7))
        
        # Выделение области решения
        self.highlight_solution_area(a, b, c, sign, roots, x, y, complex_roots)
        
        # Настройки графика
        self.ax.grid(True, alpha=0.3)
        self.ax.legend()
        self.ax.set_xlabel('X', fontsize=12)
        self.ax.set_ylabel('Y', fontsize=12)
        self.ax.set_title(f'График: {a}x² + {b}x + c {sign} 0', fontsize=14, fontweight='bold')
        
        self.canvas.draw()
    
    def highlight_solution_area(self, a, b, c, sign, roots, x, y, complex_roots=None):
        # Определение области решения
        y_zero = np.zeros_like(x)
        
        if a > 0:
            # Ветви вверх
            if len(roots) == 2:
                x1, x2 = roots
                if sign in [">", ">=", "≤", "≥"]:
                    if sign in [">", ">=", "≥"]:
                        # Вне интервала
                        mask1 = x <= x1
                        mask2 = x >= x2
                        self.ax.fill_between(x, y, y_zero, where=mask1, alpha=0.3, color='green', label='Решение')
                        self.ax.fill_between(x, y, y_zero, where=mask2, alpha=0.3, color='green')
                    else:
                        # Внутри интервала
                        mask = (x >= x1) & (x <= x2)
                        self.ax.fill_between(x, y, y_zero, where=mask, alpha=0.3, color='green', label='Решение')
            elif len(roots) == 1:
                if sign in ["<", "<=", "≤"]:
                    mask = np.full_like(x, True, dtype=bool)
                    self.ax.fill_between(x, y, y_zero, where=mask, alpha=0.3, color='green', label='Решение')
            else:
                if sign in [">", ">=", "≥"]:
                    mask = np.full_like(x, True, dtype=bool)
                    self.ax.fill_between(x, y, y_zero, where=mask, alpha=0.3, color='green', label='Решение')
        else:
            # Ветви вниз
            if len(roots) == 2:
                x1, x2 = roots
                if sign in [">", ">=", "≥"]:
                    # Внутри интервала
                    mask = (x >= x1) & (x <= x2)
                    self.ax.fill_between(x, y_zero, y, where=mask, alpha=0.3, color='green', label='Решение')
                else:
                    # Вне интервала
                    mask1 = x <= x1
                    mask2 = x >= x2
                    self.ax.fill_between(x, y_zero, y, where=mask1, alpha=0.3, color='green', label='Решение')
                    self.ax.fill_between(x, y_zero, y, where=mask2, alpha=0.3, color='green')
            elif len(roots) == 1:
                if sign in ["<", "<=", "≤"]:
                    mask = np.full_like(x, True, dtype=bool)
                    self.ax.fill_between(x, y_zero, y, where=mask, alpha=0.3, color='green', label='Решение')
            else:
                if sign in ["<", "<=", "≤"]:
                    mask = np.full_like(x, True, dtype=bool)
                    self.ax.fill_between(x, y_zero, y, where=mask, alpha=0.3, color='green', label='Решение')
    
    def clear(self):
        self.a.set("1")
        self.b.set("0")
        self.c.set("0")
        self.inequality_sign.set(">=")
        self.set_sign(">=")
        self.result_text.delete(1.0, tk.END)
        self.ax.clear()
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuadraticInequalitySolver(root)
    root.mainloop()
