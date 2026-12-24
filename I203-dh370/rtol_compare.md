
record F_inf=1.5 C=10000

| digits | rtol | step cap | end | eta_e | below the crossing | accepted | rejected | root-rank changes | seconds | ends agreeing within the bar |
|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 1e-16 | 0.0002 | a3->0 vertical | 1.1119482532667693 | 2.78039e-6 | 67813 | 2 | 1 | 386 | A |

F'' / (F''_lin sqrt(d0/d)) at the captures, and the crate's end from each state (distance below the crossing in d0: value; end)

- 34 digits, rtol 1e-16, cap 0.0002: F''/prediction 100: 10.014592, 1000: 32.05669, 10000: 115.12257, 100000: 9312.3162
- 34 digits, rtol 1e-16, cap 0.0002: crate 100: a3->0 1.11194825327414; 1000: a3->0 1.11194825327405; 10000: a3->0 1.11194825327436; 100000: a3->0 1.11194825326861

record F_inf=2 C=30000

| digits | rtol | step cap | end | eta_e | below the crossing | accepted | rejected | root-rank changes | seconds | ends agreeing within the bar |
|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 1e-16 | 0.0002 | a3->0 vertical | 1.7289907576843639 | 4.48044e-7 | 75349 | 0 | 1 | 433 | A |
| 34 | 1e-14 | default | a3->0 vertical | 1.7289867975953866 | 4.40813e-6 | 9346 | 7316 | 287 | 924 | B |
| 34 | 1e-13 | default | a3->0 vertical | 1.7289907577090375 | 4.48019e-7 | 2233 | 0 | 1 | 14 | A |
| 34 | 1e-12 | default | a3->0 vertical | 1.7289907577090375 | 4.48019e-7 | 1631 | 0 | 1 | 10 | A |
| 34 | 1e-12 | 0.005 | a3->0 vertical | 1.7289702758485238 | 2.09299e-5 | 8092 | 269 | 183 | 660 | C |
| 60 | 1e-18 | 0.0002 | a3->0 transversal | 1.5683362514513463 | 0.160655 | 471978 | 10 | 1 | 3300 | D |
| 60 | 1e-14 | default | a3->0 vertical | 1.7289868102405596 | 4.39549e-6 | 9360 | 7324 | 343 | 1171 | E |
| 60 | 1e-12 | default | a3->0 vertical | 1.7289907577090375 | 4.48019e-7 | 1631 | 0 | 1 | 7 | A |

F'' / (F''_lin sqrt(d0/d)) at the captures, and the crate's end from each state (distance below the crossing in d0: value; end)

