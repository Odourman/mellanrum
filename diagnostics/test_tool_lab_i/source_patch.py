#!/usr/bin/env python3
"""Experimental patch against exact upstream commit; fails closed on context mismatch."""
from pathlib import Path
import sys, subprocess
root=Path(sys.argv[1])
expected="8dd560091d22f9867cd9192880aa28570ed4d6db"
assert subprocess.check_output(["git","-C",str(root),"rev-parse","HEAD"],text=True).strip()==expected
def replace(path,old,new):
    p=root/path
    s=p.read_text()
    if s.count(old)!=1: raise RuntimeError(f"unexpected context: {path}: {old!r}")
    p.write_text(s.replace(old,new,1))
replace("src/emucore/Event.hxx","    void finalizeInputWindow() {","""    // Lab-only digital snapshot semantics; no transitions carried forward.
    void latchInputWindow() {
      const std::scoped_lock lock(myMutex);
      myTransitions.clear();
      myRecording = false;
      myHasTransitions = false;
    }

    void finalizeInputWindow() {""")
replace("src/emucore/EventHandler.hxx","    void pollInput() {","    void pollInput(bool frameLatched = false) {")
replace("src/emucore/EventHandler.hxx","      myEvent.finalizeInputWindow();","      myEvent.finalizeInputWindow();\n      if(frameLatched) myEvent.latchInputWindow();")
replace("src/os/libretro/StellaLIBRETRO.hxx","myOSystem->eventHandler().pollInput();","""const char* mode = std::getenv("MELLANRUM_SOURCE_LATCHED");
             myOSystem->eventHandler().pollInput(mode && std::strcmp(mode, "1") == 0);""")
p=root/"src/os/libretro/StellaLIBRETRO.hxx"
p.write_text("#include <cstdlib>\n#include <cstring>\n"+p.read_text())
p=root/"src/emucore/M6502.cxx"
p.write_text("#include <cstdio>\n#include <cstdlib>\n#include <cstring>\n"+p.read_text())
replace("src/emucore/M6502.cxx","  const uInt8 result = mySystem->peek(address, flags);","""  const uInt8 result = mySystem->peek(address, flags);
  // Observe the returned CPU bus value, never perform a second read.
  static const bool labTrace = [] {
    const char* p = std::getenv("MELLANRUM_SOURCE_TRACE");
    return p && std::strcmp(p, "1") == 0;
  }();
  if(labTrace && (((address & 0x1280U) == 0x0280U &&
       ((address & 7U) == 0 || (address & 7U) == 2)) ||
       ((address & 0x1080U) == 0 && (address & 15U) == 12U))) {
    std::fprintf(stderr, "LABBUS\\t%llu\\t%04x\\t%02x\\t%04x\\t%02x\\t%02x\\t%02x\\t%02x\\n",
      static_cast<unsigned long long>(mySystem->cycles()),
      unsigned(address), unsigned(result), unsigned(PC),
      unsigned(A), unsigned(X), unsigned(Y), unsigned(SP));
  }""")
