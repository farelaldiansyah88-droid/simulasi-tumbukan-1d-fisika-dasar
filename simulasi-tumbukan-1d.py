import sys
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation


def input_float(prompt, min_val=None, max_val=None, allow_zero=True):
    while True:
        try:
            raw = input(prompt).strip().replace(",", ".")
            val = float(raw)
            if not np.isfinite(val):
                print("  [!] Masukkan angka yang valid (bukan NaN atau tak hingga).")
                continue
            if not allow_zero and val == 0.0:
                print("  [!] Nilai tidak boleh nol.")
                continue
            if min_val is not None and (val <= min_val if not allow_zero and min_val == 0 else val < min_val):
                batas = f"> {min_val}" if (not allow_zero and min_val == 0) else f">= {min_val}"
                print(f"  [!] Nilai harus {batas}.")
                continue
            if max_val is not None and val > max_val:
                print(f"  [!] Nilai harus <= {max_val}.")
                continue
            return val
        except ValueError:
            print("  [!] Input tidak valid. Harap masukkan angka.")
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan oleh pengguna.")
            sys.exit(0)


def ambil_parameter_pengguna():
    print("=" * 68)
    print("   SIMULASI HUKUM KEKEKALAN MOMENTUM LINIER (TUMBUKAN 1D)")
    print("=" * 68)
    print("Masukkan parameter fisik sistem:")
    m1 = input_float("  Massa Benda A (m1, kg, > 0)           : ", min_val=0.0, allow_zero=False)
    v1 = input_float("  Kecepatan awal Benda A (v1, m/s)      : ")
    m2 = input_float("  Massa Benda B (m2, kg, > 0)           : ", min_val=0.0, allow_zero=False)
    v2 = input_float("  Kecepatan awal Benda B (v2, m/s)      : ")
    e = input_float("  Koefisien restitusi (e, 0.0 - 1.0)    : ", min_val=0.0, max_val=1.0)
    return m1, v1, m2, v2, e


def klasifikasi_tumbukan(e):
    if np.isclose(e, 1.0, atol=1e-9):
        return "Lenting Sempurna"
    if np.isclose(e, 0.0, atol=1e-9):
        return "Tidak Lenting Sama Sekali"
    return "Lenting Sebagian"


def hitung_fisika_tumbukan(m1, v1, m2, v2, e):
    v1_akhir = (m1 * v1 + m2 * v2 - m2 * e * (v1 - v2)) / (m1 + m2)
    v2_akhir = (m1 * v1 + m2 * v2 + m1 * e * (v1 - v2)) / (m1 + m2)

    p1_awal = m1 * v1
    p2_awal = m2 * v2
    p_awal = p1_awal + p2_awal

    p1_akhir = m1 * v1_akhir
    p2_akhir = m2 * v2_akhir
    p_akhir = p1_akhir + p2_akhir

    impuls_1 = p1_akhir - p1_awal
    impuls_2 = p2_akhir - p2_awal

    ek_awal = 0.5 * m1 * (v1 ** 2) + 0.5 * m2 * (v2 ** 2)
    ek_akhir = 0.5 * m1 * (v1_akhir ** 2) + 0.5 * m2 * (v2_akhir ** 2)
    ek_hilang = ek_awal - ek_akhir
    persen_hilang = (ek_hilang / ek_awal * 100.0) if ek_awal > 0.0 else 0.0

    return {
        "v1_akhir": v1_akhir,
        "v2_akhir": v2_akhir,
        "p1_awal": p1_awal,
        "p2_awal": p2_awal,
        "p_awal": p_awal,
        "p1_akhir": p1_akhir,
        "p2_akhir": p2_akhir,
        "p_akhir": p_akhir,
        "impuls_1": impuls_1,
        "impuls_2": impuls_2,
        "ek_awal": ek_awal,
        "ek_akhir": ek_akhir,
        "ek_hilang": ek_hilang,
        "persen_hilang": persen_hilang,
        "jenis": klasifikasi_tumbukan(e),
        "akan_bertumbukan_awal": v1 > v2,
    }


