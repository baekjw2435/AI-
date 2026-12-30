#!/bin/bash
# 재기 도구는 메모리 1.5GB 안에서만 돌린다(6시 51분 사고 뒤)
ulimit -d ${LIMKB:-2500000}; exec "$@"
