# এসএসসি সাধারণ গণিত অধ্যায় ৯ (ত্রিকোণমিতিক অনুপাত): ব্যবহারকারীর দেওয়া ১০টি সৃজনশীল প্রশ্ন (শুধু উত্তর; প্রমাণে "প্রমাণিত")
# ক (২), খ (৪), গ (৪)। নিচে সব উত্তর সংখ্যাগতভাবে যাচাই করা।
import json, os, math
from math import sin, cos, tan, radians as R, sqrt, isclose
sec=lambda x:1/cos(x); csc=lambda x:1/sin(x); cot=lambda x:1/tan(x)

# ---------- যাচাই ----------
A=math.atan(3/4); assert isclose(sin(A),3/5) and isclose(cos(A),4/5)
assert isclose((cos(A)+sin(A))/(cos(A)-sin(A)),7) and isclose((csc(A)+cot(A))/(csc(A)-cot(A)),9)
t=math.asin(21/29); assert isclose(sec(t)+tan(t),5/2) and isclose(sec(t)-tan(t),2/5) and isclose(cot(t)+csc(t),7/3)
a,b=R(60),R(30); assert isclose(sin(a)*cos(b)+cos(a)*sin(b),1) and isclose(cos(a)*cos(b)+sin(a)*sin(b),sqrt(3)/2) and isclose((tan(a)-tan(b))/(1+tan(a)*tan(b)),1/sqrt(3))
assert isclose(tan(R(60))**2,3)
for th in (0,60): assert abs(2*cos(R(th))**2-3*cos(R(th))+1)<1e-12
assert isclose(tan(R(45))+cot(R(45)),2)
assert isclose(sqrt(3+1),2) and isclose(math.degrees(math.atan(1/sqrt(3))),30) and isclose((tan(R(60))-tan(R(30)))/(1+tan(R(60))*tan(R(30))),tan(R(30)))
assert isclose(sec(R(45))+tan(R(45)),sqrt(2)+1)
for (aa,bb,th) in ((2,1,R(60)),(3,5,R(20))):
    x=aa*sec(th)+bb*tan(th); y=aa*tan(th)+bb*sec(th); assert isclose(x*x-y*y,aa*aa-bb*bb)
th=R(60); assert isclose(2*sec(th)+tan(th)+2*tan(th)+sec(th),6+3*sqrt(3))
for th in (R(30),R(50)): assert isclose(1/(1+sin(th))+1/(1-sin(th)),2*sec(th)**2) and isclose(sqrt((1-sin(th))/(1+sin(th))),sec(th)-tan(th))
assert isclose(2*sec(R(30))**2,8/3)
aa,bb=2.0,3.0; th=math.atan(aa/bb); assert isclose(sin(th),aa/sqrt(aa*aa+bb*bb)) and isclose((aa*sin(th)-bb*cos(th))/(aa*sin(th)+bb*cos(th)),(aa*aa-bb*bb)/(aa*aa+bb*bb))
assert isclose(cot(R(30)),sqrt(3)) and isclose(cos(R(60)),0.5)
for th in (R(30),R(70)):
    P=sec(th)+tan(th); assert isclose(P*(sec(th)-tan(th)),1) and isclose((P*P-1)/(P*P+1),sin(th))
assert isclose(sec(R(30))+tan(R(30)),sqrt(3))
th=R(45); assert isclose(sin(th)+cos(th),sqrt(2)) and isclose(sin(th)*cos(th),.5) and isclose(tan(th)+cot(th),2) and isclose(sin(th)**4+cos(th)**4,.5)

