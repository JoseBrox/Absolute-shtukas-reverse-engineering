# CP-H05 reproducibility

Run CP-H04's exact scan/certificate commands in computations/CP-H04 as in its README.txt, generating candidates1048576.txt and certificate-output.txt. Then from repository root run python computations/CP-H05/check_new.py and compare to output.txt. Actually executed with Python 3.13.5 and SymPy 1.14.0. No new scan beyond those pinned inputs. The checker uses exact integer/rational algebra and CP-H04's outward interval arithmetic. The p=5 table is from the pinned AKS28 actual contact and derivative orders, not a new nome computation.

SHA256 check_new.py 07c2d365e832b8591a3b33e51484c77cbbbd194054ac5b433ce707225d3f9c9b
SHA256 output.txt 76381ff8addbf05a7439c38294a046613a22e287f127ccaadea85351067cc397
Git blobs respectively 2ed987311e55462aed043f7f180299c6467e4ce1 and a8ff8d085c93556116f851d186484acb4d86faa9.
