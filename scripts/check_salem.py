"""Check all the printed decimal places using an exact sign test.
The coefficients come from https://www.cecm.sfu.ca/organics/papers/boyd/paper/html/Salem.html
"""
from fractions import Fraction
import csv
value='1.2767796740190168611364971576050671693954252476663'
half=[1,-1,-1,1,0,0,0,0,0,-1,0,1]
coeff=half+half[-2::-1]
def f(x):
    y=0
    for a in coeff:y=y*x+a
    return y
def run():
    d=len(value.split('.')[1])
    # Find a narrow interval with rational endpoints, then compare the precision
    # of the actual decimal to the midpoint boundaries for nearest rounding.
    lo,hi=Fraction('1.27'),Fraction('1.28')
    assert f(lo)<0<f(hi)
    for _ in range(205):
        m=(lo+hi)/2
        if f(m)<0:lo=m
        else:hi=m
    target=Fraction(value)
    halfstep=Fraction(1,2*10**d)
    assert target-halfstep<lo<hi<target+halfstep
    assert f(target-halfstep)<0<f(target+halfstep)
    # A direct lower bound on the derivative throughout [1.27,1.28].
    terms=[(22-i)*a for i,a in enumerate(coeff[:-1])]
    # Subdivide into 100 small intervals.
    for k in range(12700,12800):
        assert sum(a*Fraction(k+(a<0),10000)**(21-i)for i,a in enumerate(terms))>0
    from decimal import Decimal as D,localcontext
    with localcontext() as c:
        c.prec=65
        approx=D(m.numerator)/D(m.denominator)
        print(d,'places after the point correctly rounded',approx)
        with open('evidence/salem.csv','w',newline='')as out:
            w=csv.writer(out)
            w.writerow(['source','degree','coefficients, highest to lowest','printed','computed to 58 decimal places'])
            w.writerow(['https://www.cecm.sfu.ca/organics/papers/boyd/paper/html/Salem.html',22,' '.join(map(str,coeff)),value,f'{approx:.58f}'])
if __name__=='__main__':run()