def tampilkan_laporan_terminal(m1, v1, m2, v2, e, hasil):
    garis = "-" * 68
    print("\n" + "=" * 68)
    print("                     LAPORAN ANALITIS TUMBUKAN 1D")
    print("=" * 68)
    print(f"  Jenis Tumbukan       : {hasil['jenis']} (e = {e:.3f})")
    status_awal = (
        "Kedua benda bergerak saling mendekat (tumbukan langsung akan terjadi)"
        if hasil["akan_bertumbukan_awal"]
        else "Benda tidak saling mendekat sejak awal (v1 <= v2)"
    )
    print(f"  Kondisi Awal         : {status_awal}")
    print(garis)
    print(f"  {'Besaran':<28} | {'Benda A':>11} | {'Benda B':>11} | {'Total':>10}")
    print(garis)
    print(f"  {'Massa (kg)':<28} | {m1:>11.3f} | {m2:>11.3f} | {m1 + m2:>10.3f}")
    print(f"  {'Kecepatan Awal (m/s)':<28} | {v1:>11.3f} | {v2:>11.3f} | {'-':>10}")
    print(f"  {'Kecepatan Akhir (m/s)':<28} | {hasil['v1_akhir']:>11.3f} | {hasil['v2_akhir']:>11.3f} | {'-':>10}")
    print(f"  {'Momentum Awal (kg.m/s)':<28} | {hasil['p1_awal']:>11.3f} | {hasil['p2_awal']:>11.3f} | {hasil['p_awal']:>10.3f}")
    print(f"  {'Momentum Akhir (kg.m/s)':<28} | {hasil['p1_akhir']:>11.3f} | {hasil['p2_akhir']:>11.3f} | {hasil['p_akhir']:>10.3f}")
    print(f"  {'Impuls / Delta p (N.s)':<28} | {hasil['impuls_1']:>11.3f} | {hasil['impuls_2']:>11.3f} | {hasil['impuls_1'] + hasil['impuls_2']:>10.3f}")
    print(garis)
    print(f"  Selisih Momentum Total (|p_akhir - p_awal|) : {abs(hasil['p_akhir'] - hasil['p_awal']):.6e} kg.m/s")
    print(f"  Energi Kinetik Awal Total  (EK_awal)        : {hasil['ek_awal']:.4f} J")
    print(f"  Energi Kinetik Akhir Total (EK_akhir)       : {hasil['ek_akhir']:.4f} J")
    print(f"  Energi Kinetik Hilang      (Delta EK)       : {hasil['ek_hilang']:.4f} J ({hasil['persen_hilang']:.2f}%)")
    print("=" * 68)
    if not hasil["akan_bertumbukan_awal"]:
        print("  Catatan: Karena v1 <= v2, tumbukan antar-benda tidak langsung")
        print("  terjadi sebelum pantulan dinding elastis (jika benda bergerak).")
        print("=" * 68)
    print("Membuka jendela simulasi visual...\n")


def hitung_jari_jari(m1, m2):
    r_min, r_max = 0.38, 0.95
    m_ref = max(m1, m2, 1.0)
    r1 = np.clip(0.55 * (m1 / m_ref) ** (1 / 3) + 0.25, r_min, r_max)
    r2 = np.clip(0.55 * (m2 / m_ref) ** (1 / 3) + 0.25, r_min, r_max)
    return float(r1), float(r2)


