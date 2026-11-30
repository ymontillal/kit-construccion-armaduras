# Validation of the calculation engine

Reference: Beer, Johnston, Mazurek and Eisenberg, *Mecánica vectorial para ingenieros: Estática*, 9th ed., McGraw-Hill, 2010 (Spanish edition of *Vector Mechanics for Engineers: Statics*), chapter 6. Convention: + tension (T), − compression (C).

| Problem | Member | Book | Computed (exact) | Decimal | Rel. error | Match? |
|---|---|---|---|---|---|---|
| Sample Problem 6.1 | AB | 1 500 lb T | 1500 | 1500.0000 | 0.00 % | Yes |
| Sample Problem 6.1 | AD | 2 500 lb C | -2500 | -2500.0000 | 0.00 % | Yes |
| Sample Problem 6.1 | BD | 2 500 lb T | 2500 | 2500.0000 | 0.00 % | Yes |
| Sample Problem 6.1 | DE | 3 000 lb C | -3000 | -3000.0000 | 0.00 % | Yes |
| Sample Problem 6.1 | BE | 3 750 lb C | -3750 | -3750.0000 | 0.00 % | Yes |
| Sample Problem 6.1 | BC | 5 250 lb T | 5250 | 5250.0000 | 0.00 % | Yes |
| Sample Problem 6.1 | CE | 8 750 lb C | -8750 | -8750.0000 | 0.00 % | Yes |
| Sample Problem 6.2 | EF | 5 kips C | -5 | -5.0000 | 0.00 % | Yes |
| Sample Problem 6.2 | GI | 10.4 kips C | -52/5 | -10.4000 | 0.00 % | Yes |
| Sample Problem 6.3 | GI | 13.1 kN T | 105/8 | 13.1250 | 0.04 % | Yes |
| Sample Problem 6.3 | FH | 13.8 kN C | -221/16 | -13.8125 | 0.02 % | Yes |
| Sample Problem 6.3 | GH | 1.37 kN C | -√(481)/16 | -1.3707 | 0.02 % | Yes |
| Problem 6.9 (Pratt roof truss) | AB | 47.2 kN C | -153√(40343591836734675265306122449)/651428571428570 | -47.1750 | 0.05 % | Yes |
| Problem 6.9 (Pratt roof truss) | AC | 44.6 kN T | 2907000000000000/65142857142857 | 44.6250 | 0.06 % | Yes |
| Problem 6.9 (Pratt roof truss) | BC | 10.5 kN C | -21888000000000105/2084571428571424 | -10.5000 | 0.00 % | Yes |
| Problem 6.9 (Pratt roof truss) | BD | 47.2 kN C | -2907√(28609306122448995265306122449)/10422857142857120 | -47.1750 | 0.05 % | Yes |
| Problem 6.9 (Pratt roof truss) | CD | 17.5 kN T | 36480000000000175/2084571428571424 | 17.5000 | 0.00 % | Yes |
| Problem 6.9 (Pratt roof truss) | CE | 30.6 kN T | 245/8 | 30.6250 | 0.08 % | Yes |
| Problem 6.9 (Pratt roof truss) | DE | 0 | 0 | 0.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | AB | 1 500 lb C | -1500 | -1500.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | FH | 1 500 lb C | -1500 | -1500.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | AC | 1 200 lb T | 1200 | 1200.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | CE | 1 200 lb T | 1200 | 1200.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | EG | 1 200 lb T | 1200 | 1200.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | GH | 1 200 lb T | 1200 | 1200.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | BC | 0 | 0 | 0.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | FG | 0 | 0 | 0.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | BD | 1 000 lb C | -1000 | -1000.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | DF | 1 000 lb C | -1000 | -1000.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | BE | 500 lb C | -500 | -500.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | EF | 500 lb C | -500 | -500.0000 | 0.00 % | Yes |
| Problem 6.11 (Howe roof truss) | DE | 600 lb T | 600 | 600.0000 | 0.00 % | Yes |
| Problem 6.43 (Warren bridge truss) | CE | 8 000 lb T | 8000 | 8000.0000 | 0.00 % | Yes |
| Problem 6.43 (Warren bridge truss) | DE | 2 600 lb T | 2600 | 2600.0000 | 0.00 % | Yes |
| Problem 6.43 (Warren bridge truss) | DF | 9 000 lb C | -9000 | -9000.0000 | 0.00 % | Yes |
| Problem 6.44 (Warren bridge truss) | EG | 7 500 lb T | 7500 | 7500.0000 | 0.00 % | Yes |
| Problem 6.44 (Warren bridge truss) | FG | 3 900 lb C | -3900 | -3900.0000 | 0.00 % | Yes |
| Problem 6.44 (Warren bridge truss) | FH | 6 000 lb C | -6000 | -6000.0000 | 0.00 % | Yes |
| Problem 6.53 (Pratt roof truss) | CE | 8 kN T | 8 | 8.0000 | 0.00 % | Yes |
| Problem 6.53 (Pratt roof truss) | DE | 4.5 kN C | -9/2 | -4.5000 | 0.00 % | Yes |
| Problem 6.53 (Pratt roof truss) | DF | 10 kN C | -10 | -10.0000 | 0.00 % | Yes |
| Problem 6.54 (Pratt roof truss) | FH | 10 kN C | -10 | -10.0000 | 0.00 % | Yes |
| Problem 6.54 (Pratt roof truss) | FI | 4.92 kN T | √(97)/2 | 4.9244 | 0.09 % | Yes |
| Problem 6.54 (Pratt roof truss) | GI | 6 kN T | 6 | 6.0000 | 0.00 % | Yes |

