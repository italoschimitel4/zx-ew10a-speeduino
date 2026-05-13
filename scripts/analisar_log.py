#!/usr/bin/env python3
"""
Analisador e Gerador de Proposta Speeduino (TunerStudio) — Citroën ZX 2.0 16V (EW10A)
- Lê CurrentTune.msq (somente leitura — NUNCA sobrescreve!)
- Suporta nativamente logs binários .mlg (MLVLG v1/v2) e .csv/.msl exportados
- Usa stoich do CurrentTune.msq (8.6 AFR = Lambda 1.00 etanol hidratado BR)
- Compensa automaticamente a remoção do WUE ativo (Gwarm -> 100% aos 80°C) no cálculo da VE
- Limita toda sugestão de VE a no máximo ±12% vs CurrentTune e ignora células com < 15 amostras válidas
- NUNCA modifica tabela de ponto (advTable1) automaticamente!
"""

import argparse
import csv
import glob
import math
import os
import re
import statistics
import struct
import xml.etree.ElementTree as ET
from collections import defaultdict

DEFAULT_ZX_DIR = str(Path(__file__).resolve().parent.parent)
DEFAULT_PROJ_DIR = os.path.join(DEFAULT_ZX_DIR, "CitroenZxEW10")
DEFAULT_MSQ = os.path.join(DEFAULT_PROJ_DIR, "CurrentTune.msq")
DEFAULT_LOG_DIR = os.path.join(DEFAULT_PROJ_DIR, "DataLogs")

TYPE_MAP = {
    0: ("B", 1), 1: ("b", 1),
    2: ("H", 2), 3: ("h", 2),
    4: ("I", 4), 5: ("i", 4),
    6: ("q", 8), 7: ("f", 4),
    10: ("B", 1), 11: ("H", 2), 12: ("I", 4),
    16: ("B", 1), 17: ("H", 2), 18: ("I", 4),
}


def parse_msq(path):
    tree = ET.parse(path)
    root = tree.getroot()
    ns = {"m": "http://www.msefi.com/:msq"}
    out = {}
    for c in root.findall(".//m:constant", ns):
        name = c.attrib["name"]
        text = (c.text or "").strip()
        if "rows" in c.attrib and "cols" in c.attrib:
            rows = int(c.attrib["rows"])
            cols = int(c.attrib["cols"])
            vals = [float(x) for x in text.split()]
            if cols == 1:
                out[name] = vals
            else:
                out[name] = [vals[r * cols:(r + 1) * cols] for r in range(rows)]
        else:
            try:
                out[name] = float(text)
            except ValueError:
                out[name] = text.strip('"')
    return out


def parse_mlg(path):
    with open(path, "rb") as f:
        raw = f.read()
    if raw[:6] != b"MLVLG\x00":
        raise ValueError(f"Arquivo não é MLG válido: {path}")
    fmt_ver = struct.unpack(">H", raw[6:8])[0]
    if fmt_ver == 1:
        ts, info_start, data_start, rec_len, n_fields = struct.unpack(">IIHHH", raw[8:22])
        pos = 22
    else:
        ts, info_start, data_start, rec_len, n_fields = struct.unpack(">IIIHH", raw[8:24])
        pos = 24

    fields = []
    for i in range(n_fields):
        ftype = raw[pos]
        name = raw[pos + 1:pos + 35].split(b"\x00", 1)[0].decode("latin1")
        units = raw[pos + 35:pos + 45].split(b"\x00", 1)[0].decode("latin1")
        if ftype < 10:
            scale, transform, _digits = struct.unpack(">ffb", raw[pos + 46:pos + 55])
            pos += 89 if fmt_ver == 2 else 55
            fields.append((ftype, name, units, scale, transform))
        else:
            fields.append((ftype, name or f"bitfield_{i}", units, 1.0, 0.0))
            pos = info_start
            break

    struct_fmt = ">" + "".join(TYPE_MAP[f[0]][0] for f in fields)
    assert struct.calcsize(struct_fmt) == rec_len, "Mismatch record length in MLG"

    scales = [f[3] for f in fields]
    trans = [f[4] for f in fields]
    names = [f[1] for f in fields]
    idx = {n: i for i, n in enumerate(names)}

    rows = []
    p = data_start
    n = len(raw)
    while p + 4 <= n:
        btype = raw[p]
        if btype == 0:
            if p + 4 + rec_len + 1 > n:
                break
            payload = raw[p + 4:p + 4 + rec_len]
            vals = struct.unpack(struct_fmt, payload)
            rows.append([(v + tr) * sc for v, sc, tr in zip(vals, scales, trans)])
            p += 4 + rec_len + 1
        elif btype == 1:
            p += 4 + 50
        else:
            break
    return names, idx, rows


