"""Damaged-checker controls in temporary copies; no change to check.cpp."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess

src=Path(__file__).with_name("check.cpp").read_text()
with TemporaryDirectory() as tmp:
    cpp=Path(tmp,"control.cpp")
    binary=Path(tmp,"control")
    for label,needle,replacement in [
        ("unit loss","2*row[p]>3*c","row[p]>c"),
        ("no internal lifting","for(int x:A.up[i])","if(false) for(int x:A.up[i])"),
        ("missing target branch","row[i*m+j]=static_cast<Cost>(cost);",
         "if(t!=0) row[i*m+j]=static_cast<Cost>(cost);"),
    ]:
        assert src.count(needle)==1
        bad=src.replace(needle,replacement)
        bad=bad[:bad.index("int main()")]+"""
int main() {
    try { scan(3,1); }
    catch(const logic_error& e) {
        if(string(e.what())=="branch comparison failed")return 42;
        throw;
    }
}
"""
        cpp.write_text(bad)
        subprocess.run(["g++","-std=c++17",str(cpp),"-o",str(binary)],check=True)
        p=subprocess.run([str(binary)],capture_output=True,text=True)
        if p.returncode!=42 or "failed:" not in p.stderr:
            raise RuntimeError(label)
        print(label,"rejected:",p.stderr.strip())

