import openpyxl
import numpy as np
import matplotlib.pyplot as plt

# 1. EXCEL MODEL DENETİMİ
excel_path = "Project_Orbit_IRDM_LBO.xlsx"
wb_f = openpyxl.load_workbook(excel_path, data_only=False)
wb_v = openpyxl.load_workbook(excel_path, data_only=True)

formula_count = 0
error_cells = []
for sheet in wb_f.sheetnames:
    ws_f, ws_v = wb_f[sheet], wb_v[sheet]
    for r in range(1, ws_f.max_row + 1):
        for c in range(1, ws_f.max_column + 1):
            vf, vv = ws_f.cell(r, c).value, ws_v.cell(r, c).value
            if isinstance(vf, str) and vf.startswith("="):
                formula_count += 1
            if isinstance(vv, str) and vv.startswith("#"):
                error_cells.append((sheet, f"R{r}C{c}", vv))

print(f"[DENETİM] Sekmeler: {wb_f.sheetnames}")
print(f"[DENETİM] Dinamik Formül Sayısı: {formula_count} | Formül Hatası: {len(error_cells)}")

# 2. MODEL PARAMETRELERİ (Excel çıktısıyla birebir uyumlu)
offer_price = 58.65
diluted_shares = 110.518479
entry_ev = 8543.56
ltm_ebitda = 471.873
base_2031_ebitda = 623.515
base_exit_mult = 18.1056
rocket_lab_ev = 8000.0

# Mod 1 (5.75x Borç) vs Mod 2 (%57.5 Borç / %42.5 Equity)
eq_m1, nd_exit_m1 = 6051.16, 1516.26
eq_m2, nd_exit_m2 = 3697.37, 4578.00

# 3. MONTE CARLO SİMÜLASYONU (10.000 SENARYO)
np.random.seed(42)
N = 10000
ebitda_sim = np.random.normal(base_2031_ebitda, 48.0, N)
mult_sim = np.random.normal(base_exit_mult, 2.2, N)
exit_ev_sim = ebitda_sim * mult_sim

irr_m1 = np.maximum((exit_ev_sim - nd_exit_m1) / eq_m1, 0.01) ** (1 / 5) - 1
irr_m2 = np.maximum((exit_ev_sim - nd_exit_m2) / eq_m2, 0.01) ** (1 / 5) - 1

print(f"\n[MOD 1 - 5.75x Borç] Ortalama IRR: {irr_m1.mean()*100:.2f}% | P10-P90: {np.percentile(irr_m1,10)*100:.1f}% - {np.percentile(irr_m1,90)*100:.1f}%")
print(f"[MOD 2 - %57.5 Borç] Ortalama IRR: {irr_m2.mean()*100:.2f}% | P10-P90: {np.percentile(irr_m2,10)*100:.1f}% - {np.percentile(irr_m2,90)*100:.1f}%")

# 4. INVESTMENT COMMITTEE (IC) GRAFİKLERİ
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].hist(irr_m1 * 100, bins=45, alpha=0.75, color="#1a73e8", label="Mode 1 (5.75x Debt)")
axes[0].hist(irr_m2 * 100, bins=45, alpha=0.60, color="#0d904f", label="Mode 2 (57.5% Debt)")
axes[0].axvline(20.0, color="#d93025", linestyle="--", linewidth=2, label="PE Hurdle (20% IRR)")
axes[0].axvline(np.percentile(irr_m1, 50) * 100, color="#174ea6", linestyle=":", linewidth=2,
                label=f"Mode 1 Median ({np.percentile(irr_m1, 50)*100:.1f}%)")
axes[0].set_title("Project Orbit: 10,000-Trial Monte Carlo IRR Distribution", fontweight="bold")
axes[0].set_xlabel("5-Year Sponsor IRR (%)")
axes[0].set_ylabel("Simulation Frequency")
axes[0].legend(fontsize=8.5)
axes[0].grid(alpha=0.25)

labels = ["Current Market\n($46.00/sh)", "Rocket Lab Bid\n(~$53.73/sh)", "PE Take-Private\n($58.65/sh)"]
evs = [46.00 * diluted_shares + 2061.65, rocket_lab_ev, entry_ev]
bars = axes[1].bar(labels, evs, color=["#5f6368", "#f9ab00", "#1a73e8"], width=0.52)
axes[1].set_title("Enterprise Value Comparison ($M)", fontweight="bold")
axes[1].set_ylabel("Enterprise Value ($ Millions)")
axes[1].set_ylim(0, 10000)
axes[1].grid(axis="y", alpha=0.25)
for bar, val in zip(bars, evs):
    axes[1].text(bar.get_x() + bar.get_width() / 2, val + 180, f"${val:,.0f}M", ha="center", fontweight="bold", fontsize=9.5)

plt.tight_layout()
plt.savefig("orbit_ic_charts.png", dpi=300)
print("\n[BAŞARILI] 'orbit_ic_charts.png' masaüstüne kaydedildi.")