function run_revision
% Reproduce Eq. (7), the scenario audit and all parameter sweeps.
% Columns of p: fp, u2, Eu, Cp2, Cu, fu, u1, fb2.
out = fullfile(fileparts(mfilename('fullpath')),'..','Data');
if ~exist(out,'dir'), mkdir(out); end
X=[.3 .5 .4; .1 .3 .2; .5 .5 .5; .7 .7 .6];
base=[30 .4 200 80 5 20 .6 100];
S=repmat(base,12,1);
S(:,1:3)=[30 .4 200;80 .7 200;400 .3 200;120 .9 200;120 .4 200;30 .9 200;
30 .4 900;120 .4 900;30 .5 900;120 .5 900;120 .2 900;30 .4 200];
S(12,7)=.7;
ids={'I','IIa','IIb','III','P','V','H','HP','HV','HPV','L','Q'};
cols={'setID','startID','fp','u2','Eu','Cp2','Cu','fu','u1','fb2','a','b','g','code','tailRange','endSpeed'};
checks=[]; results=[]; series=[]; late=[]; samples=[];
for i=1:size(S,1)
    for j=1:4
        [row,t,x]=solveone(i,j,S(i,:),X(j,:),100,1e-8);
        results=[results;row]; %#ok<AGROW>
        samples=[samples;repmat([i j 100],numel(t),1),t,x]; %#ok<AGROW>
        if j==1 || i==8
            if j==1, series=[series; i*ones(size(t)),t,x]; end %#ok<AGROW>
            [r,tt,xx]=solveone(i,j,S(i,:),X(j,:),200,1e-10);
            samples=[samples;repmat([i j 200],numel(tt),1),tt,xx]; %#ok<AGROW>
            if i==8
                late=[late; summary(j,100,t,x);summary(j,200,tt,xx)]; %#ok<AGROW>
            end
            checks=[checks;r]; %#ok<AGROW>
            fprintf('%s: %.9f %.9f %.9f code %d / %d\n',ids{i},row(11:14),r(14));
        end
    end
end
savecsv(out,'trajectories',samples,{'setID','startID','horizon','t','a','b','g'});
savecsv(out,'HP_ranges',late,{'startID','horizon','minB','maxB','minG','maxG'});
savecsv(out,'scenarios',results,cols);
savecsv(out,'long',checks,cols);
savecsv(out,'paths',series,{'setID','t','a','b','g'});
% Two policy maps, a joint payoff sweep, and reporting incentives.
for k=1:4
    if k<=2
        [a,b]=ndgrid(0:10:140,0:.1:1);
        P=repmat(S(1,:),numel(a),1);
        P(:,1:3)=[a(:),b(:),repmat(200+700*(k-1),numel(a),1)];
    elseif k==3
        [a,b]=ndgrid(200:100:1000,40:20:140);
        P=repmat([100 .4 base(3:end)],numel(a),1);
        P(:,3:4)=[a(:),b(:)];
    else
        [a,b]=ndgrid([0 5 10 15 20 25],[10 20 30]);
        P=repmat(S(7,:),numel(a),1); P(:,5:6)=[a(:),b(:)];
    end
    rows=zeros(size(P,1)*4,numel(cols));
    for i=1:size(P,1)
        for j=1:4
            rows(4*(i-1)+j,:)=solveone(k,j,P(i,:),X(j,:),100,1e-8);
        end
    end
    savecsv(out,sprintf('grid%d',k),rows,cols);
    fprintf('Grid %d: %d runs, %d unassigned\n',k,size(rows,1),sum(rows(:,14)==0));
end
end

function savecsv(out,name,x,cols)
writetable(array2table(x,'VariableNames',cols),fullfile(out,[name '.csv']));
end

function [row,t,x]=solveone(i,j,p,x0,T,tol)
% Integrate logits so that small shares can recover after a long transient.
tt=unique([0:.0005:.1,.102:.002:1,1.05:.05:2,linspace(.9*T,T,201)]);
opts=odeset('RelTol',tol,'AbsTol',tol/100);
if i==8 && p(3)==900 && p(1)==120 && p(2)==.4
    tt=unique([tt,linspace(T-10,T,20001)]);
end
[t,z]=ode45(@(~,z) gaps(sig(z),p),tt,log(x0./(1-x0)),opts);
assert(t(end)==T && all(isfinite(z(:))));
x=sig(z);
[ok,ix]=ismember(linspace(.9*T,T,201),t);
assert(all(ok)); tail=x(ix,:);
v=x(end,:)';
c=round(v);
lambda=(1-2*c).*gaps(c,p);
speed=norm(v.*(1-v).*gaps(v,p),inf);
code=0;
if max(abs(tail-c'),[],'all')<1e-6 && speed<1e-6 && all(lambda < -1e-9)
    code=1+[4 2 1]*c;
end
row=[i j p v' code max(max(tail)-min(tail)) speed];
end

function y=summary(j,T,t,x)
v=x(t>=T-10,2:3);
y=[j T min(v(:,1)) max(v(:,1)) min(v(:,2)) max(v(:,2))];
end

function x=sig(z)
e=exp(-abs(z)); x=e./(1+e); k=z>=0; x(k)=1./(1+e(k));
end

function d=gaps(x,p)
a=x(1); b=x(2); g=x(3);
u=p(2); A=(1-p(7))*p(3);
d=[p(1)-p(4)+30*g*(1-b);
   80+60+25*g+50*(g+a*u*(1-g))+a*u*p(8)-(1-a*u)*A;
   (1-a*u)*(1-b)*p(6)-p(5)];
end