class SimulasiTumbukan1D:
    def __init__(self, m1, v1, m2, v2, e):
        self.m1 = m1
        self.m2 = m2
        self.v1 = v1
        self.v2 = v2
        self.e = e

        self.r1, self.r2 = hitung_jari_jari(m1, m2)
        v_maks = max(abs(v1), abs(v2), 1.0)
        self.half_track = max(10.0, min(30.0, 2.5 * v_maks))
        self.x_min = -self.half_track
        self.x_max = self.half_track

        offset = max(self.r1 + self.r2 + 2.5, self.half_track * 0.45)
        self.x1 = -min(offset, self.half_track - self.r1 - 0.5)
        self.x2 = min(offset, self.half_track - self.r2 - 0.5)

        self.t = 0.0
        self.dt = 1.0 / 60.0
        self.flash_timer = 0.0
        self.jumlah_tumbukan = 0

    def langkah(self):
        sisa_dt = self.dt
        sub_iter = 0
        while sisa_dt > 1e-9 and sub_iter < 8:
            sub_iter += 1
            t_events = []

            v_rel = self.v1 - self.v2
            jarak_celah = (self.x2 - self.x1) - (self.r1 + self.r2)
            if v_rel > 1e-9 and jarak_celah >= -1e-9:
                t_col = max(0.0, jarak_celah / v_rel)
                if t_col <= sisa_dt:
                    t_events.append((t_col, "benda"))

            if self.v1 < -1e-9:
                t_w1 = (self.x_min + self.r1 - self.x1) / self.v1
                if 0.0 <= t_w1 <= sisa_dt:
                    t_events.append((t_w1, "dinding_kiri"))

            if self.v2 > 1e-9:
                t_w2 = (self.x_max - self.r2 - self.x2) / self.v2
                if 0.0 <= t_w2 <= sisa_dt:
                    t_events.append((t_w2, "dinding_kanan"))

            if not t_events:
                self.x1 += self.v1 * sisa_dt
                self.x2 += self.v2 * sisa_dt
                sisa_dt = 0.0
            else:
                t_events.sort(key=lambda item: item[0])
                t_ev, jenis_ev = t_events[0]

                self.x1 += self.v1 * t_ev
                self.x2 += self.v2 * t_ev
                sisa_dt -= t_ev

                if jenis_ev == "benda":
                    v1_baru = (
                        self.m1 * self.v1 + self.m2 * self.v2 - self.m2 * self.e * (self.v1 - self.v2)
                    ) / (self.m1 + self.m2)
                    v2_baru = (
                        self.m1 * self.v1 + self.m2 * self.v2 + self.m1 * self.e * (self.v1 - self.v2)
                    ) / (self.m1 + self.m2)
                    self.v1 = v1_baru
                    self.v2 = v2_baru
                    self.flash_timer = 0.65
                    self.jumlah_tumbukan += 1
                    tengah = 0.5 * (self.x1 + self.x2)
                    self.x1 = tengah - 0.5 * (self.r1 + self.r2)
                    self.x2 = tengah + 0.5 * (self.r1 + self.r2)
                elif jenis_ev == "dinding_kiri":
                    self.x1 = self.x_min + self.r1
                    self.v1 = abs(self.v1)
                elif jenis_ev == "dinding_kanan":
                    self.x2 = self.x_max - self.r2
                    self.v2 = -abs(self.v2)

        self.t += self.dt
        if self.flash_timer > 0.0:
            self.flash_timer = max(0.0, self.flash_timer - self.dt)


