# cq.sh name cuts... : composite queue, one after another
cd /tmp/claude-0/s/924393148190/scratchpad/ep60/e1
while pgrep -f "[c]omp.py [A-Z]" >/dev/null; do sleep .5; done
TH=${TH:-2} OMP_NUM_THREADS=2 /opt/mm/root/envs/ai/bin/python comp.py "$@"
