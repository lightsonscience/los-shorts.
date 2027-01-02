# episode 2 voice: cut line by line, and the clock every shot runs on
import numpy as np,subprocess,json
S='/tmp/claude-0/s/337099311801/scratchpad/';SR=48000;T=1.15
def rd(f,a,b,tempo=1):
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,a)),'-to',str(b),'-i',S+'vo/'+f,'-af',f'atempo={tempo}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout;x=np.frombuffer(o,np.float32).copy()
    n=min(len(x)//2,int(.012*SR));x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x
A,B,C='e2a.mp3','e2b.mp3','e2c.mp3';AL,SE,AM,JI='e2_aldous.mp3','e2_sera.mp3','e2_amara.mp3','e2_jin.mp3'
LN=[('a1',A,0.03,3.14,.26,"In this world, the dead stay where you leave them."),('a2',A,3.68,5.75,.26,"It's the only rule I ever trusted."),('a3',A,6.36,7.50,.95,"I broke it in Harrow."),
('a4',A,8.12,9.72,.24,"Nobody talked on the way down."),('a5',A,10.40,12.28,.22,"Nobody asked me about the laugh, either."),('a6',A,12.83,15.82,.45,"They just walked a bit further away from me than they did yesterday."),('a7',A,16.35,18.12,.28,"Tariq's arm was hanging wrong."),('a8',A,18.49,23.53,.40,"My sword was still in the dragon, so Jin gave me his spare, and he didn't make a joke about it."),('a9',A,23.97,26.02,.28,"We were going down to tell them they were safe."),('a10',A,26.40,29.58,.85,"Harrow's got four hundred people, and a market on Sundays."),
('a11',A,30.02,31.34,.35,"They were all in the street."),('a12',A,31.72,34.46,.45,"Every one of them on their knees, facing the church."),('a13',A,34.88,36.02,.50,"I thought they were praying."),('a14',A,36.55,37.86,1.35,"Then Sera touched one."),
('sera1',SE,.68,4.12,.60,"Ezra. They're ash. They're all ash."),('ald1',AL,.20,2.02,.50,"They said yes an hour ago."),
('b1',B,.05,3.90,.28,"There was a man walking between them, like he was checking on his garden."),('b2',B,4.76,5.70,.28,"Ser Aldous."),('b3',B,6.36,7.68,.26,"He used to be one of us."),('b4',B,8.30,9.94,.45,"He used to cry at weddings."),
('ama1',AM,.20,3.04,.35,"Aldous. What did you do?"),('ald2',AL,2.50,5.40,.55,"I asked them. Nobody ever believes that part."),
('b5',B,10.41,11.80,.26,"That's how the Order does it."),('b6',B,12.28,13.66,.24,"They don't break the door down."),('b7',B,14.0,14.72,.36,"They knock."),('b8',B,15.23,19.56,.38,"They tell you the fire won't come if you kneel, and if you send your children up the mountain."),('b9',B,20.13,21.27,.24,"And people say yes."),('b10',B,21.67,22.42,.30,"Every time."),('b11',B,23.0,24.50,.45,"Because what else are you going to say?"),('b12',B,25.09,26.15,.30,"Harrow said yes."),('b13',B,26.58,27.75,.75,"The fire came anyway."),
('jin1',JI,.13,3.2,.55,"Captain. Some of these are breathing."),('b14',B,28.04,29.57,5.4,"Six of them weren't ash."),
('b15',B,29.88,31.56,2.5,"Tariq held the street with one arm."),('b16',B,31.78,33.07,2.6,"Jin went over the roofs."),('b17',B,33.28,34.40,.9,"I went for Aldous."),('b18',B,34.73,36.20,.40,"He didn't even lift his hands."),('b19',B,36.60,39.12,.45,"The sword went soft on his armor, like wax."),('b20',B,39.60,41.35,1.15,"So I pushed it through him with my palm."),
('b21',B,41.88,43.20,.24,"He looked down at my hand."),('b22',B,43.74,45.38,.34,"There should've been nothing left of it."),('b23',B,45.91,47.02,.45,"And he stopped smiling."),('ald3',AL,6.10,7.86,1.5,"Oh. It's you."),
('c1',C,.24,3.42,.9,"Then the bell rang, and nobody was ringing it."),('c2',C,3.98,5.78,8.6,"And the church opened its wings."),
('c3',C,6.0,7.30,.26,"It doesn't breathe fire."),('c4',C,7.37,10.38,1.9,"It breathes on you, and you kneel, and that's it."),('c5',C,10.72,12.92,.34,"Tariq got his shield up in front of all of us."),('c6',C,13.33,15.46,.34,"His daughter painted the inside of that shield."),('c7',C,15.79,18.02,1.7,"He held it till there was nothing left to hold."),
('sera2',SE,4.44,5.80,.45,"Ezra! The bell!"),('c8',C,18.30,19.38,.9,"Jin cut the rope."),('c9',C,19.55,20.52,.9,"Tariq threw me."),('c10',C,20.73,22.54,1.9,"I've never been that high in my life."),('c11',C,22.84,23.82,4.8,"So I rang it."),
('c12',C,24.21,27.06,.36,"Tariq was on his knees, trying to pick up the ash."),('c13',C,27.61,28.34,.24,"You can't, though."),('c14',C,28.81,30.10,1.0,"It goes through your fingers."),('c15',C,30.47,31.74,.30,"Then I heard it behind me."),('c16',C,32.14,33.77,.60,"Like a whole beach moving."),
('sera3',SE,6.03,8.12,.75,"Ezra. Don't turn round."),('c17',C,34.05,35.84,.45,"Four hundred dead people."),('c18',C,36.37,37.56,.30,"They'd all turned round."),('c19',C,38.03,39.65,.45,"They weren't facing the church any more."),('c20',C,40.05,41.14,1.0,"They were facing me."),('c21',C,41.85,42.66,3.4,"And they bowed.")]
t=.0;out=[];parts=[]
for id,f,a,b,g,w in LN:
    x=rd(f,a,b,T if f in(A,B,C) else 1.08 if f in(AL,AM) else 1);m=np.abs(x)>.02;r=np.sqrt((x**2)[m].mean()) if m.any() else .1;x*=.15/r;d=len(x)/SR
    out.append(dict(id=id,t=round(t,3),e=round(t+d,3),w=w,rms=round(float(r),3)));parts.append((t,x));t+=d+g
N=int((t+.2)*SR);y=np.zeros(N,np.float32)
for s,x in parts: i=int(s*SR);y[i:i+len(x)]+=x
y.tofile(S+'vo/vo2.f32');json.dump(dict(dur=round(N/SR,3),lines=out),open(S+'eng/tl2.json','w'));print('DUR',N/SR,np.abs(y).max());print(' '.join(f"{o['id']}@{o['t']:.2f}-{o['e']:.2f}" for o in out))
