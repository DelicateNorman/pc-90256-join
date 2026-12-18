// Exact finite join comparison. C++17. Partitions in decreasing lexicographic order.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
using namespace std;
using Shape = vector<int>;
using Cost = int16_t;
constexpr Cost INF = 30000;
void insist(bool test) {
    if (!test) throw logic_error("unexpected shape, overflow, or failed check");
}
struct Table {
    vector<Shape> p;
    vector<int> scalar;
    vector<vector<int>> up;
    map<Shape,int> index;
    void list(Shape& x, int left, int cap) {
        if (left==0) {
            index.emplace(x, (int)p.size());
            p.push_back(x);
            return;
        }
        for (int j=min(left,cap); j>=1; --j) {
            x.push_back(j);
            list(x,left-j,j);
            x.pop_back();
        }
    }
    Table(int n) {
        Shape x;
        list(x,n,n);
        for (int k=0; k<(int)p.size(); ++k) {
            const auto& t=p[k];
            int v=n*(n-1)/2;
            for (int i=0; i<(int)t.size(); ++i)
                for (int j=0; j<t[i]; ++j) v-=j-i;
            scalar.push_back(v);
            up.emplace_back();
            for (int i=0; i<(int)t.size(); ++i) {
                if (i && t[i-1]==t[i]) continue;
                for (int j=i+1; j<(int)t.size(); ++j) {
                    if (j+1<(int)t.size() && t[j]==t[j+1]) continue;
                    auto z=t;
                    ++z[i];
                    --z[j];
                    if (z.back()==0) z.pop_back();
                    int l=index.at(z);
                    insist(l<k);
                    up.back().push_back(l);
                }
            }
        }
    }
};
struct Cell { int above, right; };
// Read the skew diagram by rows, right to left. Lattice words use labels 0,1,...
void fillwords(int k, vector<int>& word, const vector<Cell>& cells, Shape& v,
               const Table& B, vector<int>& out) {
    if (k==(int)cells.size()) {
        out.push_back(B.index.at(v));
        return;
    }
    int lo=cells[k].above, hi=cells[k].right;
    int last=(int)v.size();
    if (hi>=0) last=min(last,word[hi]);
    for(int i=lo<0?0:word[lo]+1;i<=last;++i) {
        bool fresh=i==(int)v.size();
        if (!fresh && i && v[i]==v[i-1]) continue;
        if (fresh) v.push_back(0);
        word[k]=i;
        ++v[i];
        fillwords(k+1,word,cells,v,B,out);
        if (--v[i]==0) v.pop_back();
    }
}
vector<int> lr(const Shape& t,const Shape& u,int b,const Table& B) {
    if (u.size()>t.size()) return {};
    for(size_t i=0;i<u.size();++i) if(u[i]>t[i]) return {};
    vector<pair<int,int>> cells;
    vector<Cell> adj;
    for(int i=0;i<(int)t.size();++i) {
        for (int j=t[i]-1; j>=(i<(int)u.size()?u[i]:0); --j) {
            int top=-1,right=-1;
            for(int k=0;k<(int)cells.size();++k) {
                if(cells[k]==make_pair(i-1,j)) top=k;
                if(cells[k]==make_pair(i,j+1)) right=k;
            }
            adj.push_back({top,right});
            cells.emplace_back(i,j);
        }
    }
    insist((int)cells.size()==b);
    vector<int> word(b),out;
    Shape v;
    fillwords(0,word,adj,v,B,out);
    insist(!out.empty());
    sort(out.begin(),out.end());
    out.erase(unique(out.begin(),out.end()),out.end());
    return out;
}
struct Branch { int uv, cost; };
void scan(int a,int b) {
    Table T(a+b), A(a), B(b);
    const int l=A.p.size(), m=B.p.size();
    vector<vector<Cost>> worst;
    int total=0, tight=0,ratio1=0;
    for(int t=0;t<(int)T.p.size();++t) {
        vector<Cost> row(l*m,INF);
        vector<Branch> original;
        for(int i=0;i<l;++i) {
            for (int j:lr(T.p[t],A.p[i],b,B)) {
                int cost=T.scalar[t]-A.scalar[i]-B.scalar[j];
                insist(0<=cost && cost<=2*a*b && 2*a*b<INF);
                row[i*m+j]=static_cast<Cost>(cost);
                original.push_back({i*m+j,cost});
            }
        }
        insist(!original.empty());
        for(int i=0;i<l;++i) for(int j=0;j<m;++j) {
            auto& v=row[i*m+j];
            for(int x:A.up[i]) v=min(v,row[x*m+j]);
            for(int y:B.up[j]) v=min(v,row[i*m+y]);
        }
        for(int s:T.up[t])
            for(int p=0;p<l*m;++p) row[p]=max(row[p],worst[s][p]);
        for(auto [p,c]:original) {
            ++total;
            if(2*row[p]>3*c) {
                cerr<<"failed: a,b,t,uv,c,worst "<<a<<" "<<b<<" "<<t<<" "<<p<<" "<<c<<" "<<row[p]<<"\n";
                throw logic_error("branch comparison failed");
            }
            tight+=(c>0 && 2*row[p]==3*c);
            ratio1+=row[p]>c;
        }
        worst.push_back(move(row));
    }
    cout<<a<<" "<<b<<" "<<total<<" "<<tight<<" "<<ratio1<<endl;
}
int main() {
    cout<<"a b constituents tight_positive loss_one_fails\n";
    for(int b=1;b<=9;++b)
        for(int a=b;a<=(b<=6?3*b+2:18-b);++a) scan(a,b);
}