def parse_csv_log(path):
    with open(path, "r", encoding="latin1", newline="") as f:
        lines = f.readlines()
    hdr_idx = 0
    for i, ln in enumerate(lines[:10]):
        if "Time" in ln and "RPM" in ln:
            hdr_idx = i
            break
    delim = "\t" if "\t" in lines[hdr_idx] else ","
    reader = csv.reader(lines[hdr_idx:], delimiter=delim)
    names = [c.strip() for c in next(reader)]
    idx = {n: i for i, n in enumerate(names)}
    rows = []
    for raw_row in reader:
        if len(raw_row) != len(names):
            continue
        try:
            rows.append([float(x) for x in raw_row])
        except ValueError:
            continue
    return names, idx, rows


def load_log(path):
    ext = os.path.splitext(path)[1].lower()
    if ext == ".mlg":
        return parse_mlg(path)
    return parse_csv_log(path)


def interp2d(x, y, xbins, ybins, table):
    if x <= xbins[0]:
        c0 = c1 = 0; tx = 0.0
    elif x >= xbins[-1]:
        c0 = c1 = len(xbins) - 1; tx = 0.0
    else:
        for i in range(len(xbins) - 1):
            if xbins[i] <= x <= xbins[i + 1]:
                c0, c1 = i, i + 1
                tx = (x - xbins[i]) / (xbins[i + 1] - xbins[i])
                break
    if y <= ybins[0]:
        r0 = r1 = 0; ty = 0.0
    elif y >= ybins[-1]:
        r0 = r1 = len(ybins) - 1; ty = 0.0
    else:
        for j in range(len(ybins) - 1):
            if ybins[j] <= y <= ybins[j + 1]:
                r0, r1 = j, j + 1
                ty = (y - ybins[j]) / (ybins[j + 1] - ybins[j])
                break
    return (
        table[r0][c0] * (1 - tx) * (1 - ty)
        + table[r0][c1] * tx * (1 - ty)
        + table[r1][c0] * (1 - tx) * ty
        + table[r1][c1] * tx * ty
    )


def nearest_idx(val, bins):
    return min(range(len(bins)), key=lambda i: abs(val - bins[i]))


def target_afr_from_stoich(map_kpa, rpm, stoich=8.6):
    """
    Alvo de AFR baseado no stoich real do CurrentTune.msq (8.6 = Lambda 1.00):
      - Lenta (<=1000 RPM, <=50 kPa): Lambda 0.988 (~8.5 AFR)
      - Cruzeiro (<=50 kPa, >1000 RPM): Lambda 1.000 (~8.6 AFR)
      - 56-60 kPa: Lambda 0.965 (~8.3 AFR)
      - 66-70 kPa: Lambda 0.930 (~8.0 AFR)
      - 80 kPa:    Lambda 0.907 (~7.8 AFR)
      - 90-100 kPa (WOT): Lambda 0.872 (~7.5 AFR)
    """
    if map_kpa <= 50:
        lam = 0.988 if rpm <= 1000 else 1.000
    elif map_kpa <= 60:
        lam = 0.965
    elif map_kpa <= 70:
        lam = 0.930
    elif map_kpa <= 80:
        lam = 0.907
    else:
        lam = 0.872  # 7.5 AFR @ stoich=8.6 (faixa ótima 0.85-0.88 Lambda)
    return round(stoich * lam, 1)


def find_matching_msq(rows, idx, cur_msq_path, backup_dir):
    candidates = [cur_msq_path] + sorted(glob.glob(os.path.join(backup_dir, "*.msq")))
    best_path = cur_msq_path
    best_mae = 1e9
    cur_mae = 1e9
    sample = [r for r in rows[::10] if r[idx["RPM"]] > 550]
    for p in candidates:
        try:
            d = parse_msq(p)
            errs = [
                abs(r[idx["VE1"]] - interp2d(r[idx["RPM"]], r[idx["MAP"]], d["rpmBins"], d["fuelLoadBins"], d["veTable"]))
                for r in sample
            ]
            mae = statistics.mean(errs) if errs else 999.0
            if os.path.abspath(p) == os.path.abspath(cur_msq_path):
                cur_mae = mae
            if mae < best_mae:
                best_mae = mae
                best_path = p
        except Exception:
            continue
    return best_path, best_mae, cur_mae


