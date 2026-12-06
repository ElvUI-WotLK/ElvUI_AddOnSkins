from pathlib import Path
import re,unittest
from lupa.lua51 import LuaRuntime
class WaterfallTreeTests(unittest.TestCase):
 def test_frame_init_and_reanchor_use_tree_and_pane_wrapper_setpoint(self):
  s=(Path(__file__).resolve().parents[1]/'ElvUI_AddOnSkins/Skins/Libs.lua').read_text('utf-8-sig');a=s.index('local function SkinWaterfall(');b=s.index('\nlocal function ',a+1);code=s[a:b];l=LuaRuntime()
  l.execute("hooks={};S=setmetatable({},{__index=function()return function()end end});function S:RawHook(t,key,f)hooks[key]=f end;function hooksecurefunc(t,key,f)hooks[t]=f end")
  for name in set(re.findall(r'(Waterfall\w+)\.prototype',code)):l.execute(name+'={prototype={}}')
  l.execute(code+'\nSkinWaterfall({})')
  l.execute("""local function frame()return setmetatable({},{__index=function()return function()end end})end
   anchors={}
   local function wrapper(kind)return {frame=frame(),SetPoint=function(self,...)anchors[#anchors+1]={kind,...}end}end
   local f={frame=frame(),titlebar=frame(),titlebar2=frame(),closebutton=frame(),treeview=wrapper('tree'),mainpane=wrapper('pane')}
   hooks[WaterfallFrame.prototype](f);hooks.ReAnchorTree(f)
   local expected={
    {'tree','TOPLEFT',f.frame,'TOPLEFT',8,-33},
    {'tree','BOTTOMLEFT',f.frame,'BOTTOMLEFT',8,8},
    {'pane','TOPLEFT',f.treeview.frame,'TOPRIGHT',3,0},
    {'pane','BOTTOMRIGHT',f.frame,'BOTTOMRIGHT',-8,8},
    {'tree','TOPLEFT',f.frame,'TOPLEFT',8,-33},
    {'tree','BOTTOMLEFT',f.frame,'BOTTOMLEFT',8,8}}
   assert(#anchors==6);for i,e in ipairs(expected)do for j=1,6 do assert(anchors[i][j]==e[j])end end
  """)
if __name__=='__main__':unittest.main()