- 34 digits, rtol 1e-16, cap 0.0002: F''/prediction 100: 10.003899, 1000: 31.718034, 10000: 102.98909, 100000: 436.89905, 300000: 2022.0557
- 34 digits, rtol 1e-14, cap default: F''/prediction 100: 1.0225537, 1000: 3.2260781, 10000: 10.201638, 100000: 33.395603, 300000: 61.144012
- 34 digits, rtol 1e-13, cap default: F''/prediction 100: 10.07807, 1000: 31.866728, 10000: 103.19835, 100000: 436.95101, 300000: 2038.0781
- 34 digits, rtol 1e-12, cap default: F''/prediction 100: 10.07807, 1000: 31.866728, 10000: 103.19835, 100000: 443.80958, 300000: 2035.5025
- 34 digits, rtol 1e-12, cap 0.005: F''/prediction 100: 1.0000505, 1000: 1.0001604, 10000: 2.1409102, 100000: 6.8161894, 300000: 11.948651
- 60 digits, rtol 1e-18, cap 0.0002: F''/prediction 100: 1.0000233, 1000: 1.0000736, 10000: 1.0002329, 100000: 1.0007372, 300000: 1.0012779
- 60 digits, rtol 1e-14, cap default: F''/prediction 100: 1.0220038, 1000: 3.2243405, 10000: 10.298104, 100000: 33.373614, 300000: 61.678565
- 60 digits, rtol 1e-12, cap default: F''/prediction 100: 10.07807, 1000: 31.866728, 10000: 103.19835, 100000: 443.80958, 300000: 2035.5025
- 34 digits, rtol 1e-16, cap 0.0002: crate 1000: a3->0 1.72899075768603; 10000: a3->0 1.728990757686; 100000: a3->0 1.72899075768605; 300000: a3->0 1.72899075768555
- 34 digits, rtol 1e-14, cap default: crate 1000: a3->0 1.72898679760275; 10000: a3->0 1.72898679760296; 100000: a3->0 1.72898679760272; 300000: a3->0 1.72898679760274
- 34 digits, rtol 1e-13, cap default: crate 1000: a3->0 1.7289907577107; 10000: a3->0 1.72899075771067; 100000: a3->0 1.72899075771072; 300000: a3->0 1.72899075771022
- 34 digits, rtol 1e-12, cap default: crate 1000: a3->0 1.7289907577107; 10000: a3->0 1.72899075771067; 100000: a3->0 1.7289907577107; 300000: a3->0 1.72899075771022
- 34 digits, rtol 1e-12, cap 0.005: crate 10000: a3->0 1.72897027585611; 100000: a3->0 1.72897027585607; 300000: a3->0 1.72897027585599
- 60 digits, rtol 1e-18, cap 0.0002: crate 
- 60 digits, rtol 1e-14, cap default: crate 1000: a3->0 1.72898681024793; 10000: a3->0 1.72898681024805; 100000: a3->0 1.72898681024789; 300000: a3->0 1.72898681024784
- 60 digits, rtol 1e-12, cap default: crate 1000: a3->0 1.7289907577107; 10000: a3->0 1.72899075771067; 100000: a3->0 1.7289907577107; 300000: a3->0 1.72899075771022

record F_inf=5 C=30000

| digits | rtol | step cap | end | eta_e | below the crossing | accepted | rejected | root-rank changes | seconds | ends agreeing within the bar |
|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 1e-16 | 0.0002 | a3->0 transversal | 4.8096237148746806 | 0.0777367 | 111194 | 3 | 1 | 708 | A |
| 34 | 1e-14 | default | a3->0 transversal | 4.8091027335128681 | 0.0782577 | 19772 | 17 | 1 | 100 | B |
| 34 | 1e-13 | default | a3->0 vertical | 4.887355730375517 | 4.70388e-6 | 2055 | 5 | 1 | 10 | C |
| 34 | 1e-13 | 0.005 | a3->0 vertical | 4.887355730286718 | 4.70396e-6 | 3520 | 3 | 1 | 20 | C |
| 34 | 1e-12 | default | a3->0 vertical | 4.8873557333842105 | 4.70087e-6 | 1456 | 1 | 1 | 6 | C |
| 34 | 1e-12 | 0.005 | a3->0 vertical | 4.8873557297582555 | 4.70449e-6 | 2990 | 1 | 1 | 18 | C |
| 60 | 1e-16 | default | a3->0 transversal | 4.8095762684997179 | 0.0777842 | 48218 | 25 | 1 | 282 | D |
| 60 | 1e-14 | default | a3->0 transversal | 4.8091027335128681 | 0.0782577 | 19772 | 17 | 1 | 112 | B |
| 60 | 1e-12 | default | a3->0 vertical | 4.8873557333842105 | 4.70087e-6 | 1456 | 1 | 1 | 9 | C |

F'' / (F''_lin sqrt(d0/d)) at the captures, and the crate's end from each state (distance below the crossing in d0: value; end)

