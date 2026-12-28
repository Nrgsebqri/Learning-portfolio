"""Steel beam check sketch: bending stress vs yield (educational)."""
load_kn_m, span_m = 12.0, 6.0
moment = load_kn_m*span_m**2/8  # kN.m, simply supported UDL
section_modulus_cm3 = 557  # example IPE300
stress_mpa = moment*1e6/(section_modulus_cm3*1e3)
print(f"max moment {moment:.1f} kN.m  stress {stress_mpa:.0f} MPa  yield S235=235 MPa  ok={stress_mpa<235}")
