"""Host test for the actual STM32 SPIEx transport. Run with python3."""
from pathlib import Path
import tempfile
import subprocess

src = Path(__file__).resolve().parents[1] / "src"
with tempfile.TemporaryDirectory() as d:
    root = Path(d)
    (root / "targets.h").write_text("""
#pragma once
#include <stdint.h>
#define PLATFORM_STM32
#define ICACHE_RAM_ATTR
#define PA4 4
#define PA8 8
#ifdef DUAL
#include "target/Ewing_Dual_LR1121_RX.h"
#else
#define GPIO_PIN_NSS PA4
#endif
""")
    (root / "SPI.h").write_text("""
#include <cassert>
#include <vector>
constexpr int HIGH=1, LOW=0;
static int selected=-1, mask=0;
static std::vector<int> logBytes;
static inline int __get_PRIMASK(){return mask;}
static inline void __disable_irq(){mask=1;}
static inline void __set_PRIMASK(int v){mask=v;}
static void digitalWrite(int p,int level){
    if(level==LOW){assert(selected==-1); selected=p;}
    else {assert(selected==p); selected=-1;}
}
struct SPIClass {
    uint8_t transfer(uint8_t v){
        assert(selected==4 || selected==8);
#ifdef DUAL
        assert(mask==1);
#endif
        logBytes.push_back(1000*selected+v);
        return selected;
    }
    void transfer(uint8_t* b, uint32_t n){while(n--){*b=transfer(*b); ++b;}}
};
""")
    (root / "test.cpp").write_text("""
#include "SPIEx.cpp"
int main(){
    uint8_t b[]={1,2};
    SPIEx.write(3,b,2);
#ifdef DUAL
    assert((logBytes==std::vector<int>{4001,4002,8001,8002}));
    assert(b[0]==1 && b[1]==2 && mask==0);
    logBytes.clear();
    SPIEx.read(3,b,2);
    SPIEx.write(0,b,2);
    assert(logBytes.empty());
    mask=1;
    SPIEx.read(2,b,2);
    assert(b[0]==8 && b[1]==8 && mask==1);
    SPIEx.read(1,b,2);
    assert(b[0]==4 && b[1]==4);
    logBytes.clear();
    SPIEx.write(2,b,1);
    SPIEx.write(1,b,1);
    assert((logBytes==std::vector<int>{8004,4004}));
#else
    assert((logBytes==std::vector<int>{4001,4002}));
    assert(b[0]==4 && b[1]==4);
#endif
    assert(selected==-1);
}
""")
    for flags in ([], ["-DDUAL"]):
        subprocess.run(["g++", "-std=c++11", *flags, "-I", d, "-I", src/"include",
                        "-I", src/"lib/SPIEx", root/"test.cpp", "-o", root/"test"], check=True)
        subprocess.run([root/"test"], check=True)
        print("dual" if flags else "legacy", "SPI passed")
