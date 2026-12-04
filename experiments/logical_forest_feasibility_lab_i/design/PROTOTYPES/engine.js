/* Independent occupancy-based JavaScript implementation. No Atari emulation. */
const DXY=[[1,0],[0,1],[-1,0],[0,-1]];
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const isWin=(r,s)=>s[0]===8&&s[1]===r.ey;
const initialPlan=r=>Array(r.pairs.length).fill(0);
const launch=(r,p)=>[4,r.ty,r.heading,0,p.slice()];
const baseTree=(r,x,y)=>x<1||x>8||y<1||y>6||!!(r.rows[y]&(1<<Math.min(x,9-x)));
function pairIndex(r,x,y){return r.pairs.findIndex(([l,t])=>t===y&&(x===l||x===9-l));}
function occupancy(r,p){let a=Array.from({length:8},(_,y)=>Array.from({length:10},(_,x)=>baseTree(r,x,y)));r.pairs.forEach(([l,y],i)=>{if(p[i]!==0)a[y][p[i]===1?l:9-l]=false;});return a;}
function editPlan(r,p,x,y,protectedCells=[],locked=[]){const i=pairIndex(r,x,y);if(i<0||locked.includes(i))return null;const b=occupancy(r,p);if(!b[y][x])return null;const mx=9-x;const side=mx<5?1:2;const q=p.slice();if(b[y][mx])q[i]=side;else{if(protectedCells.some(c=>eq(c,[mx,y])))return null;q[i]=0;}return q;}
function advance(r,s){let [x,y,d,flags,p]=s;const old=[x,y],b=occupancy(r,p);const order=[0,(flags&1)?3:1,(flags&1)?1:3,2];for(const off of order){const q=(d+off)%4,[dx,dy]=DXY[q],nx=x+dx,ny=y+dy;if(nx>=1&&nx<=8&&ny>=1&&ny<=6&&!b[ny][nx]){x=nx;y=ny;d=q;break;}}
 if(isWin(r,[x,y]))return [x,y,d,flags,p.slice()];
 if(r.presence_row===y&&old[1]!==y)flags|=1;
 let v=p.slice(),e=r.echo;if(e){if(!(flags&2)&&e.row===y&&old[1]!==y)flags|=4;if(flags&4){const [l,ry]=r.pairs[e.pair],g=[v[e.pair]===1?l:9-l,ry];if(v[e.pair]===0||(!eq(old,g)&&!eq([x,y],g))){v[e.pair]=0;flags=(flags|2)&~4;}}}return [x,y,d,flags,v];}
function simulate(r,p){let s=launch(r,p),history=[s],seen=new Set();while(!isWin(r,s)&&!seen.has(JSON.stringify(s))){seen.add(JSON.stringify(s));s=advance(r,s);history.push(s);}return {won:isWin(r,s),history};}
function deadHybrid(r,p,dead){const indices=r.hybrid||[];if(!indices.length)return false;const k=indices.map(i=>p[i]).join(',');return (dead||[]).some(a=>a.join(',')===k);}
if(typeof module!=='undefined')module.exports={launch,initialPlan,baseTree,pairIndex,occupancy,editPlan,advance,simulate,isWin,deadHybrid,DXY};
