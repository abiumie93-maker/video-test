#!/bin/bash
cd "$(dirname "$0")"
for pair in k1:LIPOKIDS_1_UjianSemut k2:LIPOKIDS_2_RM3Sehari k3:LIPOKIDS_3_Selesema c1:LIPOC_1_ManusiaVitaminC c2:LIPOC_2_3Kesan c3:LIPOC_3_TakBercampur; do
  NOMUSIC= bash tools/fin.sh ${pair%%:*} ${pair##*:} || echo "FAIL $pair"
done
echo ALLDONE
