CP-H04 exact deterministic computation; Python 3.13.5, SymPy 1.14.0, g++ Debian 14.2.0-19.
Compile and run from this directory:
g++ -O3 -std=c++17 scan.cpp -o scan
./scan 4096 > candidates4096.txt
./scan 1048576 > candidates1048576.txt 2> scan-summary.txt
python cert_scan.py candidates1048576.txt > certificate-output.txt
python check_isogenies.py certificate-output.txt > isogeny-output.txt
The long candidate and certificate outputs are generated, not committed; SHA256 below records their exact local bytes.
fba982bb10029e201c8d2e6de5d9e77c493c318963433079c42471029f5ef292  scan.cpp
06232d88b6c495be6f8b7ad36f97eabd4f496a02367878e7585a7c0790fad38d  cert_scan.py
84e665467f1d4fa0e62d462537b19cb8bd60811c07fabcec901e4ada7b1957ab  check_isogenies.py
67afb94c24d606570f01de72e536f6e9454493c2382625787a460725858a49b1  candidates1048576.txt
b4b1239aef2799c58a6ab3ad0ab920866cb54419ebe8e8431eeb687c83a9dc72  scan-summary.txt
09b5b5da8494b99bf521923000bcb5d93a61274ff8068bbc028f8a6d01527066  certificate-output.txt
55f87600a3d90a9fcbb5ca1aa467e2c66e11b1e79b049ec4f426232c57adff59  isogeny-output.txt

Exact count H<=4096: eligible 319076, necessary 159, interior triples 22, interior lifts 24, visited radical candidates 21644.
Exact decision H<=1048576: eligible 20888283851, interior triples 891, interior lifts 1186, negative logarithmic size 267, other interior triples positive 624, no zero physical norm.
Unique minimum: (80000,453871,533871), shadow 3800/13689, exp(s) in [0.000697068634,0.000697068635].
Four negative cases have pole height >= original; 171 pole triples high-dyadic positive; 93 low-dyadic; 3 high-dyadic negative.
All 16 overlapping adjacent displayed intervals of negative nonminimum sizes explained by the actual isogenies in isogeny-output.txt.

CP-081 live update:
python check_descent.py certificate-output.txt > descent-output.txt
c3ca17aaa63cdb6fc08c3eb77bacbc459ea4507131e4421f28cac2c18915a2ba  check_descent.py
9f5b680cda7cb770add5c0a27a2e12c7da2436c532317c2108c1d72c2334946f  descent-output.txt
Of 177 subunit lifts satisfying Main's sufficient descent criterion Q<=dL*dR, all descend, but 114 poles are high-dyadic positive, 61 low-dyadic, and only 2 high-dyadic negative.
