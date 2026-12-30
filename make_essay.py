from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
import os
from pathlib import Path
d=Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
for k,f in [('t','fraunces/Fraunces_400Regular.ttf'),('b','dm-sans/DMSans_700Bold.ttf'),('r','inter/Inter_400Regular.ttf'),('m','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')]:
 pm.registerFont(TTFont(k,str(d/f)))
nav='#101a33';teal='#046659';muted='#485a72';line='#c7d5dd';rust='#ae3e28';cream='#faf9f3'
c=Canvas('Essay.pdf',pagesize=(612,792),invariant=1)
c.setTitle('The room that lost a dimension | Poincaré')
c.setAuthor('Yuqi Meng project • AI-assisted')
def txt(x,y,s,n=12,k='r',ink=nav,mid=False):
 w=pm.stringWidth(s,k,n)
 if mid:x-=w/2
 assert x>=20 and x+w<593,(s,x,w)
 assert all(ord(i) in pm.getFont(k).face.charWidths for i in s),[(i,k) for i in s if ord(i) not in pm.getFont(k).face.charWidths]
 c.setFillColor(HexColor(ink));c.setFont(k,n);c.drawString(x,792-y,s)
def rect(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,792-y-h,w,h,fill=1,stroke=0)
def page(num,topic,title):
 global y
 rect(0,0,612,792,cream)
 txt(48,44,'POINCARÉ    /    '+topic.upper(),10,'b',teal)
 txt(500,44,f'{num:02d}   /   09',10,'b',teal)
 rect(48,58,516,1,line);txt(47,106,title,31,'t')
 y=143
def para(s,n=11.9):
 global y
 for z in simpleSplit(s,'r',n,514):
  txt(48,y,z,n);y+=n*1.42
 y+=9
def sub(s):
 global y
 y+=4;txt(48,y,s,16,'b',teal);y+=26
def eq(s,n=17,col=rust):
 global y
 y+=8;txt(306,y,s,n,'m',col,True);y+=37
def end(tag):
 global y
 print(y);assert y<714
 rect(48,717,516,1,line)
 txt(48,739,tag,9.2,'m',teal)
 txt(48,762,'YUQI MENG     /     JSP-000007     /     EXPOSITION v1.0.0     /     AI-ASSISTED',8.6,'b',muted)
 c.showPage()
def table(xs,data):
 global y
 for j,row in enumerate(data):
  rect(48,y-16,516,.6,line)
  for x,t in zip(xs,row):txt(x,y,t,11.5,'m',teal if not j else nav)
  y+=27
 y+=8
def ball(x,y,r,u):
 c.setFillColor(HexColor('#dbe4f3'));c.circle(x,792-y,r,stroke=0,fill=1)
 c.saveState();p=c.beginPath();p.circle(x,792-y,r);c.clipPath(p,stroke=0)
 rect(x-r,y-r*u,2*r,2*r*u,'#64c4ae');c.restoreState()
 for sign in [-1,1]:rect(x-r-9,y+sign*r*u-1,2*r+18,2,rust)
page(1,'An experiment','The room that lost a dimension')
para('A surveyor measures an ordinary ball of radius one metre. The walls are far away. Every small triangle is Euclidean. Yet almost a third of the expected volume is missing. Could the measurement be right?',14)
for i,(u,z) in enumerate([(1,'100%'),(.5,'68.75%'),(.1,'14.95%')]):
 x=136+i*170;ball(x,291,63,u);txt(x,381,z,16,'b',teal,True)
