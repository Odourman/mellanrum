// Controller-only Gopher2600 replay. The linked upstream emulator is unmodified.
package main
import (
 "bufio"; "fmt"; "os"; "encoding/json"
 "github.com/jetsetilly/gopher2600/cartridgeloader"
 "github.com/jetsetilly/gopher2600/debugger/govern"
 "github.com/jetsetilly/gopher2600/environment"
 "github.com/jetsetilly/gopher2600/hardware"
 "github.com/jetsetilly/gopher2600/hardware/riot/ports"
 "github.com/jetsetilly/gopher2600/hardware/riot/ports/plugging"
 "github.com/jetsetilly/gopher2600/hardware/television"
 "github.com/jetsetilly/gopher2600/hardware/television/frameinfo"
)
type sink struct { v *hardware.VCS; w *bufio.Writer; tape []byte; n int }
func (s *sink) NewFrame(f frameinfo.Current) error {
 if s.n>=len(s.tape){return nil}
 _,e:=fmt.Fprintf(s.w,"%d\t%d\t%d\t%02x\t%x\n",s.n,f.FrameNum,f.TotalScanlines,s.tape[s.n],s.v.Mem.RAM.RAM)
 s.n++
 return e
}
func must(e error){if e!=nil {panic(e)}}
func main(){
 if len(os.Args)!=4 {panic("usage: mlreplay ROM TAPE TRACE")}
 tape,e:=os.ReadFile(os.Args[2]);must(e)
 tv,e:=television.NewTelevision("NTSC");must(e)
 tv.SetFPSLimit(false)
 v,e:=hardware.NewVCS(environment.MainEmulation,tv,nil,nil);must(e)
 c,e:=cartridgeloader.NewLoaderFromFilename(os.Args[1],"F6","AUTO",nil);must(e)
 must(v.AttachCartridge(c,nil))
 o,e:=os.Create(os.Args[3]);must(e);defer o.Close()
 w:=bufio.NewWriterSize(o,1<<20);defer w.Flush()
 s:=&sink{v:v,w:w,tape:tape};tv.AddFrameTrigger(s)
 trace,e:=os.Create(os.Args[3]+".bus");must(e);defer trace.Close()
 tw:=bufio.NewWriterSize(trace,1<<20);defer tw.Flush()

 send:=func(port plugging.PortID, ev ports.Event,d ports.EventData)error{
  ok,err:=v.Input.HandleInputEvent(ports.InputEvent{Port:port,Ev:ev,D:d})
  if err!=nil{return err};if !ok{return fmt.Errorf("unhandled %s",ev)};return nil
 }
 must(send(plugging.PortPanel,ports.PanelSetPlayer0Pro,false)) // Default physical B = campaign.
 must(send(plugging.PortPanel,ports.PanelSetPlayer1Pro,os.Getenv("RIGHT_DIFFICULTY_A")=="1"))
 bank:=v.Mem.Cart.GetBank(0x1000).Number
 switches:=map[string]int{}
 addresses:=map[string]int{}
 visited:=map[int]int{}
 minSP:=255
 spInitialized:=false
 instructions:=0
 var last byte=0
 var readAt=map[uint16]int{}
 lastFrame:=-1
 must(v.Run(func()(govern.State,error){
  now:=v.Mem.Cart.GetBank(0x1000).Number
   addr:=v.CPU.LastResult.Address
   if now!=bank {
    switches[fmt.Sprintf("%d>%d",bank,now)]++
    addresses[fmt.Sprintf("%d:%04x>%d",bank,addr,now)]++
    if v.CPU.LastResult.InstructionData!=uint16(0xfff6+now)||v.CPU.LastResult.Defn==nil||v.CPU.LastResult.Defn.Operator.String()!="bit" {
     return govern.Ending,fmt.Errorf("unexpected bank switch %d:%04x>%d data=%04x def=%v",bank,addr,now,v.CPU.LastResult.InstructionData,v.CPU.LastResult.Defn)
    }
    bank=now
   }
   sp:=int(v.CPU.SP.Value())
   if sp==255{spInitialized=true}
   if spInitialized && sp<minSP{minSP=sp}
   instructions++
   visited[now]++
    if !v.Mem.LastCPUWrite && v.Mem.LastCPUAddressMapped==0x284 && readAt[addr]!=s.n+1 {
    readAt[addr]=s.n+1
    at:=tv.GetCoords()
    fmt.Fprintf(tw,"%d\t%d\t%d\t%d\t%03x\t%02x\t%04x\n",s.n,at.Frame,at.Scanline,at.Clock,0x284,v.Mem.LastCPUData,addr)
   }
   if v.Mem.LastCPUWrite {
    target:=v.Mem.LastCPUAddressMapped
    if (target>=0x15 && target<=0x1a) || target==0x01 || (target>=0x294 && target<=0x297) {
      at:=tv.GetCoords()
      fmt.Fprintf(tw,"%d\t%d\t%d\t%d\t%02x\t%02x\t%04x\n",s.n,at.Frame,at.Scanline,at.Clock,target,v.Mem.LastCPUData,addr)
    }
   }
  if s.n>=len(tape){return govern.Ending,nil}
  if v.CPU.Jammed{return govern.Ending,fmt.Errorf("CPU jam at callback %d",s.n)}
  if s.n==lastFrame{return govern.Running,nil}
  new:=tape[s.n];lastFrame=s.n
  for _,on:=range []bool{false,true} {
   for _,x:=range []struct{mask byte;event ports.Event}{{1,ports.Fire},{16,ports.Up},{32,ports.Down},{64,ports.Left},{128,ports.Right}} {
    if (new&x.mask!=0)!=on||((last^new)&x.mask)==0 {continue}
    var d ports.EventData=on
    if x.event!=ports.Fire {d=ports.DataStickFalse;if on {d=ports.DataStickTrue}}
    if err:=send(plugging.PortLeft,x.event,d);err!=nil{return govern.Ending,err}
   }
   if new&2!=last&2 && (new&2!=0)==on {if err:=send(plugging.PortPanel,ports.PanelSetPlayer0Pro,on);err!=nil{return govern.Ending,err}}
  if new&4!=last&4 && (new&4!=0)==on {if err:=send(plugging.PortPanel,ports.PanelReset,on);err!=nil{return govern.Ending,err}}
  if new&8!=last&8 && (new&8!=0)==on {if err:=send(plugging.PortPanel,ports.PanelSelect,on);err!=nil{return govern.Ending,err}}
  }
  last=new
  return govern.Running,nil
 }))
 must(json.NewEncoder(os.Stdout).Encode(map[string]any{"frames":s.n,"instructions":instructions,"minimum_SP":minSP,"maximum_stack_bytes":255-minSP,"bank_switches":switches,"gateways":addresses,"banks_at_instruction_boundary":visited}))
}
