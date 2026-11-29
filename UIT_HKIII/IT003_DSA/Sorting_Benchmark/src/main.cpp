#include "sorting.h"
#include <algorithm>
#include <chrono>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <random>
#include <string>
#include <limits>
using namespace std;
using Sort=void(*)(vector<int>&);
const map<string,Sort> sorts={{"selection",selectionSort},{"insertion",insertionSort},{"heap",heapSort},{"quick",quickSort},{"merge",mergeSort}};
int main(int argc,char** argv){
    if(argc==2 && string(argv[1])=="--test"){
        vector<vector<int>> cases={{},{5},{2,1},{1,2,3},{3,2,1},{3,1,3,1},{-1,5,-3},{7,7,7},{numeric_limits<int>::min(),0,numeric_limits<int>::max()}};
        mt19937 rng(123);uniform_int_distribution<int> d(-20,20);
        for(int n=0;n<300;++n){vector<int>a(n);for(auto& x:a)x=d(rng);cases.push_back(a);}
        for(auto& [name,fn]:sorts)for(auto a:cases){auto ref=a;sort(ref.begin(),ref.end());fn(a);if(a!=ref){cerr<<name<<" failed\n";return 1;}}
        cout<<cases.size()*sorts.size()<<" checks passed\n";return 0;
    }
    if(argc!=3 || !sorts.count(argv[1])){cerr<<"usage: benchmark ALGORITHM FILE | --test\n";return 2;}
    ifstream in(argv[2]);long long n;
    if(!(in>>n)||n<0||n>10000000){cerr<<"invalid length\n";return 2;}
    vector<int> original(static_cast<size_t>(n));for(auto& x:original)if(!(in>>x)){cerr<<"invalid data\n";return 2;}
    string extra;if(in>>extra){cerr<<"extra data\n";return 2;}
    auto ref=original;sort(ref.begin(),ref.end());auto a=original;
    auto start=chrono::steady_clock::now();sorts.at(argv[1])(a);auto stop=chrono::steady_clock::now();
    if(a!=ref){cerr<<"incorrect output\n";return 1;}
    cout<<fixed<<setprecision(9)<<chrono::duration<double>(stop-start).count()<<'\n';
}
