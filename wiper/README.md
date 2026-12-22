# Wiper Nakamichi — 6 video TOUR (≤1 min, beg kuning, tanpa muzik)

Sumber: folder Drive `13edYu8UZ3TIyDcS5GOqLIRUrjYprHzEl` (`ids.txt`, `dl.sh`), 19 klip.
- **Perodua Axia** (kereta isteri, malam, Dis 2026): `h1222` talking head (100 s), `c261222_225032` selfie musim hujan + uji,
  `c261222_224939` uji dari dalam, `c261222_224751` close-up pasang, `225314/225320` kotak NRD10.
- **Proton Persona** (merah, Nov 2025): `c251110_182910` uji air, `c251110_174509` uji sabun dari dalam, `c251110_183014`
  selfie "pilih model betul", senyap: `174155/174259` pasang, `174402` spray, `173444/173458` pek "PERSONA16 16 INCH".

| projek | render | tempoh |
|---|---|---|
| ax1 | Wiper_Axia_MusimHujan | 49.3 s |
| ax2 | Wiper_Axia_2Tahun | 57.0 s |
| ps1 | Wiper_Persona_Clear | 43.4 s |
| ps2 | Wiper_Persona_Sabun | 47.0 s |
| axp | Wiper_Axia_CaraPasang | 59.3 s |
| psp | Wiper_Persona_CaraPasang | 54.3 s |

```
python3 tools/mkwords.py && python3 tools/gen_w.py          # projek ax1..psp
bash tools/fin.sh ax1 Wiper_Axia_MusimHujan                  # render + mix (NOMUSIC)
bash tools/covers.sh                                          # covers/*_Cover.jpg
```
Tajuk TikTok: `CAPTIONS.md`. Transkrip `h1222` dan `224751` dibuat ikut ketulan (fail panjang tergantung / masa meleret).
