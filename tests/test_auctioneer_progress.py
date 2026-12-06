from pathlib import Path
import unittest
from lupa.lua51 import LuaRuntime
class AuctioneerProgressTests(unittest.TestCase):
 def test_api_progress_bars_skin_existing_and_later_bars_once(self):
  s=(Path(__file__).resolve().parents[1]/'ElvUI_AddOnSkins/Skins/Addons/auctioneerSuite.lua').read_text('utf-8-sig');a=s.index('\tlocal '+('api = AucAdvanced.API'if '\tlocal api = AucAdvanced.API'in s else'Scan = AucAdvanced.Scan'));b=s.index('\n\tif AucAdvanced.Buy',a);l=LuaRuntime()
  l.execute("""AucAdvanced={API={ProgressBars=function()end}};E={media={normTex='profile-texture'}};registered={};function E:RegisterStatusBar(b)registered[#registered+1]=b end
   function hooksecurefunc(t,k,f)assert(type(t[k])=='function');callback=f end
   function bar()return {SetTemplate=function(s,v)assert(v=='Transparent');s.styles=(s.styles or 0)+1 end,SetStatusBarTexture=function(s,v)s.texture=v end}end
   one=bar();two=bar();AucAdvanced.API.GenericProgressBar1=one;AucAdvanced.API.GenericProgressBar2=two
  """)
  l.execute(s[a:b]);l.execute("assert(callback);callback();assert(#registered==2 and registered[1]==one and registered[2]==two and one.styles==1 and two.styles==1 and one.texture=='profile-texture');three=bar();AucAdvanced.API.GenericProgressBar3=three;callback();callback();assert(#registered==3 and registered[3]==three and one.styles==1 and two.styles==1 and three.styles==1)")
 def test_optional_api_absent_does_not_install_a_broken_hook(self):
  s=(Path(__file__).resolve().parents[1]/'ElvUI_AddOnSkins/Skins/Addons/auctioneerSuite.lua').read_text('utf-8-sig');a=s.index('\tlocal '+('api = AucAdvanced.API'if '\tlocal api = AucAdvanced.API'in s else'Scan = AucAdvanced.Scan'));b=s.index('\n\tif AucAdvanced.Buy',a);l=LuaRuntime();l.execute('AucAdvanced={};function hooksecurefunc()error("unexpected hook")end');l.execute(s[a:b])
if __name__=='__main__':unittest.main()