def replace_msq_constant(xml_text, name, new_inner_text):
    pattern = re.compile(
        rf'(<constant\b[^>]*\bname="{re.escape(name)}"[^>]*>)(.*?)(</constant>)',
        re.DOTALL,
    )
    m = pattern.search(xml_text)
    if not m:
        raise ValueError(f"Constant '{name}' não encontrada no MSQ!")
    return xml_text[:m.start(2)] + new_inner_text + xml_text[m.end(2):]


def format_1d_array(vals, digits=0):
    fmt = f"{{:.{digits}f}}"
    lines = ["\r\n"] + [f"         {fmt.format(v)} \r\n" for v in vals] + ["      "]
    return "".join(lines)


def format_2d_table(mat, digits=0):
    fmt = f"{{:.{digits}f}}"
    lines = ["\r\n"]
    for row in mat:
        lines.append("         " + " ".join(fmt.format(v) for v in row) + " \r\n")
    lines.append("      ")
    return "".join(lines)


def build_proposed_msq(cur_msq_path, out_msq_path, cur, suggested_ve, fix_wue=True):
    assert os.path.abspath(out_msq_path) != os.path.abspath(cur_msq_path), "NUNCA sobrescreva o CurrentTune.msq!"
    with open(cur_msq_path, "r", encoding="ISO-8859-1") as f:
        xml_text = f.read()

    stoich = cur["stoich"]

    # 1. VE Table (n>=15, clamped ±12% vs CurrentTune, WUE-compensated)
    xml_text = replace_msq_constant(xml_text, "veTable", format_2d_table(suggested_ve, digits=1))

    # 2. WUE (zerar em 100% aos 80°C, último bin <= 102°C e obrigatoriamente 100%)
    if fix_wue:
        wue_bins = [-10.0, 0.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 80.0, 100.0]
        wue_rates = [119.0, 117.0, 115.0, 113.0, 111.0, 109.0, 107.0, 105.0, 100.0, 100.0]
        xml_text = replace_msq_constant(xml_text, "wueBins", format_1d_array(wue_bins, digits=1))
        xml_text = replace_msq_constant(xml_text, "wueRates", format_1d_array(wue_rates, digits=1))

    # 3. AFR Target Table & Lambda Table (coerentes na escala stoich=8.6 do CurrentTune)
    afr_mat = []
    lam_mat = []
    for r, mp in enumerate(cur["loadBinsAFR"]):
        arow = []
        lrow = []
        for c, rp in enumerate(cur["rpmBinsAFR"]):
            a = target_afr_from_stoich(mp, rp, stoich)
            arow.append(a)
            lrow.append(round(a / stoich, 7))
        afr_mat.append(arow)
        lam_mat.append(lrow)
    xml_text = replace_msq_constant(xml_text, "afrTable", format_2d_table(afr_mat, digits=1))
    xml_text = replace_msq_constant(xml_text, "lambdaTable", format_2d_table(lam_mat, digits=7))

    # 4. Corte de Giro por Temperatura (Coolant based) — faixa plena 7.500 RPM em 82–100°C (trabalho 84–90°C)
    #    Proteção progressiva a frio (<=10°C: 3500, 50°C: 5000, 75°C: 6500) e no superaquecimento (108°C: 3500 limp-home seguro)
    xml_text = replace_msq_constant(xml_text, "SoftRevLim", "7300.0")
    xml_text = replace_msq_constant(xml_text, "hardRevLim", "7500.0")
    xml_text = replace_msq_constant(xml_text, "coolantProtTemp", format_1d_array([10.0, 50.0, 75.0, 82.0, 100.0, 108.0], digits=1))
    xml_text = replace_msq_constant(xml_text, "coolantProtRPM", format_1d_array([3500.0, 5000.0, 6500.0, 7500.0, 7500.0, 3500.0], digits=1))

    # 5. Launch Control / 2-Step em 3.500 RPM (Spark Only + Rolling Cut + atraso -10° absoluto + Fuel Add 12%)
    xml_text = replace_msq_constant(xml_text, "hardCutType", '"Rolling"')
    xml_text = replace_msq_constant(xml_text, "rollingProtRPMDelta", format_1d_array([-150.0, -100.0, -50.0, -20.0], digits=1))
    xml_text = replace_msq_constant(xml_text, "rollingProtCutPercent", format_1d_array([35.0, 60.0, 85.0, 95.0], digits=1))
    xml_text = replace_msq_constant(xml_text, "lnchSoftLim", "3100.0")
    xml_text = replace_msq_constant(xml_text, "lnchHardLim", "3500.0")
    xml_text = replace_msq_constant(xml_text, "lnchRetard", "-10.0")
    xml_text = replace_msq_constant(xml_text, "lnchFuelAdd", "12.0")
    xml_text = replace_msq_constant(xml_text, "flatSArm", "2500.0")

    # 6. Conformidade com Manual Oficial Speeduino (Rev. 12/12/26) & Saúde da ECU
    #    - dutyLim: 85% (Manual p. 40 + Regra de Segurança #2; pico real nos logs é 68.3%)
    #    - knock_mode: "Off" (sem sensor físico; estava "Analog" no pino digital 3 = lixo EEPROM)
    #    - airConEnable: "Off" (carro sem compressor A/C; pino 30 invertido lia ativo=1 o tempo todo no log)
    #    - iacCLminValue / iacCLmaxValue: 63 / 165 passos (múltiplos exatos de idleRes=3; comprovado em log que o motor de passo
    #      Xsara Picasso abre com MENOS passos — 35 passos dispara 2.470 RPM! 63 mantém o batente seguro do v32,
    #      165 respeita iacMaxSteps=180 e corrige a inversão acidental 165>99 do CurrentTune de 15/12)
    xml_text = replace_msq_constant(xml_text, "dutyLim", "85.0")
    xml_text = replace_msq_constant(xml_text, "knock_mode", '"Off"')
    xml_text = replace_msq_constant(xml_text, "airConEnable", '"Off"')
    xml_text = replace_msq_constant(xml_text, "iacCLminValue", "63.0")
    xml_text = replace_msq_constant(xml_text, "iacCLmaxValue", "165.0")

    # Nota: advTable1 e idleAdvValues NUNCA são alteradas automaticamente (Regra de Segurança #4)!

    os.makedirs(os.path.dirname(out_msq_path), exist_ok=True)
    with open(out_msq_path, "w", encoding="ISO-8859-1", newline="") as f:
        f.write(xml_text)

    # Auditoria pós-escrita: confirmar que XML parseia limpo e apenas os campos previstos mudaram
    d_old = parse_msq(cur_msq_path)
    d_new = parse_msq(out_msq_path)
    assert d_old["advTable1"] == d_new["advTable1"], "ERRO CRÍTICO: advTable1 foi modificada!"
    changed_keys = sorted(k for k in set(d_old) | set(d_new) if d_old.get(k) != d_new.get(k))
    return changed_keys