**Result: 44 of 44 values match the book.** Exact solution time per truss: 0.02–0.17 s.

## Method of sections versus method of joints

| Problem | Cut | Equation used | Result | Same as by joints? |
|---|---|---|---|---|
| Sample Problem 6.2 | EG EF DF | ΣM about F = 0 | F_EG = -72/5 (14.4 kips C) | Yes |
| Sample Problem 6.2 | EG EF DF | ΣF perpendicular to EG and DF = 0 | F_EF = -5 (5 kips C) | Yes |
| Sample Problem 6.2 | EG EF DF | ΣM about E = 0 | F_DF = 152/5 (30.4 kips T) | Yes |
| Sample Problem 6.2 | GI HI HJ | ΣM about H = 0 | F_GI = -52/5 (10.4 kips C) | Yes |
| Sample Problem 6.2 | GI HI HJ | ΣF perpendicular to GI and HJ = 0 | F_HI = 33*sqrt(41)/5 (42.3 kips T) | Yes |
| Sample Problem 6.2 | GI HI HJ | ΣM about I = 0 | F_HJ = 0 (0) | Yes |
| Sample Problem 6.3 | FH GH GI | ΣM about G = 0 | F_FH = -221/16 (13.8 kN C) | Yes |
| Sample Problem 6.3 | FH GH GI | ΣM about L = 0 | F_GH = -sqrt(481)/16 (1.37 kN C) | Yes |
| Sample Problem 6.3 | FH GH GI | ΣM about H = 0 | F_GI = 105/8 (13.1 kN T) | Yes |

## Zero-force members: inspection versus calculation

| Problem | Found by inspection | Zero in the calculation |
|---|---|---|
| Sample Problem 6.1 | — | — |
| Sample Problem 6.2 | AB, AC | AB, AC, HJ, JK |
| Sample Problem 6.3 | JK | JK |
| Problem 6.9 (Pratt roof truss) | DE | DE |
| Problem 6.11 (Howe roof truss) | BC, FG | BC, FG |
| Problem 6.43 (Warren bridge truss) | — | — |
| Problem 6.44 (Warren bridge truss) | — | — |
| Problem 6.53 (Pratt roof truss) | FG | FG |
| Problem 6.54 (Pratt roof truss) | FG | FG |

Inspection only anticipates the zero-force members that follow from geometry and the absence of load; a member can carry zero force because of the particular loading (for example HJ and JK in Sample Problem 6.2).

## Note on the book

In Problem 6.53 the statement asks for the forces in CD, DE and DF, but the answer appendix (p. 620) prints “F_CE 8.00 kN T”. The engine gives F_CE = 8 kN T (the printed value) and F_CD = √13 ≈ 3.61 kN T: the appendix reports CE instead of CD.

Two more misprints were found while testing the kit with other problems of the chapter (not part of this table): in Problem 6.20 the appendix gives F_HJ = F_JL = 4.42 kN C, while equilibrium of joint L gives 3√2 ≈ 4.24 kN C; in Problem 6.52 the appendix labels the member GI as “OI” (13.02 kips T).

## Procedure generated for Sample Problem 6.1

```
Free body: entire truss (moments about C)
    60000 - 6*E_y = 0
    C_x = 0
    C_y + E_y - 3000 = 0
    → C_x = 0 lb; C_y = -7000 lb; E_y = 10000 lb
Free body: joint A
    F_AB + 3*F_AD/5 = 0
    -4*F_AD/5 - 2000 = 0
    → F_AB = 1 500 lb T; F_AD = 2 500 lb C
Free body: joint D
    -3*F_AD/5 + 3*F_BD/5 + F_DE = 0
    4*F_AD/5 + 4*F_BD/5 = 0
    → F_BD = 2 500 lb T; F_DE = 3 000 lb C
Free body: joint B
    -F_AB + F_BC - 3*F_BD/5 + 3*F_BE/5 = 0
    -4*F_BD/5 - 4*F_BE/5 - 1000 = 0
    → F_BC = 5 250 lb T; F_BE = 3 750 lb C
Free body: joint C
    C_x - F_BC - 3*F_CE/5 = 0
    C_y - 4*F_CE/5 = 0
    → F_CE = 8 750 lb C
Free body: joint E  [check (all forces already known)]
    -3*F_BE/5 + 3*F_CE/5 - F_DE = 0
    E_y + 4*F_BE/5 + 4*F_CE/5 = 0
```
