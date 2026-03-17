#EMI 
# [P×R×(1+R)^N] / [(1+R)^N−1] 
P= 500000
R =9
N =60
interest =(R/12)
emi= P*R*((1+R)**N/((1+R)**N)-1)
print(emi)