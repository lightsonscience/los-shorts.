from e1 import ed
ed('ep2_shots.js',[("split(t,u+2);PL[0].position.set(.8,5.2,SZ+2.2);PL[0].intensity=90;","split(t,u+2);shF(1.5,1.0+.03*Math.sin(t*33),3.1+.05*Math.sin(t*37),.04,0,.03);ta.reach={L:[.9,2.9+.05*Math.sin(t*31),2.5,1]};PL[0].position.set(-1.6,5.4,SZ+.6);PL[0].intensity=46;"),
("look([L(-3.0,-2.2,k),L(4.6,4.9,k),SZ+L(5.2,3.3,k)],[L(.2,.35,k),L(3.3,3.5,k),SZ-2.0],L(44,37,k),.05,{ap:.006,sh:.10}","look([L(-3.6,-2.6,k),L(4.4,4.0,k),SZ+L(3.6,2.2,k)],[L(-1.5,-1.6,k),L(3.3,3.0,k),SZ-3.4],L(50,42,k),.05,{ap:.002,sh:.08,raw:1}"),
("look([L(6.4,4.6,k),L(2.6,3.4,k),SZ+L(-.4,2.6,k)],[L(-.2,0,k),L(3.2,3.9,k),SZ-L(1.2,.4,k)]","look([L(-7.5,-5.0,k),L(2.0,3.1,k),SZ-L(7.0,5.8,k)],[L(-.2,0,k),L(3.0,3.9,k),SZ-L(1.2,.6,k)]"),
("[x-L(1,6,q),y+L(2.4,-10,q),z-L(1,14,q)]","[x-L(1,6,q),y+L(2.4,-4,q),z-L(1,14,q)]"),
("gaze:b.clone(),jaw:1.3","gaze:b.clone(),wheel:L(1,.5,E(u,0,.9)),jaw:1.3"),
("wheel:1-E(a,1.4,2.6),glow","wheel:.5*(1-E(a,0,.16)),glow"),("spin(A,c,V(0,.4,1),3);chips(A,c,V(0,.3,.8),3.5)","spin(A,c,V(0,.4,1),3);spin2(A,c.clone().add(V(0,14,-6)),V(0,.6,.6),3.2);ashD(A,c.clone().add(V(0,12,-6)),V(0,.5,.7),5);chips(A,c,V(0,.3,.8),3.5)"),
("look([L(8,20,k),L(12,5,k),L(18,34,k)]","look([L(8,16,k),L(12,10,k),L(18,36,k)]")])
