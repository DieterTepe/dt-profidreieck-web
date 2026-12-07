import sys
sys.argv=["build.py","__nichts__"]
exec(open("build.py",encoding="utf-8").read())
PT_CTA="Teste grátis – sem cadastro"
pt=[
("pin-dreieck-pt",["CALCULAR","TRIÂNGULO"],["com 3 lados – ângulos, área e altura"],C+"dreieck_pt_erg.png",(0,0,1356,1080),["Área 14,70 mm²  ·  α = 78,46°"],PT_CTA,"DT-ProfiDreieck · memória de cálculo"),
("pin-schraube-pt",["CÁLCULO DE","PARAFUSOS"],["conforme VDI 2230 – M12 10.9"],C+"schraube_pt_res.png",(0,0,1320,896),["Torque de aperto 103,4 N·m"],PT_CTA,"DT-ProfiSchraube · memória de cálculo"),
("pin-passung-pt",["CALCULADORA","DE AJUSTES"],["ISO 286 – H7/g6"],C+"passung_pt_erg.png",(0,0,1290,1060),["25 H7/g6: folga 7 … 41 µm"],PT_CTA,"DT-ProfiPassung · memória de cálculo"),
("pin-schweissnaht-pt",["CÁLCULO","DE SOLDA"],["solda de filete – EN 1993-1-8"],C+"schweiss_pt_erg.png",(0,0,1358,686),["σ_v = 196,3 ≤ 360 N/mm²"],PT_CTA,"DT-ProfiSchweissnaht · memória de cálculo"),
]
for p in pt: pin(*p)
