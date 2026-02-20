import marimo

__generated_with = "0.19.11"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    return mo, np, plt


@app.cell
def _(mo):
    mo.md(r"""
    # Лабораторная работа: Резонанс в LRC-контуре
    Исследуем зависимость амплитуды тока от частоты:
    $I_0(\omega) = \frac{U_0}{\sqrt{R^2 + (\omega L - \frac{1}{\omega C})^2}}$
    """)
    return


@app.cell
def _(mo):
    get_logs, set_logs = mo.state([])
    return


@app.cell
def _(mo):
    form = (
        mo.ui.dictionary({
            "R": mo.ui.slider(1, 50, label="R (Ом)", value=10),
            "L": mo.ui.slider(1e-3, 50e-3, step=1e-3, label="L (Гн)", value=10e-3),
            "C": mo.ui.slider(1e-6, 100e-6, step=1e-6, label="C (Ф)", value=20e-6),
        })
        .form(label="Параметры контура")
    )
    form
    return (form,)


@app.cell
def _(form, np):
    params = form.value if form.value is not None else {"R": 10, "L": 10e-3, "C": 20e-3}

    res_freq = 1 / (2 * np.pi * np.sqrt(params["L"] * params["C"]))
    q_factor = (1 / params["R"]) * np.sqrt(params["L"] / params["C"])

    # Генерируем данные для графика
    f = np.linspace(10, 2000, 1000)
    omega = 2 * np.pi * f
    z = np.sqrt(params["R"]**2 + (omega * params["L"] - 1/(omega * params["C"]))**2)
    current = 10 / z # Амплитуда при U=10V
    return current, f, q_factor, res_freq


@app.cell
def _(current, f, mo, plt, q_factor, res_freq):
    plt.figure(figsize=(10, 4))
    plt.plot(f, current, color='royalblue', lw=2)
    plt.axvline(res_freq, color='red', linestyle='--', label=f'Резонанс: {res_freq:.1f} Гц')
    plt.grid(alpha=0.3)
    plt.legend()
    plt.xlabel("Частота (Гц)")
    plt.ylabel("Ток (А)")

    # Выводим график и показатели под ним
    mo.vstack([
        mo.as_html(plt.gcf()),
        mo.md(f"**Добротность (Q):** {q_factor:.2f}")
    ])
    return


if __name__ == "__main__":
    app.run()