CQ=[  # (ex, মান, উদ্দীপক, [ক, খ, গ], উত্তর)
('9.1','সহজ',"ABC সমকোণী ত্রিভুজে ∠B = 90° এবং tanA = 3/4",
 ["sinA ও cosA এর মান নির্ণয় কর।","(cosA + sinA)/(cosA − sinA) এর মান নির্ণয় কর।","দেখাও যে, (cosecA + cotA)/(cosecA − cotA) = 9"],
 "ক) sinA = 3/5, cosA = 4/5\nখ) 7\nগ) প্রমাণিত"),
('9.1','মধ্যম',"secθ + tanθ = 5/2",
 ["secθ − tanθ এর মান নির্ণয় কর।","sinθ এর মান নির্ণয় কর।","দেখাও যে, cotθ + cosecθ = 7/3"],
 "ক) 2/5\nখ) 21/29\nগ) প্রমাণিত"),
('9.2','সহজ',"A = 60° এবং B = 30°",
 ["sinA·cosB + cosA·sinB এর মান নির্ণয় কর।","দেখাও যে, cosA·cosB + sinA·sinB = cos(A − B)","দেখাও যে, tan(A − B) = (tanA − tanB)/(1 + tanA·tanB)"],
 "ক) 1\nখ) প্রমাণিত (উভয় পক্ষ = √3/2)\nগ) প্রমাণিত (উভয় পক্ষ = 1/√3)"),
('9.2','মধ্যম',"(i) 2cos²θ − 3cosθ + 1 = 0\n(ii) tanθ + cotθ = 2   [0° ≤ θ ≤ 90°]",
 ["cosθ = 1/2 হলে tan²θ এর মান নির্ণয় কর।","(i) নং সমীকরণটি সমাধান কর।","(ii) নং সমীকরণটি সমাধান কর।"],
 "ক) 3\nখ) θ = 0° অথবা 60°\nগ) θ = 45°"),
('9.2','সহজ',"PQR সমকোণী ত্রিভুজে ∠Q = 90°, PQ = √3 একক এবং QR = 1 একক।",
 ["PR এর দৈর্ঘ্য নির্ণয় কর।","∠P ও ∠R এর মান নির্ণয় কর।","দেখাও যে, (tanR − tanP)/(1 + tanR·tanP) = tanP"],
 "ক) 2 একক\nখ) ∠P = 30°, ∠R = 60°\nগ) প্রমাণিত"),
('9.1','মধ্যম',"x = a secθ + b tanθ এবং y = a tanθ + b secθ",
 ["a = b = 1 এবং θ = 45° হলে x এর মান নির্ণয় কর।","প্রমাণ কর যে, x² − y² = a² − b²","a = 2, b = 1 এবং θ = 60° হলে x + y এর মান নির্ণয় কর।"],
 "ক) √2 + 1\nখ) প্রমাণিত\nগ) 6 + 3√3"),
('9.1','মধ্যম',"A = 1/(1 + sinθ) + 1/(1 − sinθ)",
 ["দেখাও যে, A = 2sec²θ","θ = 30° হলে A এর মান নির্ণয় কর।","প্রমাণ কর যে, √((1 − sinθ)/(1 + sinθ)) = secθ − tanθ"],
 "ক) প্রমাণিত\nখ) 8/3\nগ) প্রমাণিত"),
('সমন্বিত','মধ্যম',"cotθ = b/a",
 ["sinθ এর মান a ও b এর মাধ্যমে প্রকাশ কর।","প্রমাণ কর যে, (a sinθ − b cosθ)/(a sinθ + b cosθ) = (a² − b²)/(a² + b²)","a = 1, b = √3 হলে θ এবং cos2θ এর মান নির্ণয় কর।"],
 "ক) a/√(a² + b²)\nখ) প্রমাণিত\nগ) θ = 30°, cos2θ = 1/2"),
('সমন্বিত','মধ্যম',"P = secθ + tanθ",
 ["দেখাও যে, P(secθ − tanθ) = 1","প্রমাণ কর যে, (P² − 1)/(P² + 1) = sinθ","P = √3 হলে θ এর মান নির্ণয় কর।"],
 "ক) প্রমাণিত\nখ) প্রমাণিত\nগ) θ = 30°"),
('সমন্বিত','সহজ',"sinθ + cosθ = √2   (θ সূক্ষ্মকোণ)",
 ["sinθ·cosθ এর মান নির্ণয় কর।","tanθ + cotθ এর মান নির্ণয় কর।","θ এবং sin⁴θ + cos⁴θ এর মান নির্ণয় কর।"],
 "ক) 1/2\nখ) 2\nগ) θ = 45°, sin⁴θ + cos⁴θ = 1/2"),
]
# ======== দ্বিতীয় দফা: পাঠ্যবইয়ের ৩টি সৃজনশীল (হুবহু) + সহজ ৫টি, মধ্যম ৭টি ========
s3=sqrt(3)
# পাঠ্যবই ১ (অনুশীলনী ৯.১, ২৫)
t=math.asin(5/13); assert isclose(sec(t),13/12)
for A in (R(30),R(50)):
    x=csc(A)-cot(A); y=csc(A)+cot(A); assert isclose(x*y,1) and isclose(sec(A),(1+x*x)/(1-x*x))
