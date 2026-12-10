import numpy as np
import pandas as pd

ENTRADA = "datos_maestro_200_ensayos.csv"
FS = 100

UMBRAL_LIBRE = 0.5      # g: magnitud por debajo => caída libre
UMBRAL_IMPACTO = 2.0    # g: magnitud por encima => impacto
UMBRAL_SIMPLE = 2.5     # g: umbral del detector simple
T_LIBRE_MIN = 0.2       # s
T_INMOVIL = 2.0         # s
VENTANA_INMOVIL = 0.5   # s (tolerancia de varianza)


def magnitud(a):
    return np.sqrt(a[:, 0] ** 2 + a[:, 1] ** 2 + a[:, 2] ** 2)


def detector_umbral(acel):
    m = magnitud(acel)
    return bool(np.any(m > UMBRAL_SIMPLE))


def detector_fsm(acel):
    m = magnitud(acel)
    n = len(m)
    est = "REPOSO"
    cuenta_libre = 0
    t_impacto = None

    for i in range(n):
        if est == "REPOSO":
            if m[i] < UMBRAL_LIBRE:
                cuenta_libre += 1
                if cuenta_libre * (1 / FS) >= T_LIBRE_MIN:
                    est = "LIBRE"
            else:
                cuenta_libre = 0

        elif est == "LIBRE":
            if m[i] > UMBRAL_IMPACTO:
                est = "IMPACTO"
                t_impacto = i
            elif m[i] >= UMBRAL_LIBRE:
                cuenta_libre = 0
                est = "REPOSO"

        elif est == "IMPACTO":
            # Tras el impacto: dejar asentar la transitoria (0.5 s) y luego
            # exigir 2 s consecutivos de inmovilidad (la ventana no incluye
            # el pico de impacto).
            asentamiento = int(0.5 * FS)
            ventana = int(T_INMOVIL * FS)
            if i - t_impacto >= asentamiento + ventana:
                seg = m[i - ventana + 1:i + 1]
                # Inmovilidad: la magnitud casi no varía (desviación baja)
                if np.std(seg) < 0.1:
                    return True
                est = "REPOSO"
                cuenta_libre = 0
    return False


def matriz_confusion(y_real, y_pred):
    vp = int(np.sum((y_real == 1) & (y_pred == 1)))
    fp = int(np.sum((y_real == 0) & (y_pred == 1)))
    fn = int(np.sum((y_real == 1) & (y_pred == 0)))
    vn = int(np.sum((y_real == 0) & (y_pred == 0)))
    return vp, fp, fn, vn


def reporte(nombre, vp, fp, fn, vn):
    sens = vp / (vp + fn) * 100 if (vp + fn) else 0
    espe = vn / (vn + fp) * 100 if (vn + fp) else 0
    print(f"{nombre}: {vp} VP, {fp} FP, {fn} FN, {vn} VN "
          f"(Sensibilidad {sens:.0f}%, Especificidad {espe:.0f}%)")


def main():
    df = pd.read_csv(ENTRADA)
    assert df.isna().sum().sum() == 0, "El CSV tiene NaNs"

    y_real = []
    y_umbral = []
    y_fsm = []

    for _, g in df.groupby("ID_Ensayo"):
        acel = g[["Acel_X", "Acel_Y", "Acel_Z"]].to_numpy()
        y_real.append(1 if g["Etiqueta_Real"].iloc[0] == "CAIDA" else 0)
        y_umbral.append(int(detector_umbral(acel)))
        y_fsm.append(int(detector_fsm(acel)))

    y_real = np.array(y_real)
    reporte("Umbral Simple", *matriz_confusion(y_real, np.array(y_umbral)))
    reporte("FSM Multietapa", *matriz_confusion(y_real, np.array(y_fsm)))


if __name__ == "__main__":
    main()
