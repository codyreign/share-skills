"""Rank local skill metadata for review, not automatic install or sharing."""
import argparse,json,re,stat,pathlib
def local_regular(p):
    try:
        s=p.lstat()
        return stat.S_ISREG(s.st_mode) and not p.is_symlink() and not getattr(s,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",0)
    except OSError:return False
def real_dir(p):
    try:
        s=p.lstat()
        return p.is_dir() and not p.is_symlink() and not getattr(s,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",0)
    except OSError:return False
def words(s):return set(re.findall(r"[a-z0-9]+",s.lower()))
def metadata(p):
    with p.open("rb") as f:s=f.read(8192).decode("utf-8-sig",errors="replace")
    m=re.match(r"---\s*\n(.*?)\n---",s,re.S)
    if not m:return None
    name=re.search(r"(?m)^name:\s*([^\n]+)",m[1]);description=re.search(r"(?m)^description:\s*([^\n]+)",m[1])
    if not name or not description:return None
    return name[1].strip().strip(chr(34)).strip(chr(39)),description[1].strip().strip(chr(34)).strip(chr(39))
def rank(query,roots):
    q=words(query)-{"a","the","for","to","our","we","all","skill","skills","share","with","and","of","using","tool","tools","create","i","my","want","please","he","his","her","friend","another","agent","give","teach","learn","expertise","workflow","workflows","about","how","what","etc","information","help","use","utilize","send","relay","export"}
    # A small domain vocabulary improves recall for ordinary one-sentence sharing requests.
    # Expansion is lower-weight and merely proposes review candidates, never selects files to share.
    expanded=set()
    groups=[
        ({"social","instagram","tiktok","reel","reels"},"social media instagram tiktok reel reels video audience growth marketing posting preflight caption narration mascot animation metricool production"),
        ({"team","teams","collaboration","delegation","orchestration"},"agent teams collaboration coordination delegation peer handoff continued checkpoint testing context evidence workflow recovery integration ownership"),
        ({"modeling","sculpting","blender","unreal","ue","ue5","photorealism","photorealistic","3d","mesh","texturing"},"3d modeling sculpting blender unreal asset photorealism photorealistic mesh texture lighting environment organic rendering geometry pbr animation rig"),
        ({"art","artwork","illustration","drawing","painting","creative","graphic","visual","design","sprite"},"art artwork illustration drawing painting creative graphic design image imagegen visual sprite pixel typography animation motion 3d modeling sculpting texture ui"),
        ({"music","voice","audio","speech","sound"},"music voice audio sound narration tts speech production recording mixing synthesis"),
        ({"coding","code","software","development","programming","engineering"},"coding software development programming engineering test testing graph context retrieval review automation"),
    ]
    raw=words(query)
    for triggers,terms in groups:
        if raw & triggers:expanded.update(words(terms))
    expanded-=q
    records=[]
    for root in roots:
        root=pathlib.Path(root).absolute()
        if not real_dir(root):continue
        candidates=list(root.iterdir())
        system=root/".system"
        if real_dir(system):candidates+=list(system.iterdir())
        for d in candidates:
            if not real_dir(d):continue
            p=d/"SKILL.md"
            if not local_regular(p):continue
            m=metadata(p)
            if not m:continue
            n,desc=m
            score=6*len(words(n)&q)+3*len(words(desc)&q)+2*len(words(n)&expanded)+len(words(desc)&expanded)
            if score:records.append({"name":n,"description":desc,"score":score,"local_review_path":str(p)})
    # Deduplicate by displayed skill name, retaining all candidate copies for review.
    # Different canonical/installed copies are not treated as equivalent content.
    grouped={}
    for item in sorted(records,key=lambda x:(-x["score"],x["name"],x["local_review_path"])):
        n=item["name"]
        if n not in grouped:
            grouped[n]={**item,"other_local_review_paths":[]}
        else:
            grouped[n]["other_local_review_paths"].append(item["local_review_path"])
    return list(grouped.values())
def clarification_hints(query):
    q=words(query)
    hints=[]
    if q & {"art","artwork","creative","design"} and not q & {"3d","blender","unreal","painting","illustration","ui","animation","video","all","everything"}:
        hints.append("Which art scope matters: illustration/2D, UI/graphic design, motion/video, 3D modeling, or the complete art skill suite?")
    if q & {"modeling","3d","sculpting","art"} and not q & {"blender","unreal","zbrush","opensculpt","maya","c4d","all","everything"}:
        hints.append("Is the recipient using particular software or should the prompt be tool-agnostic?")
    return hints
def main():
    a=argparse.ArgumentParser();a.add_argument("query");a.add_argument("--root",action="append",required=True);a.add_argument("--limit",type=int,default=15);args=a.parse_args()
    print(json.dumps({"candidates":rank(args.query,args.root)[:max(1,min(args.limit,50))],"clarification_hints":clarification_hints(args.query),"note":"Lexical discovery only. Paths are private review data. Also check current native tool/skill catalogs, related dependencies and source evidence; no automatic inclusion or sharing."},indent=2))
if __name__=="__main__":main()
