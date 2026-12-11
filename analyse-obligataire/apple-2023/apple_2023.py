"""Apple 2.40% due 2023: regular semiannual coupons, nominal 100.
30/360 US: dates used here all fall on day 3 (no month-end adjustment).
Run: python apple_2023.py ; optional: pip install xlsxwriter
"""
from datetime import date, datetime

def calculate(settle, y):
    dates = [date(a,m,3) for a in range(2013,2024) for m in (5,11)
             if date(2013,5,3)<=date(a,m,3)<=date(2023,5,3)]
    prev = max(d for d in dates if d <= settle)
    future = [d for d in dates if d > settle]
    elapsed = ((settle.year-prev.year)*360+(settle.month-prev.month)*30+settle.day-prev.day)/180
    times = [k+1-elapsed for k in range(len(future))]
    pv = [(1.2+(100 if d==dates[-1] else 0))/(1+y/2)**t for d,t in zip(future,times)]
    dirty = sum(pv)
    return (dirty-1.2*elapsed,dirty,1.2*elapsed,
            sum(t*v for t,v in zip(times,pv))/(2*(1+y/2)*dirty),
            sum(t*(t+1)*v for t,v in zip(times,pv))/(4*(1+y/2)**2*dirty))

def yield_for(d,clean):
    lo,hi=-.1,.3
    for _ in range(70):
        mid=(lo+hi)/2
        if calculate(d,mid)[0]>clean: lo=mid
        else: hi=mid
    return (lo+hi)/2

cases=[(date(2013,5,3),.02415),(date(2017,8,3),.03)]
if __name__=='__main__':
    for d,y in cases: print(d,calculate(d,y),yield_for(d,calculate(d,y)[0]))
    assert abs(calculate(*cases[0])[0]-99.867)<.001
    assert abs(calculate(*cases[1])[2]-.60)<1e-10
    assert abs(yield_for(cases[0][0],99.867)-.02415)<.00001
    try: import xlsxwriter
    except ImportError: raise SystemExit('Install xlsxwriter to generate Excel.')
    wb=xlsxwriter.Workbook('Apple_Flow_Credit.xlsx')
    s=wb.add_worksheet('Valorisation')
    s.set_column('A:A',42);s.set_column('B:C',24)
    num=wb.add_format({'num_format':'0.00000'})
    pct=wb.add_format({'num_format':'0.0000%'})
    dt=wb.add_format({'num_format':'dd/mm/yyyy'})
    s.write_row('A1',['Apple US037833AK68 | pour 100','Émission (SEC)','Scénario illustratif'])
    for i,label in enumerate(['Règlement','Échéance','Coupon annuel','Rendement annuel','Prix clean (Excel PRICE)','Coupon couru (30/360)','Prix dirty','Rendement recalculé (Excel YIELD)','Duration modifiée','Dernier coupon / début des intérêts','Prix publié par la SEC','Écart au prix publié'],1): s.write(i,0,label)
    for col,(d,y) in enumerate(cases,1):
        a='ABC'[col]; clean,dirty,accr,dur,_=calculate(d,y)
        for row,v in [(1,d),(2,date(2023,5,3)),(10,date(d.year,5,3))]:s.write_datetime(row,col,datetime.combine(v,datetime.min.time()),dt)
        s.write_number(3,col,.024,pct);s.write_number(4,col,y,pct)
        formulas=[(5,f'PRICE({a}2,{a}3,{a}4,{a}5,100,2,0)',clean,num),(6,f'DAYS360({a}11,{a}2)*100*{a}4/360',accr,num),(7,f'{a}6+{a}7',dirty,num),(8,f'YIELD({a}2,{a}3,{a}4,{a}6,100,2,0)',y,pct),(9,f'MDURATION({a}2,{a}3,{a}4,{a}5,2,0)',dur,num)]
        for row,formula,value,fmt in formulas:s.write_formula(row,col,'='+formula,fmt,value)
    s.write_number('B12',99.867,num);s.write_formula('B13','=B6-B12',num,calculate(*cases[0])[0]-99.867)
    s.write('A15','Source : Apple, final pricing term sheet (SEC), 30 avril 2013.')
    s.write_url('A16','https://www.sec.gov/Archives/edgar/data/320193/000119312513189053/d529903dfwp.htm')
    wb.close()