def analyze_logs(log_paths, cur_msq_path, out_ve_csv, out_msq_path=None, fix_wue=True, min_samples=15, max_delta_pct=12.0):
    cur = parse_msq(cur_msq_path)
    stoich = cur["stoich"]
    rpm_bins = cur["rpmBins"]
    map_bins = cur["fuelLoadBins"]

    _, idx0, rows0 = load_log(log_paths[-1])
    matched_path, matched_mae, cur_mae = find_matching_msq(rows0, idx0, cur_msq_path, DEFAULT_ZX_DIR)
    log_tune = parse_msq(matched_path)
    tune_mismatch = (os.path.abspath(matched_path) != os.path.abspath(cur_msq_path)) and (cur_mae - matched_mae > 0.5)

    print("======================================================================")
    print(f"DIAGNÓSTICO SPEEDUINO — CITROËN ZX EW10A (BASE CurrentTune stoich={stoich:.1f})")
    print("======================================================================")
    print(f"CurrentTune.msq : {cur_msq_path}")
    print(f"Logs analisados : {', '.join(os.path.basename(p) for p in log_paths)}")
    print(f"Compensar WUE->100%: {'SIM' if fix_wue else 'NAO'}")
    if tune_mismatch:
        print(f"[!] ALERTA DE VERSÃO: Logs gravados com '{os.path.basename(matched_path)}' (MAE VE1={matched_mae:.2f}) vs CurrentTune (MAE={cur_mae:.2f}).")

    cells = defaultdict(list)
    for lp in log_paths:
        _names, idx, rows = load_log(lp)
        last_dfco_t = -999.0
        last_ae_t = -999.0
        for r in rows:
            rpm = r[idx["RPM"]]
            if rpm <= 500:
                continue
            t = r[idx["Time"]]
            if r[idx["DFCO"]] > 0:
                last_dfco_t = t
                continue
            if abs(r[idx["Accel Enrich"]] - 100.0) > 2.0 or abs(r[idx["TPS DOT"]]) > 30.0:
                last_ae_t = t
                continue
            if (t - last_dfco_t) < 0.6 or (t - last_ae_t) < 0.3:
                continue
            if r[idx["CLT"]] < 75.0 or r[idx["Hard Limiter"]] > 0 or r[idx["Hard Launch"]] > 0:
                continue
            afr = r[idx["AFR"]]
            if afr <= 6.0 or afr >= 11.2:
                continue

            ri = nearest_idx(r[idx["MAP"]], map_bins)
            ci = nearest_idx(rpm, rpm_bins)
            cells[(ri, ci)].append((afr, r[idx["Gwarm"]]))

    suggested_ve = [[int(round(cur["veTable"][r][c])) for c in range(16)] for r in range(16)]
    changed_cells = []
    clamped_cells = []

    for r in range(16):
        for c in range(16):
            lst = cells.get((r, c), [])
            if len(lst) < min_samples:
                continue
            afr_med = statistics.median(x[0] for x in lst)
            gwarm_med = statistics.median(x[1] for x in lst)
            tgt = target_afr_from_stoich(map_bins[r], rpm_bins[c], stoich)
            ve_logged = log_tune["veTable"][r][c]
            ve_cur = cur["veTable"][r][c]

            wue_factor = (gwarm_med / 100.0) if fix_wue else 1.0
            ve_ideal = ve_logged * wue_factor * (afr_med / tgt)

            ve_min = math.ceil(ve_cur * (1.0 - max_delta_pct / 100.0))
            ve_max = math.floor(ve_cur * (1.0 + max_delta_pct / 100.0))
            ve_ideal_int = int(round(ve_ideal))
            clamped = False
            if ve_ideal_int > ve_max:
                ve_new_int = ve_max
                clamped = True
            elif ve_ideal_int < ve_min:
                ve_new_int = ve_min
                clamped = True
            else:
                ve_new_int = ve_ideal_int

            if ve_new_int != int(round(ve_cur)):
                suggested_ve[r][c] = ve_new_int
                rec = (
                    int(map_bins[r]), int(rpm_bins[c]), len(lst),
                    afr_med, afr_med / stoich, tgt, tgt / stoich, gwarm_med,
                    int(ve_logged), int(ve_cur), round(ve_ideal, 1),
                    ve_new_int, 100.0 * (ve_new_int - ve_cur) / ve_cur, clamped
                )
                changed_cells.append(rec)
                if clamped:
                    clamped_cells.append(rec)

    print(f"\nCélulas válidas (n>={min_samples}): {sum(1 for v in cells.values() if len(v) >= min_samples)} / 256")
    print(f"Células alteradas: {len(changed_cells)} (sendo {len(clamped_cells)} limitadas ao teto ±{max_delta_pct:.0f}%)")

    os.makedirs(os.path.dirname(out_ve_csv), exist_ok=True)
    with open(out_ve_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["MAP_kPa \\ RPM"] + [int(x) for x in rpm_bins])
        for r in range(15, -1, -1):
            w.writerow([int(map_bins[r])] + [suggested_ve[r][c] for c in range(16)])

    audit_csv = out_ve_csv.replace(".csv", "_detalhado.csv")
    with open(audit_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "MAP_kPa", "RPM", "Amostras", "AFR_Med_Log", "Lambda_Log", "AFR_Alvo_8.6", "Lambda_Alvo",
            "Gwarm_Med_%", "VE_Log_v31", "VE_CurrentTune", "VE_Ideal_WUE100", "VE_Sugerida", "Delta_vs_Cur_%", "Limitado_12%"
        ])
        for rec in sorted(changed_cells, key=lambda x: (-x[0], x[1])):
            w.writerow([
                rec[0], rec[1], rec[2], f"{rec[3]:.2f}", f"{rec[4]:.3f}", f"{rec[5]:.1f}", f"{rec[6]:.3f}",
                f"{rec[7]:.1f}", rec[8], rec[9], f"{rec[10]:.1f}", rec[11], f"{rec[12]:+.1f}%", "SIM" if rec[13] else "NAO"
            ])

    print("\n--- TABELA VE PROPOSTA v2 (Base stoich=8.6 + WUE=100% @ 80°C) ---")
    print("MAP\\RPM " + " ".join(f"{int(r):4d}" for r in rpm_bins))
    for r in range(15, -1, -1):
        row_s = f"{int(map_bins[r]):3d} kPa "
        for c in range(16):
            cur_v = int(round(cur["veTable"][r][c]))
            new_v = suggested_ve[r][c]
            mark = "*" if new_v != cur_v else " "
            row_s += f"{new_v:3d}{mark} "
        print(row_s)

    print("\n--- DELTA VE PROPOSTA - CurrentTune ---")
    print("MAP\\RPM " + " ".join(f"{int(r):4d}" for r in rpm_bins))
    for r in range(15, -1, -1):
        row_s = f"{int(map_bins[r]):3d} kPa "
        for c in range(16):
            d = suggested_ve[r][c] - int(round(cur["veTable"][r][c]))
            row_s += f"{d:+4d} " if d != 0 else "   . "
        print(row_s)

    print("\n--- DESTAQUE WOT (90 kPa) ---")
    print("RPM    n   AFR_v31  Lam_v31  Tgt_8.6  Gwarm%  VE_v31  VE_Cur  VE_Ideal  VE_Prop  Delta_Cur%")
    for rec in sorted([x for x in changed_cells if x[0] == 90], key=lambda x: x[1]):
        print(f"{rec[1]:4d} {rec[2]:4d}   {rec[3]:5.2f}    {rec[4]:.3f}    {rec[5]:4.1f}    {rec[7]:5.1f}     {rec[8]:3d}     {rec[9]:3d}     {rec[10]:5.1f}      {rec[11]:3d}     {rec[12]:+6.1f}% {'[CLAMP]' if rec[13] else ''}")

    if out_msq_path:
        changed_keys = build_proposed_msq(cur_msq_path, out_msq_path, cur, suggested_ve, fix_wue=fix_wue)
        print(f"\n[OK] Arquivo MSQ proposto salvo em: {out_msq_path}")
        print(f"     Constantes alteradas vs CurrentTune.msq ({len(changed_keys)}): {', '.join(changed_keys)}")
        print("     advTable1 verificada: 100% INTACTA!")