- 34 digits, rtol 1e-16, cap 0.0002: F''/prediction 100: 1.0004699, 1000: 1.0014892, 10000: 1.0047413, 100000: 1.0153063, 300000: 1.027067
- 34 digits, rtol 1e-14, cap default: F''/prediction 
- 34 digits, rtol 1e-13, cap default: F''/prediction 
- 34 digits, rtol 1e-13, cap 0.005: F''/prediction 100: 10.094311, 1000: 34.060142, 10000: 266.92378
- 34 digits, rtol 1e-12, cap default: F''/prediction 
- 34 digits, rtol 1e-12, cap 0.005: F''/prediction 100: 10.090134, 1000: 34.142297, 10000: 266.55475
- 60 digits, rtol 1e-16, cap default: F''/prediction 
- 60 digits, rtol 1e-14, cap default: F''/prediction 
- 60 digits, rtol 1e-12, cap default: F''/prediction 
- 34 digits, rtol 1e-16, cap 0.0002: crate 
- 34 digits, rtol 1e-14, cap default: crate 
- 34 digits, rtol 1e-13, cap default: crate 100: a3->0 4.88735573038285; 1000: a3->0 4.8873557303831; 10000: a3->0 4.88735573038281
- 34 digits, rtol 1e-13, cap 0.005: crate 100: a3->0 4.88735573029405; 1000: a3->0 4.88735573029431; 10000: a3->0 4.88735573029401
- 34 digits, rtol 1e-12, cap default: crate 100: a3->0 4.8873557333915; 1000: a3->0 4.88735573339177; 10000: a3->0 4.88735573339148
- 34 digits, rtol 1e-12, cap 0.005: crate 100: a3->0 4.88735572976559; 1000: a3->0 4.88735572976583; 10000: a3->0 4.88735572976555
- 60 digits, rtol 1e-16, cap default: crate 
- 60 digits, rtol 1e-14, cap default: crate 
- 60 digits, rtol 1e-12, cap default: crate 100: a3->0 4.8873557333915; 1000: a3->0 4.88735573339177; 10000: a3->0 4.88735573339148

record F_inf=16 C=1e+06

| digits | rtol | step cap | end | eta_e | below the crossing | accepted | rejected | root-rank changes | seconds | ends agreeing within the bar |
|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 1e-16 | 0.0002 | a3->0 vertical | 15.965238729944477 | 1.28916e-7 | 71456 | 3 | 1 | 388 | A |

F'' / (F''_lin sqrt(d0/d)) at the captures, and the crate's end from each state (distance below the crossing in d0: value; end)

- 34 digits, rtol 1e-16, cap 0.0002: F''/prediction 100: 10.007258, 1000: 31.82335, 10000: 106.54874, 100000: 703.82902
- 34 digits, rtol 1e-16, cap 0.0002: crate 1000: a3->0 15.965238729945; 10000: a3->0 15.965238729945; 100000: a3->0 15.965238729945

record F_inf=64 C=1e+06

| digits | rtol | step cap | end | eta_e | below the crossing | accepted | rejected | root-rank changes | seconds | ends agreeing within the bar |
|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 1e-14 | default | a3->0 transversal | 63.973140916480039 | 0.00625465 | 9922 | 18 | 1 | 56 | A |
| 34 | 1e-13 | default | a3->0 transversal | 63.973131569673125 | 0.006264 | 6363 | 10 | 1 | 39 | B |
| 34 | 1e-12 | default | a3->0 transversal | 63.973095793650759 | 0.00629977 | 4136 | 7 | 1 | 26 | C |
| 60 | 1e-16 | default | a3->0 transversal | 63.973150660733316 | 0.00624491 | 24331 | 25 | 1 | 154 | D |
| 60 | 1e-14 | default | a3->0 transversal | 63.973140916480039 | 0.00625465 | 9922 | 18 | 1 | 66 | A |
| 60 | 1e-12 | default | a3->0 transversal | 63.973095793650759 | 0.00629977 | 4136 | 7 | 1 | 28 | C |

F'' / (F''_lin sqrt(d0/d)) at the captures, and the crate's end from each state (distance below the crossing in d0: value; end)

