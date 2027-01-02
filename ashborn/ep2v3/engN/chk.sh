bash b.sh; for f in ep3 moor ruins shepherd hill; do node --input-type=module --check < $f.js 2>&1 | grep -A3 -B3 Error && exit 1; done; exit 0
