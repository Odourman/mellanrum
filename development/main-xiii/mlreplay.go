// Controller-only Gopher2600 replay. The linked upstream emulator is unmodified.
package main
import (
 "bufio"; "fmt"; "os"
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
 send:=func(port plugging.PortID, ev ports.Event,d ports.EventData)error{
  ok,err:=v.Input.HandleInputEvent(ports.InputEvent{Port:port,Ev:ev,D:d})
  if err!=nil{return err};if !ok{return fmt.Errorf("unhandled %s",ev)};return nil
 }
 must(send(plugging.PortPanel,ports.PanelSetPlayer0Pro,false)) // Default physical B = campaign.
 var last byte=0
 lastFrame:=-1
 must(v.Run(func()(govern.State,error){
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
  }
  last=new
  return govern.Running,nil
 }))
 fmt.Printf("captured=%d\n",s.n)
}