def main():
    ap = argparse.ArgumentParser(description="Analisador Speeduino ZX 2.0 16V EW10A")
    ap.add_argument("--msq", default=DEFAULT_MSQ)
    ap.add_argument("--logs", nargs="*")
    ap.add_argument("--combine-may9", action="store_true")
    ap.add_argument("--no-fix-wue", action="store_true")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Tabelas_VE", "sugestao_VE_v1.csv"))
    ap.add_argument("--out-msq", default=None)
    args = ap.parse_args()

    if args.combine_may9:
        names = [
            "teste v31.mlg",
            "2026-05-09_09.27.09.mlg",
            "2026-05-09_09.33.23.mlg",
            "2026-05-09_12.41.56.mlg",
            "2026-05-09_12.43.22.mlg",
            "2026-05-09_12.55.21.mlg",
        ]
        log_paths = [os.path.join(DEFAULT_LOG_DIR, n) for n in names]
    elif args.logs:
        log_paths = args.logs
    else:
        cands = glob.glob(os.path.join(DEFAULT_ZX_DIR, "*.csv")) + glob.glob(os.path.join(DEFAULT_LOG_DIR, "*.csv")) + glob.glob(os.path.join(DEFAULT_LOG_DIR, "*.mlg"))
        cands = sorted(cands, key=os.path.getmtime)
        if not cands:
            raise SystemExit("Nenhum log (.csv ou .mlg) encontrado!")
        log_paths = [cands[-1]]

    analyze_logs(
        log_paths,
        args.msq,
        args.out,
        out_msq_path=args.out_msq,
        fix_wue=not args.no_fix_wue,
    )


if __name__ == "__main__":
    main()
