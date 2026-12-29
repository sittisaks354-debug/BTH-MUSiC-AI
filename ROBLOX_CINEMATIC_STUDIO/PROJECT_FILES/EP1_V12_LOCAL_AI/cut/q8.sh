cd /tmp/claude-0/s/924393148190/scratchpad/ep60/e1; P=/opt/mm/root/envs/ai/bin/python
while pgrep -f "[p]ic.py p0.json" >/dev/null; do sleep .5; done; date
$P ../ai/enc.py p1.json p1.pt && $P pic.py p1.json p1.pt o; date
(cd ../mus && $P acel.py m1.json > acel.log 2>&1); date
(cd ../ai && $P wan.py ../e1/w1.json ../e1/w1.pt ../e1/w1c.pt ../e1/v); date
while [ ! -f k2/S11b.png ] || [ ! -f k2/S12b.png ]; do sleep 1; done
python3 mkw.py w2.json S11b:49 S12b:33 && $P ../ai/wtxt.py w2.json w2.pt && $P ../ai/prep.py w2.json w2c.pt && (cd ../ai && $P wan.py ../e1/w2.json ../e1/w2.pt ../e1/w2c.pt ../e1/v); date
bash runpic.sh; date