- 34 digits, rtol 1e-14, cap default: F''/prediction 100: 1.0023454, 1000: 1.0074976, 10000: 1.0244925, 100000: 1.0848317, 300000: 1.1593832
- 34 digits, rtol 1e-13, cap default: F''/prediction 100: 1.0023462, 1000: 1.0074959, 10000: 1.0245056, 100000: 1.0847859, 300000: 1.159489
- 34 digits, rtol 1e-12, cap default: F''/prediction 100: 1.0023455, 1000: 1.0075108, 10000: 1.0245375, 100000: 1.0851602, 300000: 1.1604481
- 60 digits, rtol 1e-16, cap default: F''/prediction 100: 1.0023446, 1000: 1.0074944, 10000: 1.0244814, 100000: 1.0846757, 300000: 1.159539
- 60 digits, rtol 1e-14, cap default: F''/prediction 100: 1.0023454, 1000: 1.0074976, 10000: 1.0244925, 100000: 1.0848317, 300000: 1.1593832
- 60 digits, rtol 1e-12, cap default: F''/prediction 100: 1.0023455, 1000: 1.0075108, 10000: 1.0245375, 100000: 1.0851602, 300000: 1.1604481
- 34 digits, rtol 1e-14, cap default: crate 
- 34 digits, rtol 1e-13, cap default: crate 
- 34 digits, rtol 1e-12, cap default: crate 
- 60 digits, rtol 1e-16, cap default: crate 
- 60 digits, rtol 1e-14, cap default: crate 
- 60 digits, rtol 1e-12, cap default: crate 

record F_inf=128 C=-1e+06

| digits | rtol | step cap | end | eta_e | below the crossing | accepted | rejected | root-rank changes | seconds | ends agreeing within the bar |
|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 1e-14 | default | a3->0 transversal | 127.98348527832551 | 0.00313137 | 10812 | 16 | 1 | 50 | A |
| 34 | 1e-13 | default | a3->0 transversal | 127.98348180583136 | 0.00313484 | 6927 | 10 | 1 | 37 | B |
| 34 | 1e-12 | default | a3->0 transversal | 127.98345335572052 | 0.00316329 | 4535 | 7 | 1 | 19 | C |
| 60 | 1e-16 | default | a3->0 transversal | 127.98349463486386 | 0.00312201 | 26485 | 29 | 1 | 183 | D |
| 60 | 1e-14 | default | a3->0 transversal | 127.98348527832551 | 0.00313137 | 10812 | 16 | 1 | 57 | A |
| 60 | 1e-12 | default | a3->0 transversal | 127.98345335572052 | 0.00316329 | 4535 | 7 | 1 | 29 | C |

F'' / (F''_lin sqrt(d0/d)) at the captures, and the crate's end from each state (distance below the crossing in d0: value; end)

- 34 digits, rtol 1e-14, cap default: F''/prediction 100: 1.0019216, 1000: 1.0061289, 10000: 1.0199177, 100000: 1.0678925, 300000: 1.1264588
- 34 digits, rtol 1e-13, cap default: F''/prediction 100: 1.0019217, 1000: 1.006132, 10000: 1.0199455, 100000: 1.0679703, 300000: 1.1268877
- 34 digits, rtol 1e-12, cap default: F''/prediction 100: 1.001922, 1000: 1.0061322, 10000: 1.0199229, 100000: 1.0679489, 300000: 1.1269309
- 60 digits, rtol 1e-16, cap default: F''/prediction 100: 1.0019211, 1000: 1.0061298, 10000: 1.0199096, 100000: 1.0679373, 300000: 1.1263692
- 60 digits, rtol 1e-14, cap default: F''/prediction 100: 1.0019216, 1000: 1.0061289, 10000: 1.0199177, 100000: 1.0678925, 300000: 1.1264588
- 60 digits, rtol 1e-12, cap default: F''/prediction 100: 1.001922, 1000: 1.0061322, 10000: 1.0199229, 100000: 1.0679489, 300000: 1.1269309
- 34 digits, rtol 1e-14, cap default: crate 
- 34 digits, rtol 1e-13, cap default: crate 
- 34 digits, rtol 1e-12, cap default: crate 
- 60 digits, rtol 1e-16, cap default: crate 
- 60 digits, rtol 1e-14, cap default: crate 
- 60 digits, rtol 1e-12, cap default: crate 