A=R(30); assert isclose((csc(A)-cot(A))/(csc(A)+cot(A)),7-4*s3)
# পাঠ্যবই ২ (অনুশীলনী ৯.২, ২৫)
assert math.hypot(5,12)==13; A=math.atan2(12,5)
assert isclose(5/13+12/13,17/13) and isclose(sec(A)**2+csc(A)**2,sec(A)**2*csc(A)**2)
# পাঠ্যবই ৩ (নমুনা ৫)
assert isclose(tan(R(30)),sqrt(3**-1)) and isclose(sin(R(45))+cos(R(45)),sqrt(2)) and isclose(7*sin(R(30))**2+3*cos(R(30))**2,4)
# সহজ
assert isclose(sin(R(30))*cos(R(60))+cos(R(30))*sin(R(60)),1) and isclose(cos(R(30))**2-sin(R(30))**2,cos(R(60))) and isclose(2*tan(R(30))/(1-tan(R(30))**2),tan(R(60)))
assert isclose(sin(R(45)),cos(R(45))) and isclose((1-cot(R(60))**2)/(1+cot(R(60))**2),.5) and abs(cos(R(90)))<1e-12 and abs(4*cos(R(30))**3-3*cos(R(30)))<1e-12
A=math.atan2(6,8); assert isclose(sin(A),.6) and isclose(tan(A)**2-sin(A)**2,tan(A)**2*sin(A)**2) and isclose(1/(1+tan(A)**2)+1/(1+cot(A)**2),1)
A=R(30); assert isclose(csc(A),2) and isclose(sin(A)/csc(A)+cos(A)/sec(A),1) and isclose(csc(A)/(csc(A)-1)+csc(A)/(csc(A)+1),2*sec(A)**2)
for th in (45,60): assert abs(tan(R(th))**2-(1+s3)*tan(R(th))+s3)<1e-12
assert isclose(sin(R(60))**2+cos(R(45))**2+tan(R(45))**2,9/4)
# মধ্যম
assert isclose(tan(R(60))+sec(R(60)),2+s3)
for th in (R(20),R(50)): x=tan(th)+sec(th); assert isclose(x*x,(1+sin(th))/(1-sin(th))) and isclose((x*x-1)/(x*x+1),sin(th))
A=math.atan(sqrt(2)-1); assert isclose(cos(A)+sin(A),sqrt(2)*cos(A)) and isclose(cos(A)-sin(A),sqrt(2)*sin(A)) and isclose(cot(A)-tan(A),2)
A=R(30); assert isclose(csc(A)**2,4) and isclose(sec(A)**2,4/3) and isclose((csc(A)**2-sec(A)**2)/(csc(A)**2+sec(A)**2),.5) and isclose(1/sin(A)**2-1/tan(A)**2,1)
A=math.asin(3/5); assert isclose(csc(A)-cot(A),1/3) and isclose(csc(A)+cot(A),3) and isclose(sec(A)+tan(A),2)
A,B=R(45),R(15); assert isclose(2*cos(A+B),1) and isclose(2*sin(A-B),1) and isclose(sin(3*B),cos(3*B)) and isclose(tan(A)**2+sec(A+B)**2,5)
A=R(30); assert isclose((cos(A)-sin(A))/(cos(A)+sin(A)),(s3-1)/(s3+1)) and abs(cos(3*A)-(4*cos(A)**3-3*cos(A)))<1e-12
th=R(60); assert isclose(cos(th)**2-sin(th)**2,2-5*cos(th)) and isclose(2*.25+5*.5-3,0)
for th in (0,90): assert isclose(sin(R(th))+cos(R(th)),1)