y=414
para('All three pictures show vertical sections. In each, the two red lines represent the same surface. Walk up through one and you enter through the other. Rotate the green part about the vertical centre line to see the volume counted once.')
sub('The question behind the measurement')
para('The Poincaré conjecture asks whether every closed, simply connected three-dimensional manifold is homeomorphic to the 3-sphere. Grigori Perelman proved the answer is yes, building on Richard Hamilton’s Ricci flow. One obstacle was keeping three-dimensional geometry visible under magnification.')
para('We will measure a room where that visibility can fail, see how the proof protects it, and follow the argument back to topology. The room has a noncontractible loop. It is a teaching example outside the theorem’s hypotheses.')
end('Yuqi Meng    /    Read with the offline volume lab and the captioned short film.')
page(2,'The measurement','Count the nearest copy')
para('Our room is the Euclidean plane times a circle of circumference L. Label points by (x, y, z), identifying heights that differ by an integer multiple of L. The origin has copies at all heights nL. A shortest path lifts to a straight segment from a nearest copy.')
eq('distance² = x² + y² + minₙ (z − nL)²')
para('Choose heights from −L/2 to L/2. Only the boundary has ties, and that surface contributes zero volume. At height z the horizontal disk in a radius r ball has area π(r² − z²), provided the radius reaches that height. Set h = min(r, L/2).')
eq('V = ∫₋ₕʰ π(r² − z²) dz = 2π(r²h − h³/3)',16)
sub('Try the surveyor’s numbers')
para('At L = r = 1 the retained height runs from −1/2 to 1/2. Substitution gives 11π/12 cubic metres. Divide by the usual 4π/3 and the answer is 11/16. The caps contained duplicate addresses.')
sub('Does compactness fix it?')
para('Give each horizontal direction period ten metres as well. This makes a closed flat three-torus. A ball of radius one still sees neither horizontal identification, so the calculation is unchanged. Even on a closed manifold, a curvature reading alone cannot guarantee a uniform volume ratio across starting metrics.')
end('Experiment • In the lab set L/r to one, then shorten the loop by a factor of five.')
page(3,'A scale test','What does doubling measure?')
para('Use the ordinary ball as a reference. The fraction F depends only on the length ratio. Scaling both lengths by the same positive number leaves it unchanged.')
eq('u = min(1, L/(2r))          F = V/(4πr³/3) = (3u − u³)/2',15)
eq('1 − F = (1 − u)²(2 + u)/2')
para('The loss begins quadratically as u drops below one. A slight overlap can be hard to detect. A lower bound on F, on the other hand, constrains the loop. Since F is at most 3u/2, a reading F ≥ k forces L/r ≥ 4k/3 in this model.')
table([56,168,313,443],[['L/r','Kept','V(2r)/V(r)','Regime'],['4','100%','8','Both fit'],['1','68.75%','47/11','Wrapped'],['1/5','14.95%','1199/299','Thin']])
sub('Where did the dimension go?')
para('For 2r ≥ L the volume is πL(r² − L²/12). At fixed L, doubling a very large radius multiplies the leading term by four. The loop is already filled, so only the two horizontal directions keep contributing new distance.')
para('Large-scale growth looks two-dimensional. Each fixed room remains locally three-dimensional. In a different experiment hold r fixed and send L to zero across a sequence of rooms. Now F tends to zero even though every room is flat.')
end('Check • The doubling column compares radii r and 2r in the same room.')
page(4,'Ricci flow','Which room is changing?')
para('A closed manifold is compact and has no boundary. Simply connected means it is path connected and every loop can contract. The 3-sphere is the unit sphere in four-dimensional Euclidean space. A homeomorphism matches points continuously in both directions.')
para('Three-manifold smoothing theory lets us work smoothly. Choose a metric, a rule for measuring lengths, and evolve it according to Hamilton’s equation. Ricci curvature tells the metric how fast to change.')
eq('∂g/∂t = −2 Ric(g)')
sub('Two calibrations')
para('Write g₀ for the unit round metric on the 3-sphere. Its Ricci tensor is twice g₀ and stays so as a covariant tensor under constant rescaling. Thus g(t) = (1 − 4t)g₀ solves the equation until time 1/4. Its radius tends to zero.')
para('The flat torus has Ricci tensor zero. It stays still. Sliding the loop control changes the initial metric. It cannot demonstrate a singularity forming along one Ricci flow.')
sub('Zoom without changing the question')
para('At a point with large curvature norm Q, multiply the metric by Q. Lengths multiply by the square root of Q, volume by its cube, and curvature norm by 1/Q. The new curvature norm is one. The volume ratio V/r³ stays exactly where it was. Zooming alone cannot restore missing volume.')
end('Distinction • Collapse concerns a ratio at a controlled scale. Shrinking total volume need not cause it.')
page(5,'The analytical hinge','Why the missing volume matters')
para('Here is Perelman’s smooth theorem [1, §4.1] in dimension three. Fix one smooth Ricci flow on a closed manifold for times 0 ≤ t < T, with T finite. The following combination is impossible along a sequence of times tending to T.')
eq('r²/t bounded,      |Rm| ≤ 1/r² throughout each ball,',15)
eq('and      Vol B(p,r) / r³  →  0.',16)
para('Each ball uses the metric at its own time. Rm is the full curvature tensor. The centre and radius may vary. The usual lower bound is written κr³ for the volume. Our lab’s fraction includes an extra normalization by 4π/3.')
sub('How can a local test use the past?')
para('Perelman’s entropy argument compares normalized test densities across time. For a density ρ of total mass one, put ρ = (4πτ)^(−3/2) exp(−f). A density roughly uniform on volume V at τ = r² gives the following scale for f.')
eq('f ≈ log(V / r³) − (3/2) log(4π)',15)
para('A tiny ratio drives this term down. To turn the picture into a proof, localize smoothly in the ball. The curvature bound and volume comparison control the curvature and gradient costs. The resulting entropy would tend to minus infinity, whereas monotonicity and the fixed initial metric give a uniform lower bound. See [1] for the cutoff estimates and the infimum over densities.',11.6)
end('Scope • The theorem here is smooth. Crossing surgery times requires additional estimates [2,4].')
page(6,'From analysis to topology','When can we cut?')
para('Curvature can grow at just one part of the manifold. A smooth flow may stop before the rest has revealed its shape. Zoom in at high curvature and rescale time as well as space. Curvature control and noncollapse help give the injectivity radius needed for smooth compactness. Getting the necessary estimates on whole neighbourhoods is itself part of the proof.')
sub('First find the right geometry')
para('Perelman analyzes ancient solutions, models extending indefinitely into the past. His canonical neighbourhood theory controls regions of sufficiently high curvature under the relevant hypotheses. Among the models are long necks close after scaling to a round 2-sphere times an interval. A lower volume bound alone gives no such classification.')
for j in range(17):
 x=88+27*j;h=35+20*((j-8)/8)**2
 c.setStrokeColor(HexColor(rust if j==8 else teal));c.setLineWidth(2 if j==8 else 1)
 c.ellipse(x-12,792-450-h,x+12,792-450+h,fill=0,stroke=1)
