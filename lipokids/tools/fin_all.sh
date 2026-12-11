#!/bin/bash
# Render + mix all 10 Lipo-Kids videos (NOMUSIC, beg kuning).
cd "$(dirname "$0")/.."
while read v n; do bash tools/fin.sh $v $n; done <<'L'
v01 LIPOKIDS_01_RM3Sehari
v02 LIPOKIDS_02_PickyEater
v03 LIPOKIDS_03_SedapKe
v04 LIPOKIDS_04_3CaraMakan
v05 LIPOKIDS_05_ItsTime
v06 LIPOKIDS_06_1Sachet2Sudu
v07 LIPOKIDS_07_MakanApaTu
v08 LIPOKIDS_08_Investment
v09 LIPOKIDS_09_ApaDalam
v10 LIPOKIDS_10_Tekstur
L