CQ+=[
('9.1','মধ্যম',"cosecA − cotA = x এবং cosecA + cotA = y",
 ["sinθ = 5/13 হলে, secθ এর মান নির্ণয় করো।","দেখাও যে, secA = (1 + x²)/(1 − x²)","x/y = 7 − 4√3 হলে, A এর মান নির্ণয় করো।"],
 "ক) cosθ = √(1 − 25/169) = 12/13 ⇒ secθ = 13/12\n"
 "খ) xy = cosec²A − cot²A = 1 ⇒ y = 1/x। যোগ করে 2cosecA = x + 1/x ⇒ cosecA = (x² + 1)/(2x); বিয়োগ করে 2cotA = 1/x − x ⇒ cotA = (1 − x²)/(2x)। ∴ secA = cosecA/cotA = (1 + x²)/(1 − x²)\n"
 "গ) x/y = x·x = x² = 7 − 4√3। খ থেকে secA = (1 + 7 − 4√3)/(1 − 7 + 4√3) = (8 − 4√3)/(4√3 − 6) = 4(2 − √3)/(2√3(2 − √3)) = 2/√3 ⇒ cosA = √3/2 ⇒ A = 30°"),
('9.2','সহজ',"ΔABC এর ∠B = 90°, AB = 5 সে.মি., BC = 12 সে.মি.।",
 ["AC এর দৈর্ঘ্য নির্ণয় করো।","∠C = θ হলে sinθ + cosθ এর মান নির্ণয় করো।","উদ্দীপকের আলোকে দেখাও যে, sec²A + cosec²A = sec²A . cosec²A"],
 "ক) AC = √(5² + 12²) = √169 = 13 সে.মি.\n"
 "খ) sinθ = AB/AC = 5/13, cosθ = BC/AC = 12/13 ⇒ sinθ + cosθ = 17/13\n"
 "গ) sinA = 12/13, cosA = 5/13 ⇒ sec²A = 169/25, cosec²A = 169/144। বামপক্ষ = 169/25 + 169/144 = 169(144 + 25)/3600 = 169²/3600; ডানপক্ষ = (169/25)(169/144) = 169²/3600। ∴ বামপক্ষ = ডানপক্ষ। (সাধারণভাবে: sec²A + cosec²A = 1/cos²A + 1/sin²A = (sin²A + cos²A)/(sin²A·cos²A) = sec²A·cosec²A)"),
('সমন্বিত','মধ্যম',"sinθ = p, cosθ = q, tanθ = r, যেখানে θ সূক্ষ্মকোণ।",
 ["r = √((3)⁻¹) হলে, θ এর মান নির্ণয় করো।","p + q = √2 হলে, প্রমাণ করো যে, θ = 45°","7p² + 3q² = 4 হলে, দেখাও যে, tanθ = 1/√3"],
 "ক) r = 1/√3 ⇒ tanθ = tan30° ⇒ θ = 30°\n"
 "খ) (p + q)² = 2 ⇒ p² + q² + 2pq = 2 ⇒ 1 + 2pq = 2 ⇒ 2pq = 1। (p − q)² = p² + q² − 2pq = 1 − 1 = 0 ⇒ p = q ⇒ sinθ = cosθ ⇒ tanθ = 1 ⇒ θ = 45°\n"
 "গ) 7sin²θ + 3(1 − sin²θ) = 4 ⇒ 4sin²θ = 1 ⇒ sinθ = 1/2 (সূক্ষ্মকোণ) ⇒ θ = 30° ⇒ tanθ = 1/√3"),
# ---- সহজ ৫টি ----
('9.2','সহজ',"A = 30° এবং B = 60°",
 ["sinA·cosB + cosA·sinB এর মান নির্ণয় করো।","দেখাও যে, cos²A − sin²A = cosB","দেখাও যে, tan2A = 2tanA/(1 − tan²A)"],
 "ক) (1/2)(1/2) + (√3/2)(√3/2) = 1/4 + 3/4 = 1\n"
 "খ) বামপক্ষ = (√3/2)² − (1/2)² = 3/4 − 1/4 = 1/2; ডানপক্ষ = cos60° = 1/2। ∴ cos²A − sin²A = cosB\n"
 "গ) বামপক্ষ = tan60° = √3; ডানপক্ষ = 2(1/√3)/(1 − 1/3) = (2/√3)/(2/3) = 3/√3 = √3। ∴ বামপক্ষ = ডানপক্ষ"),
('9.2','সহজ',"A = 15°",
 ["দেখাও যে, sin3A = cos3A","(1 − cot²4A)/(1 + cot²4A) এর মান নির্ণয় করো।","দেখাও যে, cos6A = 4cos³2A − 3cos2A"],
 "ক) 3A = 45° ⇒ sin45° = cos45° = 1/√2 ⇒ sin3A = cos3A\n"
 "খ) 4A = 60°, cot60° = 1/√3 ⇒ cot²60° = 1/3 ⇒ (1 − 1/3)/(1 + 1/3) = (2/3)/(4/3) = 1/2\n"
 "গ) বামপক্ষ = cos90° = 0; 2A = 30° ⇒ ডানপক্ষ = 4(√3/2)³ − 3(√3/2) = 4(3√3/8) − 3√3/2 = 3√3/2 − 3√3/2 = 0। ∴ বামপক্ষ = ডানপক্ষ"),
('9.1','সহজ',"ΔABC এর ∠B = 90°, BC = 6 সে.মি. এবং AB = 8 সে.মি.।",
 ["sinA এর মান নির্ণয় করো।","দেখাও যে, tan²A − sin²A = tan²A·sin²A","প্রমাণ করো যে, 1/(1 + tan²A) + 1/(1 + cot²A) = 1"],
 "ক) AC = √(36 + 64) = 10 সে.মি. ⇒ sinA = BC/AC = 6/10 = 3/5\n"
 "খ) tan²A − sin²A = sin²A/cos²A − sin²A = sin²A(1 − cos²A)/cos²A = sin²A·sin²A/cos²A = tan²A·sin²A। (যাচাই: tanA = 3/4 ⇒ 9/16 − 9/25 = 81/400 = (9/16)(9/25))\n"
 "গ) 1/(1 + tan²A) + 1/(1 + cot²A) = 1/sec²A + 1/cosec²A = cos²A + sin²A = 1"),
('9.1','সহজ',"cosecA = 2, যেখানে A সূক্ষ্মকোণ।",
 ["sinA এবং A এর মান নির্ণয় করো।","প্রমাণ করো যে, sinA/cosecA + cosA/secA = 1","প্রমাণ করো যে, cosecA/(cosecA − 1) + cosecA/(cosecA + 1) = 2sec²A এবং উদ্দীপকের মান দিয়ে যাচাই করো।"],
 "ক) sinA = 1/cosecA = 1/2 ⇒ A = 30°\n"
 "খ) sinA/cosecA + cosA/secA = sinA·sinA + cosA·cosA = sin²A + cos²A = 1\n"
 "গ) বামপক্ষ = cosecA{(cosecA + 1) + (cosecA − 1)}/(cosec²A − 1) = 2cosec²A/cot²A = 2(1/sin²A)(sin²A/cos²A) = 2/cos²A = 2sec²A। যাচাই: cosecA = 2 ⇒ বামপক্ষ = 2/1 + 2/3 = 8/3; sec²30° = 4/3 ⇒ 2sec²A = 8/3"),
('9.2','সহজ',"tan²θ − (1 + √3)tanθ + √3 = 0, যেখানে 0° < θ < 90°",
 ["সমীকরণটির বামপক্ষকে উৎপাদকে বিশ্লেষণ করো।","সমীকরণটি সমাধান করো।","সমাধানগুলো α ও β (α < β) হলে দেখাও যে, sin²β + cos²α + tan²α = 9/4"],
 "ক) tan²θ − tanθ − √3tanθ + √3 = tanθ(tanθ − 1) − √3(tanθ − 1) = (tanθ − 1)(tanθ − √3)\n"
 "খ) tanθ = 1 ⇒ θ = 45° অথবা tanθ = √3 ⇒ θ = 60°। নির্ণেয় সমাধান θ = 45°, 60°\n"
 "গ) α = 45°, β = 60° ⇒ sin²60° + cos²45° + tan²45° = 3/4 + 1/2 + 1 = 9/4"),
# ---- মধ্যম ৭টি ----
('9.1','মধ্যম',"x = tanθ + secθ",
 ["θ = 60° হলে x এর মান নির্ণয় করো।","প্রমাণ করো যে, x² = (1 + sinθ)/(1 − sinθ)","দেখাও যে, (x² − 1)/(x² + 1) = sinθ"],
 "ক) x = tan60° + sec60° = √3 + 2\n"
 "খ) x² = (sinθ/cosθ + 1/cosθ)² = (1 + sinθ)²/cos²θ = (1 + sinθ)²/(1 − sin²θ) = (1 + sinθ)²/{(1 + sinθ)(1 − sinθ)} = (1 + sinθ)/(1 − sinθ)\n"
 "গ) খ থেকে x² − 1 = 2sinθ/(1 − sinθ) এবং x² + 1 = 2/(1 − sinθ) ⇒ (x² − 1)/(x² + 1) = 2sinθ/2 = sinθ"),
('9.1','মধ্যম',"cosA + sinA = √2 cosA, যেখানে A সূক্ষ্মকোণ।",
 ["দেখাও যে, tanA = √2 − 1","প্রমাণ করো যে, cosA − sinA = √2 sinA","দেখাও যে, cotA − tanA = 2"],
 "ক) cosA দিয়ে ভাগ করে 1 + tanA = √2 ⇒ tanA = √2 − 1\n"
 "খ) sinA = (√2 − 1)cosA ⇒ (√2 + 1)sinA = (√2 + 1)(√2 − 1)cosA = cosA ⇒ cosA = √2 sinA + sinA ⇒ cosA − sinA = √2 sinA\n"
 "গ) cotA = 1/(√2 − 1) = √2 + 1 ⇒ cotA − tanA = (√2 + 1) − (√2 − 1) = 2"),
('9.1','মধ্যম',"tanA = 1/√3, যেখানে A সূক্ষ্মকোণ।",
 ["cosec²A ও sec²A এর মান নির্ণয় করো।","(cosec²A − sec²A)/(cosec²A + sec²A) এর মান নির্ণয় করো।","প্রমাণ করো যে, 1/sin²A − 1/tan²A = 1 এবং উদ্দীপকের মান দিয়ে যাচাই করো।"],
 "ক) A = 30° ⇒ cosec²A = 2² = 4, sec²A = (2/√3)² = 4/3\n"
 "খ) (4 − 4/3)/(4 + 4/3) = (8/3)/(16/3) = 1/2\n"
 "গ) 1/sin²A − cos²A/sin²A = (1 − cos²A)/sin²A = sin²A/sin²A = 1। যাচাই: 1/sin²30° − 1/tan²30° = 4 − 3 = 1"),
('9.1','মধ্যম',"cosecA − cotA = 1/3, যেখানে A সূক্ষ্মকোণ।",
 ["cosecA + cotA এর মান নির্ণয় করো।","sinA ও cosA এর মান নির্ণয় করো।","secA + tanA এর মান নির্ণয় করো এবং দেখাও যে, (secA + tanA)(secA − tanA) = 1"],
 "ক) (cosecA + cotA)(cosecA − cotA) = cosec²A − cot²A = 1 ⇒ cosecA + cotA = 3\n"
 "খ) যোগ করে 2cosecA = 10/3 ⇒ cosecA = 5/3 ⇒ sinA = 3/5; বিয়োগ করে 2cotA = 8/3 ⇒ cotA = 4/3 ⇒ cosA = cotA·sinA = 4/5\n"
 "গ) secA = 5/4, tanA = 3/4 ⇒ secA + tanA = 2; secA − tanA = 1/2 ⇒ গুণফল = 2 × 1/2 = 1 (sec²A − tan²A = 1)"),
('9.2','মধ্যম',"2cos(A + B) = 1 = 2sin(A − B), যেখানে A ও B সূক্ষ্মকোণ।",
 ["A + B এবং A − B এর মান নির্ণয় করো।","দেখাও যে, A = 45° এবং B = 15°","দেখাও যে, sin3B = cos3B এবং tan²A + sec²(A + B) = 5"],
 "ক) cos(A + B) = 1/2 ⇒ A + B = 60°; sin(A − B) = 1/2 ⇒ A − B = 30°\n"
 "খ) যোগ করে 2A = 90° ⇒ A = 45°; বিয়োগ করে 2B = 30° ⇒ B = 15°\n"
 "গ) 3B = 45° ⇒ sin45° = cos45° = 1/√2। tan²45° + sec²60° = 1 + 4 = 5"),
('9.2','মধ্যম',"(cosA − sinA)/(cosA + sinA) = (√3 − 1)/(√3 + 1), যেখানে A সূক্ষ্মকোণ।",
 ["দেখাও যে, বামপক্ষ = (1 − tanA)/(1 + tanA)","সমীকরণটি সমাধান করো।","প্রাপ্ত A এর জন্য দেখাও যে, cos3A = 4cos³A − 3cosA"],
 "ক) লব ও হরকে cosA দিয়ে ভাগ করে (1 − tanA)/(1 + tanA)\n"
 "খ) (1 − tanA)(√3 + 1) = (1 + tanA)(√3 − 1) ⇒ √3 + 1 − √3tanA − tanA = √3 − 1 + √3tanA − tanA ⇒ 2 = 2√3tanA ⇒ tanA = 1/√3 ⇒ A = 30°\n"
 "গ) বামপক্ষ = cos90° = 0; ডানপক্ষ = 4(√3/2)³ − 3(√3/2) = 3√3/2 − 3√3/2 = 0। ∴ বামপক্ষ = ডানপক্ষ"),
('9.2','মধ্যম',"cos²θ − sin²θ = 2 − 5cosθ, যেখানে θ সূক্ষ্মকোণ।",
 ["সমীকরণটিকে cosθ এর দ্বিঘাত সমীকরণে প্রকাশ করো।","সমীকরণটি সমাধান করো।","সমাধান করো: sinθ + cosθ = 1, যখন 0° ≤ θ ≤ 90°"],
 "ক) cos²θ − (1 − cos²θ) = 2 − 5cosθ ⇒ 2cos²θ + 5cosθ − 3 = 0\n"
 "খ) (2cosθ − 1)(cosθ + 3) = 0 ⇒ cosθ = 1/2 (cosθ = −3 অসম্ভব) ⇒ θ = 60°\n"
 "গ) বর্গ করে sin²θ + cos²θ + 2sinθcosθ = 1 ⇒ 2sinθcosθ = 0 ⇒ sinθ = 0 অথবা cosθ = 0 ⇒ θ = 0° অথবা 90°। উভয় মান মূল সমীকরণ সিদ্ধ করে (0 + 1 = 1, 1 + 0 = 1)। নির্ণেয় সমাধান θ = 0°, 90°"),
]
items=[]
for i,(ex,lv,st,p_,a_) in enumerate(CQ):
    assert len(p_)==3 and a_.count('ক)')==1 and a_.count('খ)')==1 and a_.count('গ)')==1, i
    assert not any(ch in st+''.join(p_)+a_ for ch in '০১২৩৪৫৬৭৮৯'), i   # সংখ্যা ইংরেজি
    items.append({'n':f'b{i+1}','ex':ex,'stem':st,'p':p_,'a':a_,'lv':lv})
assert len(items)==25
json.dump(items,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'cq_c10_9.json'),'w'),ensure_ascii=False,indent=1); print('cq_c10_9',len(items))