txt(306,532,'Schematic neck • Each oval stands for a 2-sphere. Cut at the red one.',11,'m',muted,True)
assert y<388,y
y=566
para('Surgery cuts selected necks across such spheres, attaches controlled caps where needed and discards components of known type. Flow restarts on what remains. Perelman’s surgery theory controls the cut scales, preserves the needed estimates and permits continuation without an accumulation of surgery times on bounded intervals in the construction used here [2,4,5].')
end('Read the arrow carefully • Noncollapse helps compactness. The neck description needs more analysis.')
page(7,'Extinction','Why does the process end?')
para('The round sphere disappears quickly. A general simply connected manifold need not start round or become round everywhere before surgery. The argument needs a theorem about the whole process.')
sub('A quantity that can run out')
para('One idea in Perelman’s extinction proof [3] is to use families of contractible loops. For each loop ask for the least area needed to fill it by a disk, using an infimum. Take the largest such cost over a family and then minimize over representatives of a suitable topological class.')
para('This order matters. One small loop says little. A family that cannot be deformed away must carry the topology somewhere, even as its most expensive member changes. Curve shortening on the boundary and area variation in the interior lead to a negative term from the disk’s Euler characteristic. Scalar curvature supplies a correction.')
sub('The calculus behind a time limit')
para('For intuition consider a nonnegative differentiable quantity A obeying the following inequality, with C positive. This calculation isolates the last step.')
eq('A′ ≤ −2π + 3A / (4(t+C))',16)
eq('d[A/(t+C)^{3/4}]/dt ≤ −2π/(t+C)^{3/4}',15)
para('The right side integrates to minus infinity, impossible forever. The real argument must handle nonsmooth extrema, loop evolution and surgery. Perelman’s finite extinction theorem applies in particular to our closed simply connected case. In finite time no components remain [3,5].',11.5)
end('The endpoint • Extinction is a theorem under topological hypotheses. A flat torus survives.')
page(8,'Read the movie backwards','What did the cuts leave behind?')
para('An empty final frame alone tells us nothing about the beginning. We need the record of what was discarded and how the capped spheres were attached. Simple connectivity implies orientability, so we use the orientable case.')
sub('Undo one cut')
para('If a cut separated two components, remove one cap ball from each and join the boundary spheres. That is a connected sum. If the cut left one component, removing its two caps and joining the holes restores a handle, adding an S² × S¹ summand.')
para('The surgery and extinction results, including the classification of discarded components, give the following list for the initial manifold in this case [4,5]. It is a connected sum of spherical space forms S³/Γ and copies of S² × S¹. Here Γ is a finite group acting freely by isometries.')
sub('Now use the hypothesis one last time')
eq('π₁(M # N) ≅ π₁(M) ∗ π₁(N)')
para('The common collar retracts to a simply connected 2-sphere. Removing a ball does not change either fundamental group, so van Kampen gives this free product. Each factor injects. Indeed, killing the other factor defines a retraction.')
para('A handle contributes the integers. A spherical space form contributes Γ because its universal cover is S³. Neither a handle nor a nontrivial Γ can survive. Each remaining piece is S³. A 3-sphere minus an open coordinate ball is just a ball in the connected sum construction, so adding S³ changes nothing.')
end('Conclusion • The original manifold is homeomorphic to S³.')
page(9,'Reader’s guide','What can you verify?')
para('Open Lab.html offline and predict the first volume loss. Then test L/r = 1 and 1/5. Double the radius while keeping L fixed. The displayed ratio uses the exact formula evaluated in floating point. The JavaScript tests compare it with independent midpoint integration.')
para('Volume.lean starts from the slab polynomial after dividing by π. It checks normalization, the wrapped formula, scale invariance, the loss identity, the exact threshold, strict monotonicity on the unit interval, the loop estimate and both numerical examples. It does not formalize the integral, geometry, Ricci flow or the Poincaré theorem.')
sub('Primary texts and detailed accounts')
refs=[('1   Perelman, The entropy formula for the Ricci flow, especially §4.1 (2002)','math/0211159'),('2   Perelman, Ricci flow with surgery on three-manifolds (2003)','math/0303109'),('3   Perelman, Finite extinction time, especially the area inequality (2003)','math/0307245'),('4   Kleiner and Lott, Notes on Perelman’s papers','math/0605667'),('5   Morgan and Tian, Ricci Flow and the Poincaré Conjecture','math/0607607'),('6   MathDB #316224, original question, formalization and expositions','https://mathdb.com/p/k2656ea14b0f/poincare-conjecture')]
for label,url in refs:
 txt(48,y,label,11,'r',teal);c.linkURL(url if url.startswith('https') else 'https://arxiv.org/abs/'+url,(48,792-y-3,564,792-y+12),relative=0);y+=25
y+=8
sub('Credit and scope')
para('The proof is due to Grigori Perelman, building on Richard Hamilton. The separate Lean formalization listed at MathDB credits Ziyang Qin, Yuan Liao, Ayush Khaitan and Bennett Chow. Yuqi Meng initiated this exposition and directed publication. ChatGPT developed the text, mathematics, code, illustrations and synthetic narration. No independent review of this exposition is claimed.',11.6)
end('Exposition v1.0.0   /   All six references above are clickable.')
c.save()
