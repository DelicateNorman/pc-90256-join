"""Check LR support completeness by exact dimensions before deduplication."""
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

src=Path(__file__).with_name("check.cpp").read_text()
needle="out.erase(unique(out.begin(),out.end()),out.end());"
assert src.count(needle)==1
src=src[:src.index("void scan(")].replace(needle,"")
src+="""
using Wide=int64_t;
map<Shape,Wide> dims;
Wide dim(Shape s) {
    if (s.empty()) return 1;
    auto it=dims.find(s);
    if(it!=dims.end())return it->second;
    Wide v=0;
    for (size_t i=0;i<s.size();++i) {
        if (i+1<s.size() && s[i]==s[i+1]) continue;
        auto r=s;
        --r[i];
        if(!r.back()) r.pop_back();
        v+=dim(r);
    }
    return dims[s]=v;
}
int main(){
    Wide cases=0,outer=0,inner=0;
    for(int b=1;b<=9;++b) for(int a=b;a<=(b<=6?3*b+2:18-b);++a){
        Table T(a+b),A(a),B(b);
        int l=A.p.size(),m=B.p.size();
        vector<Wide> induced(l*m);
        Wide bin=1;
        for(int i=1;i<=b;++i) bin=bin*(a+i)/i;
        for(auto& t:T.p){
            Wide restricted=0;
            for(int i=0;i<l;++i) for(int j:lr(t,A.p[i],b,B)){
                restricted+=dim(A.p[i])*dim(B.p[j]);
                induced[i*m+j]+=dim(t);
            }
            insist(restricted==dim(t));
            ++outer;
        }
        for(int i=0;i<l;++i) for(int j=0;j<m;++j){
            insist(induced[i*m+j]==bin*dim(A.p[i])*dim(B.p[j]));
            ++inner;
        }
        ++cases;
    }
    cout<<"Dimensions match for "<<cases<<" cuts, "<<outer
        <<" restrictions and "<<inner<<" inductions."<<endl;
}
"""
with TemporaryDirectory() as tmp:
    cpp=Path(tmp,"audit.cpp")
    cpp.write_text(src)
    binary=Path(tmp,"audit")
    subprocess.run(["g++","-std=c++17","-O2","-ftrapv",str(cpp),"-o",str(binary)],check=True)
    subprocess.run([str(binary)],check=True)
