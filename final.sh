PY=${PY:-python3}   # bpy, numpy, pillow o'rnatilgan python
for s in A B C; do $PY scene.py $s sofa,dining,kitchen,bed,kid,bath,dress,hall,tv,top 1080 24 2>&1 | grep -E "DONE|Error"; done