def jalankan_simulasi(m1, v1, m2, v2, e):
    sim = SimulasiTumbukan1D(m1, v1, m2, v2, e)

    fig, ax = plt.subplots(figsize=(12, 5.2))
    fig.patch.set_facecolor("#0f172a")
    ax.set_facecolor("#1e293b")

    pad_x = sim.half_track * 0.06
    ax.set_xlim(sim.x_min - pad_x, sim.x_max + pad_x)
    ax.set_ylim(-2.1, 4.3)
    ax.set_aspect("equal")

    ax.axhline(0.0, color="#64748b", linewidth=2.0, zorder=1)
    ax.plot([sim.x_min, sim.x_min], [-1.2, 2.5], color="#eab308", linewidth=4.5, zorder=2)
    ax.plot([sim.x_max, sim.x_max], [-1.2, 2.5], color="#eab308", linewidth=4.5, zorder=2)

    for wall_x, sign in [(sim.x_min, -1), (sim.x_max, 1)]:
        for hy in np.linspace(-1.1, 2.3, 8):
            ax.plot([wall_x, wall_x + sign * 0.35], [hy, hy + 0.25], color="#ca8a04", linewidth=1.2)

    step_tick = 2.0 if sim.half_track <= 14.0 else 5.0
    ticks = np.arange(np.ceil(sim.x_min / step_tick) * step_tick, sim.x_max + 0.01, step_tick)
    ax.set_xticks(ticks)
    ax.set_yticks([])
    ax.tick_params(axis="x", colors="#cbd5e1", labelsize=9)
    ax.set_xlabel("Posisi pada Lintasan (meter)", color="#cbd5e1", fontsize=10, labelpad=8)
    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#475569")

    benda_a = patches.Circle((sim.x1, sim.r1), sim.r1, facecolor="#2563eb", edgecolor="#93c5fd", linewidth=2, zorder=4)
    benda_b = patches.Circle((sim.x2, sim.r2), sim.r2, facecolor="#dc2626", edgecolor="#fca5a5", linewidth=2, zorder=4)
    ax.add_patch(benda_a)
    ax.add_patch(benda_b)

    label_a = ax.text(sim.x1, sim.r1, f"A\n{m1:.1f}kg", color="white", ha="center", va="center", fontsize=8, fontweight="bold", zorder=5)
    label_b = ax.text(sim.x2, sim.r2, f"B\n{m2:.1f}kg", color="white", ha="center", va="center", fontsize=8, fontweight="bold", zorder=5)

    panah_a = patches.FancyArrowPatch((0, 0), (0, 0), mutation_scale=14, color="#60a5fa", linewidth=2.4, zorder=6)
    panah_b = patches.FancyArrowPatch((0, 0), (0, 0), mutation_scale=14, color="#f87171", linewidth=2.4, zorder=6)
    ax.add_patch(panah_a)
    ax.add_patch(panah_b)

    hud_teks = ax.text(
        0.02,
        0.95,
        "",
        transform=ax.transAxes,
        color="#f8fafc",
        fontsize=9.5,
        va="top",
        family="monospace",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#0f172a", edgecolor="#334155", alpha=0.88),
        zorder=7,
    )

    tumbukan_teks = ax.text(
        0.5,
        0.82,
        "",
        transform=ax.transAxes,
        color="#fde047",
        fontsize=18,
        fontweight="bold",
        ha="center",
        va="center",
        zorder=8,
    )

    kilatan = patches.Circle((0, 0), 0.1, facecolor="#fef08a", edgecolor="none", alpha=0.0, zorder=3)
    ax.add_patch(kilatan)

    ax.set_title(
        f"Simulasi Tumbukan 1D Tanpa Gesekan  |  {klasifikasi_tumbukan(e)} (e = {e:.2f})",
        color="#f1f5f9",
        fontsize=12,
        fontweight="bold",
        pad=12,
    )

    skala_panah = max(1.0, max(abs(v1), abs(v2)) / 3.2)

    def perbarui_panah(panah, x, y_dasar, v):
        if abs(v) < 1e-3:
            panah.set_visible(False)
            return
        panah.set_visible(True)
        panjang = np.sign(v) * min(3.8, max(0.55, abs(v) / skala_panah))
        panah.set_positions((x, y_dasar), (x + panjang, y_dasar))

    def init():
        perbarui_panah(panah_a, sim.x1, 2 * sim.r1 + 0.35, sim.v1)
        perbarui_panah(panah_b, sim.x2, 2 * sim.r2 + 0.35, sim.v2)
        return benda_a, benda_b, label_a, label_b, panah_a, panah_b, hud_teks, tumbukan_teks, kilatan

    def update(_frame):
        sim.langkah()

        benda_a.center = (sim.x1, sim.r1)
        benda_b.center = (sim.x2, sim.r2)
        label_a.set_position((sim.x1, sim.r1))
        label_b.set_position((sim.x2, sim.r2))

        perbarui_panah(panah_a, sim.x1, 2 * sim.r1 + 0.35, sim.v1)
        perbarui_panah(panah_b, sim.x2, 2 * sim.r2 + 0.35, sim.v2)

        p_total = sim.m1 * sim.v1 + sim.m2 * sim.v2
        hud_teks.set_text(
            f"Waktu (t)   : {sim.t:6.2f} s\n"
            f"v1 (Benda A): {sim.v1:+7.2f} m/s\n"
            f"v2 (Benda B): {sim.v2:+7.2f} m/s\n"
            f"p Total     : {p_total:+7.2f} kg.m/s"
        )

        if sim.flash_timer > 0.0:
            alpha = min(1.0, sim.flash_timer / 0.65)
            tumbukan_teks.set_text("TUMBUKAN!")
            tumbukan_teks.set_alpha(alpha)
            x_kontak = (sim.x1 * sim.r2 + sim.x2 * sim.r1) / (sim.r1 + sim.r2)
            kilatan.center = (x_kontak, 0.5 * (sim.r1 + sim.r2))
            kilatan.set_radius((sim.r1 + sim.r2) * 0.9)
            kilatan.set_alpha(0.55 * alpha)
        else:
            tumbukan_teks.set_text("")
            kilatan.set_alpha(0.0)

        return benda_a, benda_b, label_a, label_b, panah_a, panah_b, hud_teks, tumbukan_teks, kilatan

    anim = FuncAnimation(
        fig,
        update,
        init_func=init,
        interval=int(sim.dt * 1000),
        blit=False,
        cache_frame_data=False,
    )
    plt.tight_layout()
    plt.show()
    return anim


def main():
    m1, v1, m2, v2, e = ambil_parameter_pengguna()
    hasil = hitung_fisika_tumbukan(m1, v1, m2, v2, e)
    tampilkan_laporan_terminal(m1, v1, m2, v2, e, hasil)
    jalankan_simulasi(m1, v1, m2, v2, e)


if __name__ == "__main__":
    main()