set -e
g++ -O2 -std=c++20 correct.cpp -o correct
g++ -O2 -std=c++20 wrong.cpp -o wrong
g++ -O2 -std=c++20 gen.cpp -o gen

for ((i = 1; ; ++i)); do
    ./gen $i > in
    ./correct < in > ok || break
    ./wrong < in > wa || break
    diff -bB ok wa > /dev/null || break
    echo "Passed: $i"
done
echo "FAIL on test $i:" && cat in
echo "--- WA ---" && cat wa
echo "--- OK ---" && cat ok
