#!/usr/bin/env python3

import sys

if len(sys.argv) >= 3:
    for word in reversed(sys.argv[1:]):
        print(word)
else:
    print("none")