record F_inf=128 C=-30000

| digits | rtol | step cap | end | eta_e | below the crossing | accepted | rejected | root-rank changes | seconds | ends agreeing within the bar |
|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 1e-16 | 0.0002 | a3->0 transversal | 127.98407965580885 | 0.00311979 | 91617 | 0 | 1 | 607 | A |
| 34 | 1e-14 | default | a3->0 transversal | 127.98406745819655 | 0.00313199 | 11782 | 16 | 1 | 56 | B |
| 34 | 1e-13 | default | a3->0 transversal | 127.98405018350361 | 0.00314926 | 7543 | 10 | 1 | 41 | C |
| 34 | 1e-12 | default | a3->0 vertical | 127.98719880602192 | 6.37727e-7 | 1396 | 3 | 1 | 6 | D |
| 34 | 1e-12 | 0.01 | a3->0 vertical | 127.98719880588304 | 6.37866e-7 | 1825 | 4 | 1 | 8 | D |
| 34 | 1e-12 | 0.005 | a3->0 vertical | 127.98719880583109 | 6.37918e-7 | 2743 | 3 | 1 | 16 | D |
| 34 | 1e-12 | 0.002 | a3->0 vertical | 127.98719880577297 | 6.37976e-7 | 5591 | 0 | 1 | 30 | D |
| 60 | 1e-16 | default | a3->0 transversal | 127.98407703782878 | 0.00312241 | 28838 | 33 | 1 | 164 | E |
| 60 | 1e-14 | default | a3->0 transversal | 127.98406745819655 | 0.00313199 | 11782 | 16 | 1 | 62 | B |
| 60 | 1e-12 | default | a3->0 vertical | 127.98719880602192 | 6.37727e-7 | 1396 | 3 | 1 | 9 | D |

F'' / (F''_lin sqrt(d0/d)) at the captures, and the crate's end from each state (distance below the crossing in d0: value; end)

- 34 digits, rtol 1e-16, cap 0.0002: F''/prediction 100: 1.0015729, 1000: 1.0050107, 10000: 1.0162028, 100000: 1.0545892, 300000: 1.1004234
- 34 digits, rtol 1e-14, cap default: F''/prediction 
- 34 digits, rtol 1e-13, cap default: F''/prediction 
- 34 digits, rtol 1e-12, cap default: F''/prediction 
- 34 digits, rtol 1e-12, cap 0.01: F''/prediction 100: 10.289207, 1000: 41.450964
- 34 digits, rtol 1e-12, cap 0.005: F''/prediction 100: 10.265009, 1000: 41.492527
- 34 digits, rtol 1e-12, cap 0.002: F''/prediction 100: 10.265603, 1000: 41.413312
- 60 digits, rtol 1e-16, cap default: F''/prediction 
- 60 digits, rtol 1e-14, cap default: F''/prediction 
- 60 digits, rtol 1e-12, cap default: F''/prediction 
- 34 digits, rtol 1e-16, cap 0.0002: crate 
- 34 digits, rtol 1e-14, cap default: crate 
- 34 digits, rtol 1e-13, cap default: crate 
- 34 digits, rtol 1e-12, cap default: crate 100: a3->0 127.987198806024; 1000: a3->0 127.987198806024
- 34 digits, rtol 1e-12, cap 0.01: crate 100: a3->0 127.987198805885; 1000: a3->0 127.987198805885
- 34 digits, rtol 1e-12, cap 0.005: crate 100: a3->0 127.987198805833; 1000: a3->0 127.987198805833
- 34 digits, rtol 1e-12, cap 0.002: crate 100: a3->0 127.987198805775; 1000: a3->0 127.987198805775
- 60 digits, rtol 1e-16, cap default: crate 
- 60 digits, rtol 1e-14, cap default: crate 
- 60 digits, rtol 1e-12, cap default: crate 100: a3->0 127.987198806024; 1000: a3->0 127.987198806024
