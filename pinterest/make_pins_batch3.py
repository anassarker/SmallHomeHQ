#!/usr/bin/env python3
"""Batch 3 pins, same design system as make_pins.py (batch 1) and batch 2."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Reuse helpers without re-running batch 1: import module source up to the pin calls.
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_pins.py")).read()
helpers = src.split("A = lambda")[0]
exec(helpers)

A = lambda n: os.path.join(ASSETS, n)

# 22 Spice storage (hero, cream bottom band, fresh crop of the drawer photo)
design_bottom(A("spice-storage-small-kitchen-renter-friendly.jpg"),
              "See Every Spice at a Glance", f"{OUT}/pin-22.jpg", fx=0.5, fy=0.42)
# 23 Glass stovetop (hero, terracotta top band)
design_top(A("clean-glass-stovetop-without-scratching.jpg"),
           "Glass Stovetop, Zero Scratches", f"{OUT}/pin-23.jpg", fx=0.5, fy=0.5)
# 24 Studio zoning (hero, cream bottom band, fresh crop favoring the living zone)
design_bottom(A("studio-apartment-zones-one-room.jpg"),
              "One Studio, Four Clear Zones", f"{OUT}/pin-24.jpg", fx=0.42, fy=0.5)
print("done")
