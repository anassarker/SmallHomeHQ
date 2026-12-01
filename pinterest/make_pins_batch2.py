#!/usr/bin/env python3
"""Batch 2 pins — same design system as make_pins.py (batch 1)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
# Reuse helpers without re-running batch 1: import module source up to the pin calls.
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "make_pins.py")).read()
helpers = src.split("A = lambda")[0]
exec(helpers)

A = lambda n: os.path.join(ASSETS, n)

# 11 Pantry (hero, cream bottom band)
design_bottom(A("pantry-organization-rental-no-drilling.jpg"),
              "Rental Pantry, Zero Drilling Needed", f"{OUT}/pin-11.jpg", fx=0.5, fy=0.5)
# 12 Pots & pans (hero, terracotta top band)
design_top(A("store-pots-and-pans-deep-cabinet.jpg"),
           "Deep Cabinet? File Pans Upright", f"{OUT}/pin-12.jpg", fx=0.5, fy=0.5)
# 13 Countertop zones (hero, cream bottom band)
design_bottom(A("small-countertop-organization-five-zones.jpg"),
              "Tiny Counter? Five Zones Fix It", f"{OUT}/pin-13.jpg", fx=0.5, fy=0.5)
# 14 Knife storage (hero, terracotta top band)
design_top(A("knife-storage-without-knife-block.jpg"),
           "Knife Storage Without the Block", f"{OUT}/pin-14.jpg", fx=0.5, fy=0.5)
# 15 Burnt pan (FRESH scene, terracotta top band)
design_top(alt("alt-burnt-pan"),
           "Burnt Pan? Save It Gently", f"{OUT}/pin-15.jpg", fx=0.5, fy=0.5)
# 16 Shower door (FRESH scene, cream bottom band)
design_bottom(alt("alt-shower-door"),
              "Shower Door Stains, Gone Naturally", f"{OUT}/pin-16.jpg", fx=0.5, fy=0.5)
# 17 Bathroom reset (hero, cream bottom band)
design_bottom(A("weekly-bathroom-reset-routine.jpg"),
              "A Bathroom Reset in 20 Minutes", f"{OUT}/pin-17.jpg", fx=0.5, fy=0.5)
# 18 Grout (FRESH scene, terracotta top band)
design_top(alt("alt-grout"),
           "Bright Grout, No Bleach Needed", f"{OUT}/pin-18.jpg", fx=0.5, fy=0.45)
# 19 Renter closet (hero, cream bottom band)
design_bottom(A("closet-organization-renters-no-drill.jpg"),
              "No-Drill Closet, Deposit Safe", f"{OUT}/pin-19.jpg", fx=0.5, fy=0.5)
# 20 Entryway (hero, terracotta top band)
design_top(A("entryway-organization-no-closet-hallway.jpg"),
           "No Entry Closet? No Problem", f"{OUT}/pin-20.jpg", fx=0.5, fy=0.5)
# 21 Storage finds under $25 (FRESH dedicated alternate scene, cream bottom band)
design_bottom(alt("alt-storage-finds"),
              "Budget Finds, Big Kitchen Energy", f"{OUT}/pin-21.jpg", fx=0.5, fy=0.55)
print("done")
