PY=${PY:-python3}   # bpy, numpy, pillow o'rnatilgan python
timeout 580 $PY scene.py $1 $2 ${3:-480} ${4:-12} 2>&1|grep -A9 "Trace\|Error"
