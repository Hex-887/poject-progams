import math
import matplotlib.pyplot as plt


class Oscilloscope:
    """Модель цифрового осциллографа (Вариант 3: АЧХ канала K(f))."""

    def __init__(self, model: str, bandwidth_hz: float, gain: float = 1.0, volts_per_div: float = 1.0):
        self.model = model
        self.bandwidth_hz = bandwidth_hz      # Полоса пропускания f_c, Гц
        self.gain = gain                      # Коэффициент передачи на НЧ K_0
        self.volts_per_div = volts_per_div    # Чувствительность канала, В/дел
        self.is_on = False

    def power_on(self) -> None:
        self.is_on = True
        print(f"Осциллограф {self.model} включён.")

    def power_off(self) -> None:
        self.is_on = False
        print(f"Осциллограф {self.model} выключен.")

    # --- Сеттеры атрибутов прибора ---
    def set_model(self, model: str) -> None:
        self.model = model.strip()

    def set_bandwidth(self, bandwidth_hz: float) -> None:
        if bandwidth_hz <= 0:
            raise ValueError("Полоса пропускания должна быть больше 0 Гц.")
        self.bandwidth_hz = bandwidth_hz

    def set_gain(self, gain: float) -> None:
        if gain <= 0:
            raise ValueError("Коэффициент передачи должен быть больше 0.")
        self.gain = gain

    def set_volts_per_div(self, volts_per_div: float) -> None:
        if volts_per_div <= 0:
            raise ValueError("Чувствительность канала должна быть больше 0 В/дел.")
        self.volts_per_div = volts_per_div

    def show_info(self) -> None:
        print(f"Модель прибора: {self.model}")
        print(f"Полоса пропускания (f_c): {self.bandwidth_hz / 1e6:.2f} МГц")
        print(f"Коэффициент передачи на НЧ (K_0): {self.gain:.2f}")
        print(f"Чувствительность канала: {self.volts_per_div:.2f} В/дел")

    # --- Отдельный метод класса для расчёта физической характеристики y = K(f) ---
    def calc_frequency_response(self, freq_hz: float) -> float:
        """
        Рассчитывает коэффициент передачи канала K(f) на частоте freq_hz (Гц)
        по модели RC-цепи первого порядка: K(f) = K_0 / sqrt(1 + (f / f_c)^2).
        """
        if freq_hz < 0:
            raise ValueError("Частота сигнала не может быть отрицательной.")
        return self.gain / math.sqrt(1.0 + (freq_hz / self.bandwidth_hz) ** 2)


# -------------------------------------------------------------------
# Внешняя функция табулирования характеристики K(f)
# -------------------------------------------------------------------
def tabulate_afc(osc: Oscilloscope, f_start: float, f_end: float, step: float) -> list[tuple[float, float, float]]:
    """
    Табулирует АЧХ осциллографа на диапазоне [f_start, f_end] с шагом step.
    Возвращает список кортежей: (f_hz, K(f), K_dB).
    """
    if step <= 0:
        raise ValueError("Шаг табулирования должен быть положительным.")
    rows = []
    f = f_start
    while f <= f_end + 1e-6:
        k_val = osc.calc_frequency_response(f)
        k_db = 20.0 * math.log10(k_val) if k_val > 0 else -100.0
        rows.append((f, k_val, k_db))
        f += step
    return rows


# -------------------------------------------------------------------
# Внешняя функция записи таблицы в текстовый файл *.txt
# -------------------------------------------------------------------
def save_txt(filename: str, rows: list[tuple[float, float, float]], osc: Oscilloscope) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write("Амплитудно-частотная характеристика (АЧХ) канала осциллографа\n")
        file.write(f"Прибор: {osc.model}\n")
        file.write(f"Полоса пропускания f_c: {osc.bandwidth_hz / 1e6:.2f} МГц\n")
        file.write(f"Коэффициент передачи на НЧ K_0: {osc.gain:.2f}\n")
        file.write("=" * 56 + "\n")
        file.write(f"{'f, МГц':>12} | {'K(f), отн. ед.':>18} | {'K(f), дБ':>16}\n")
        file.write("-" * 56 + "\n")
        for f_hz, k_val, k_db in rows:
            file.write(f"{f_hz / 1e6:12.2f} | {k_val:18.4f} | {k_db:16.2f}\n")


