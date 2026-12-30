import hashlib,json,pathlib,sys,tempfile,unittest,zipfile,shutil
ROOT=pathlib.Path(__file__).resolve().parents[1]
SKILL=ROOT/"skills"/"share-skills"
sys.path.insert(0,str(SKILL/"scripts"))
import build_share_bundle as b
import discover_skills as d
MAIN="---\nname: test-skill\ndescription: Useful test skill.\n---\n\n"
class ShareSkillsTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.base=pathlib.Path(self.tmp.name)
    def tearDown(self):self.tmp.cleanup()
    def stage(self, files=None, reviewed=True):
        r=self.base/"stage"; r.mkdir()
        files=files or {"skills/test-skill/SKILL.md":MAIN+"Useful content."}
        records=[]
        for n,s in files.items():
            p=r/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding="utf-8");records.append({"path":n,"license":"Original test example"})
        m={"topic":"Share useful skills","recipient":"Codex and Dot","constraints":["No automatic posting"],"dependencies":[{"name":"Native tool","status":"conditional","source":"Official host docs","fallback":"Manual method"}],"files":records,"reviewed_for_sharing":reviewed}
        (r/"manifest.json").write_text(json.dumps(m),encoding="utf-8")
        return r
    def edit(self,stage,fn):
        p=stage/"manifest.json";m=json.loads(p.read_text());fn(m);p.write_text(json.dumps(m))
    def test_build_and_hash(self):
        s=self.stage({"skills/test-skill/SKILL.md":MAIN+"[Guide](references/guide.md)","skills/test-skill/references/guide.md":"Standalone notes."})
        out=self.base/"out";r=b.build(s,out);self.assertTrue(r["archive_verified"]);self.assertEqual(r["recipient_installation"],"not performed")
        manifest=json.loads((out/"SHA256SUMS.json").read_text())
        with zipfile.ZipFile(out/"portable-skills.zip") as z:self.assertTrue(all(hashlib.sha256(z.read(n)).hexdigest()==h for n,h in manifest.items()))
        prompt=(out/"PASTE-INTO-RECIPIENT.md").read_text();self.assertIn("No automatic posting",prompt);self.assertIn("fresh session",prompt);self.assertIn("Standalone notes.",prompt)
    def test_update_handoff(self):
        s=self.stage(); out=self.base/"out"; b.build(s,out)
        p=(out/"PASTE-INTO-RECIPIENT.md").read_text()
        for phrase in ("prior verified import receipt","Skip identical","preserve local edits","merge or hold conflicts","No implicit deletion","No automatic posting"):
            self.assertIn(phrase,p)
    def test_unreviewed(self):
        with self.assertRaises(ValueError):b.build(self.stage(reviewed=False),self.base/"out")
    def test_duplicate(self):
        s=self.stage();self.edit(s,lambda m:m["files"].append(m["files"][0]))
        with self.assertRaises(ValueError):b.load_stage(s)
    def test_traversal(self):
        s=self.stage();self.edit(s,lambda m:m["files"].append({"path":"skills/test-skill/../private.md","license":"fixture"}))
        with self.assertRaises(ValueError):b.load_stage(s)
    def test_missing_main(self):
        with self.assertRaises(ValueError):b.load_stage(self.stage({"skills/test-skill/references/guide.md":"no main"}))
    def test_missing_dependency_reference(self):
        s=self.stage({"skills/test-skill/SKILL.md":MAIN+"Use [guide](references/guide.md)."})
        with self.assertRaisesRegex(ValueError,"Missing declared local reference"):b.load_stage(s)
    def test_missing_inline_script(self):
        s=self.stage({"skills/test-skill/SKILL.md":MAIN+"Run `scripts/tool.py` if available."})
        with self.assertRaisesRegex(ValueError,"Missing declared local reference"):b.load_stage(s)
    def test_fenced_example_not_dependency(self):
        s=self.stage({"skills/test-skill/SKILL.md":MAIN+"\n```text\n[Illustrative](references/not-an-actual-file.md)\n```\n"})
        b.load_stage(s)
    def test_private_content(self):
        examples=["sk-"+("z"*24),"C:"+chr(92)+"Users"+chr(92)+"FixtureUser",chr(92)*2+"example-server"+chr(92)+"secret","-----BEGIN RSA PRIVATE KEY-----","file:///"+ "tmp/example.txt","someone@private.example"]
        for x in examples:
            with self.subTest(x=x),self.assertRaises(ValueError):b.guard(x,"synthetic")
    def test_outside_or_existing_destination(self):
        s=self.stage();out=self.base/"existing";out.mkdir()
        with self.assertRaises(ValueError):b.build(s,out)
        with self.assertRaises(ValueError):b.build(s,s/"nested")
    def test_self_pack_complete(self):
        fs={"skills/share-skills/"+p.relative_to(SKILL).as_posix():p.read_text(encoding="utf-8-sig") for p in SKILL.rglob("*") if p.is_file() and p.suffix in b.ALLOW and "__pycache__" not in p.parts}
        s=self.stage(fs);r=b.build(s,self.base/"out");self.assertEqual(r["skills"],1);self.assertEqual(r["files"],4)
    def test_deduplicate_preserves_other_copies(self):
        one=self.base/"canonical";two=self.base/"installed"
        for r in (one,two):
            p=r/"illustration";p.mkdir(parents=True);(p/"SKILL.md").write_text("---\nname: illustration\ndescription: Art drawing and painting.\n---\n")
        records=d.rank("share art skills",[one,two])
        self.assertEqual(len(records),1);self.assertEqual(len(records[0]["other_local_review_paths"]),1)
    def test_clarification_hints(self):
        self.assertTrue(d.clarification_hints("Share my art skills"))
        self.assertFalse(d.clarification_hints("Share my Blender 3D modeling skills"))
    def test_ambiguous_discovery(self):
        directory=self.base/"catalog";directory.mkdir()
        specs={"illustration":"Create original drawing and painting art.","sprite-workshop":"Build pixel animation and game sprite art.","organic-asset-sculpting":"Create 3D meshes and organic models with Blender.","ue5-photorealism":"Build photorealistic Unreal environments with 3D lighting.","continued-work":"Checkpoint and recovery for long-running coordinated work.","impact-targeted-testing":"Focused testing and acceptance for code.","organic-instagram-audience":"Plan Instagram and TikTok growth and audience.","software-launch-video":"Produce high-quality reels and software video."}
        for n,desc in specs.items():
            p=directory/n;p.mkdir();(p/"SKILL.md").write_text(f"---\nname: {n}\ndescription: {desc}\n---\n")
        cases=[("share my art skills",{"illustration","sprite-workshop","organic-asset-sculpting"}),("give a friend my 3d modeling skills",{"organic-asset-sculpting","ue5-photorealism"}),("share social media skills",{"organic-instagram-audience","software-launch-video"}),("share agent team workflow",{"continued-work","impact-targeted-testing"})]
        for query,wanted in cases:
            with self.subTest(query=query):self.assertTrue(wanted<={x["name"] for x in d.rank(query,[directory])[:8]})
        self.assertEqual(d.rank("share blueberry canning",[directory]),[])
if __name__=="__main__":unittest.main()
