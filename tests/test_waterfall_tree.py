from pathlib import Path
import re,unittest
from lupa.lua51 import LuaRuntime
class WaterfallTreeTests(unittest.TestCase):
 def test_frame_init_and_reanchor_use_tree_wrapper_setpoint(self):
  s=(Path(__file__).resolve().parents[1]/'ElvUI_AddOnSkins/Skins/Libs.lua').read_text('utf-8-sig');a=s.index('local function SkinWaterfall(');b=s.index('\nlocal function ',a+1);code=s[a:b];l=LuaRuntime()
  l.execute("hooks={};S=setmetatable({},{__index=function()return function()end end});function S:RawHook(t,key,f)hooks[key]=f end;function hooksecurefunc(t,key,f)hooks[t]=f end")
  for name in set(re.findall(r'(Waterfall\w+)\.prototype',code)):l.execute(name+'={prototype={}}')
  l.execute(code+'\nSkinWaterfall({})')
  l.execute("""local function frame()return setmetatable({},{__index=function()return function()end end})end
   anchors={};local tree={frame=frame(),SetPoint=function(_,...)anchors[#anchors+1]={...}end};local f={frame=frame(),titlebar=frame(),titlebar2=frame(),closebutton=frame(),treeview=tree,mainpane=frame()}
   hooks[WaterfallFrame.prototype](f);hooks.ReAnchorTree(f)
   assert(#anchors==4);for i,a in ipairs(anchors)do assert(a[2]==f.frame and a[4]==8);if i%2==1 then assert(a[1]=='TOPLEFT' and a[3]=='TOPLEFT' and a[5]==-33)else assert(a[1]=='BOTTOMLEFT' and a[3]=='BOTTOMLEFT' and a[5]==8)end end
  """)
if __name__=='__main__':unittest.main()
