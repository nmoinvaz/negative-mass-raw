#!/bin/bash
cd ~/lib357/multishoot
export OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
CARGO_TARGET_DIR=/home/sprite/lib357/tgt-portable nice -n 10 cargo test --release --features portable -j 3 -- --nocapture --test-threads 2 > /home/sprite/out357/raw/I357-negative-mass-sprite2/test_portable_full.log 2>&1
echo "exit=$?" >> /home/sprite/out357/raw/I357-negative-mass-sprite2/test_portable_full.log
RUSTFLAGS="-C target-feature=+avx2,+fma" CARGO_TARGET_DIR=/home/sprite/lib357/tgt-avx2 nice -n 10 cargo test --release -j 3 -- --nocapture --test-threads 2 > /home/sprite/out357/raw/I357-negative-mass-sprite2/test_avx2_full.log 2>&1
echo "exit=$?" >> /home/sprite/out357/raw/I357-negative-mass-sprite2/test_avx2_full.log
