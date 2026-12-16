#!/bin/sh
# Test for decodable_check.py. Reads only files in samples/; writes nothing; no network.
# Usage, from anywhere: sh <path>/tools/test_decodable_check.sh   Exit 0 = all expectations met.
D=$(cd "$(dirname "$0")" && pwd)
C="$D/decodable_check.py"
fails=0
expect() { # expect <exit-code> <story> <file>
  python3 -I "$C" "$2" "$D/$3" >/dev/null 2>&1; got=$?
  if [ "$got" -eq "$1" ]; then echo "ok    story $2 $3 (exit $got)"; else echo "WRONG story $2 $3 (exit $got, expected $1)"; fails=$((fails+1)); fi
}
expect 0 1 samples/story1-sample.txt
expect 0 6 samples/story6-sample.txt
expect 1 1 samples/planted/s1-up.txt
expect 1 6 samples/planted/s6-said-gran-put-nans.txt
expect 1 3 samples/planted/s3-I-too-early.txt
expect 1 2 samples/planted/s2-letters-too-early.txt
expect 1 5 samples/planted/s5-final-blends.txt
echo "test result: $fails wrong"
[ "$fails" -eq 0 ]
