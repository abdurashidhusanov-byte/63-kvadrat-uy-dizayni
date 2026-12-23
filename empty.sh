# ta'mir tugagan, mebelsiz ko'rinish: 4 uslub x 6 rasm
PY=${PY:-python3}
for s in ${STYLES:-D A B C}; do EMPTY=1 $PY scene.py $s sofa,dining,kitchen,bed,kid,top 960 16 2>&1 | grep -E "DONE|Error"; done