# -------------------------------------------------------------------
# Внешняя функция построения и сохранения графика *.png
# -------------------------------------------------------------------
def plot_afc(rows: list[tuple[float, float, float]], osc: Oscilloscope, img_filename: str) -> None:
    f_mhz = [row[0] / 1e6 for row in rows]
    k_vals = [row[1] for row in rows]
    fc_mhz = osc.bandwidth_hz / 1e6
    k_cutoff = osc.gain / math.sqrt(2.0)

    plt.figure(figsize=(8.5, 5))
    plt.plot(f_mhz, k_vals, marker="o", markersize=3, linewidth=2, color="#1f77b4", label="АЧХ канала K(f)")

    # Линия частоты среза f_c (уровень 0.707 * K_0)
    plt.axvline(fc_mhz, color="red", linestyle="--", linewidth=1.5,
                label=f"Полоса пропускания f_c = {fc_mhz:.1f} МГц")
    plt.axhline(k_cutoff, color="green", linestyle=":", linewidth=1.2,
                label=f"Уровень -3 дБ (K = {k_cutoff:.3f})")

    plt.title(f"Амплитудно-частотная характеристика осциллографа {osc.model}")
    plt.xlabel("Частота входного сигнала f, МГц")
    plt.ylabel("Коэффициент передачи K(f), отн. ед.")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.legend()
    plt.tight_layout()

    plt.savefig(img_filename, dpi=150)
    plt.show()


# -------------------------------------------------------------------
# Умный ввод с поддержкой значений по умолчанию
# -------------------------------------------------------------------
def read_float_default(prompt: str, default: float) -> float:
    raw = input(prompt).strip().replace(",", ".")
    return default if raw == "" else float(raw)


# -------------------------------------------------------------------
# Основная программа
# -------------------------------------------------------------------
if __name__ == "__main__":
    print("=== РГР: МОДЕЛИРОВАНИЕ ФИЗИЧЕСКОГО ПРИБОРА (ВАРИАНТ 3 — ОСЦИЛЛОГРАФ) ===")
    mode = input("Нажмите Enter для стандартных параметров или введите 'свой' для ручного ввода: ").strip().lower()

    osc = Oscilloscope(model="Rigol DS1102Z-E", bandwidth_hz=100e6, gain=1.0, volts_per_div=1.0)
    osc.power_on()

    match mode:
        case "свой" | "svoy" | "да" | "yes" | "y":
            m_name = input("Модель осциллографа (Enter для Rigol DS1102Z-E): ").strip()
            if m_name:
                osc.set_model(m_name)
            fc_mhz = read_float_default("Полоса пропускания f_c, МГц (Enter для 100): ", 100.0)
            k0 = read_float_default("Коэффициент передачи K_0 (Enter для 1.0): ", 1.0)
            v_div = read_float_default("Чувствительность, В/дел (Enter для 1.0): ", 1.0)
            osc.set_bandwidth(fc_mhz * 1e6)
            osc.set_gain(k0)
            osc.set_volts_per_div(v_div)
        case _:
            # Демонстрация работы сеттеров стандартными значениями
            osc.set_model("Rigol DS1102Z-E")
            osc.set_bandwidth(100e6)
            osc.set_gain(1.0)
            osc.set_volts_per_div(1.0)

    osc.show_info()

    # Табулирование АЧХ от 0 до 250 МГц с шагом 5 МГц
    rows = tabulate_afc(osc=osc, f_start=0.0, f_end=250e6, step=5e6)

    txt_file = "oscilloscope_afc.txt"
    png_file = "oscilloscope_afc.png"

    save_txt(txt_file, rows, osc)
    print(f"\nТаблица АЧХ сохранена в файл: {txt_file}")

    print("\n  f, МГц  |  K(f), отн. ед. |  K(f), дБ")
    print("-----------------------------------------")
    for f_hz, k_val, k_db in rows[:12]:
        print(f"{f_hz / 1e6:8.1f} | {k_val:15.4f} | {k_db:10.2f}")

    plot_afc(rows, osc, png_file)
    print(f"График АЧХ сохранен в файл: {png_file}")

    osc.power_off()
