// Search public Go game-record archives for observed printed positions.
// Filter by whether the stones occur at all in a nearby prefix, permitting rotations/reflections.
// Reads ordinary ;B[ab] moves and single-coordinate AB and AW setup nodes.
// Multi-point setup lists, complex SGF variations and non-SGF records can be missed.
// This pass only nominates candidates. Replay with ordinary Go captures for exact verification.
// Compile with c++ -std=c++17 -O3 scripts/find_go.cpp -o tmp/find_go
// Run as gzip -cd .research/go/games.tgz | tmp/find_go evidence/go/*.txt
#include <algorithm>
#include <array>
#include <cctype>
#include <cstdlib>
#include <cstdio>
#include <cstring>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
int point(int x,int y,int turn) {
    if(turn&1) swap(x,y);
    if(turn&2) x=18-x;
    if(turn&4) y=18-y;
    return x+y*19;
}
struct Position{
    string label;
    int total=0, limit=0, turn=0, best=0;
    int best_diff=400;
    array<int,722> pts{};
    string best_name;
    Position(string file,int symmetry):label(file), turn(symmetry) {
        ifstream f(file);
        for(int y=0;y<19;++y) for(int x=0;x<19;++x){
            char c;
            if(!(f>>c) || (c!='.' && c!='O' && c!='X')) exit(5);
            if(c=='.') continue;
            pts[point(x,y,turn)+(c=='O')*361]=1;
            total++;
        }
        limit=total+max(24,total/2);
    }
    void run(const vector<int> &moves,const string&name) {
        int sum=0,n=0;
        if (int(moves.size()) < total-6) return;
        // Mark on first use only in each record.
        for(int m:moves) {
            if(++n>limit)break;
            if(m>=0) sum+=pts[m];
        }
        int d=total-sum;
        if(d<best_diff){best_diff=d;best_name=name;best=sum;}
        if(d<=max(5,total/8))
          cout<<label<<'\t'<<turn<<'\t'<<d<<'\t'<<name<<'\n';
    }
};
int main(int argc,char **argv){
    vector<Position> pos;
    for(int i=1;i<argc;++i)for(int t=0;t<8;++t)pos.emplace_back(argv[i],t);
    array<char,512> header{}; vector<char> file; vector<int> moves;
    int records=0;
    while(fread(header.data(),1,512,stdin)==512){
        if(!header[0])continue;
        string name(header.data(),strnlen(header.data(),100));
        size_t len=strtoull(header.data()+124,nullptr,8);
        if(len>128*1024*1024)return 2;
        size_t padded=(len+511)&~size_t(511);
        file.resize(padded);
        if(fread(file.data(),1,padded,stdin)!=padded)return 3;
        if(name.size()<5 || name.substr(name.size()-4)!=".sgf")continue;
        bool seen[722]={};
        moves.clear();
        for(size_t i=0;i+4<len;i++){
            char c=file[i];
            if((c=='B' || c=='W') && file[i+1]=='[' && file[i+4]==']' && (!i||!isalpha((unsigned char)file[i-1])||file[i-1]=='A')){
                int x=file[i+2]-'a',y=file[i+3]-'a';
                if(x<0||x>=19||y<0||y>=19)continue;
                int idx=x+y*19+(c=='W')*361;
                moves.push_back(seen[idx]?-1:idx);seen[idx]=true;
                i+=4;
            }
        }
        ++records;
        for(auto &p:pos)p.run(moves,name);
    }
    cerr<<"Records inspected "<<records<<"\n";
    for(auto &p:pos)cerr<<p.label<<" "<<p.turn<<" "<<p.best_diff<<" "<<p.best_name<<"\n";
}
