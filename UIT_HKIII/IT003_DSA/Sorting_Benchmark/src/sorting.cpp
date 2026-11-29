#include "sorting.h"
#include <algorithm>
#include <cstddef>
using std::vector; using std::size_t;
void selectionSort(vector<int>& a){
    for(size_t i=0;i<a.size();++i){size_t m=i;for(size_t j=i+1;j<a.size();++j)if(a[j]<a[m])m=j;if(m!=i)std::swap(a[i],a[m]);}
}
void insertionSort(vector<int>& a){
    for(size_t i=1;i<a.size();++i){int key=a[i];size_t j=i;while(j>0&&a[j-1]>key){a[j]=a[j-1];--j;}a[j]=key;}
}
static void siftDown(vector<int>& a,size_t root,size_t n){
    while(root<n/2){size_t child=2*root+1;if(child+1<n&&a[child+1]>a[child])++child;if(a[root]>=a[child])break;std::swap(a[root],a[child]);root=child;}
}
void heapSort(vector<int>& a){for(size_t i=a.size()/2;i>0;--i)siftDown(a,i-1,a.size());for(size_t n=a.size();n>1;--n){std::swap(a[0],a[n-1]);siftDown(a,0,n-1);}}
// Three-way partition; recurse on smaller side to bound stack depth.
static void quick(vector<int>& a,size_t lo,size_t hi){
    while(hi-lo>1){int pivot=a[lo+(hi-lo)/2];size_t lt=lo,i=lo,gt=hi;
        while(i<gt){if(a[i]<pivot)std::swap(a[lt++],a[i++]);else if(a[i]>pivot)std::swap(a[i],a[--gt]);else ++i;}
        if(lt-lo<hi-gt){quick(a,lo,lt);lo=gt;}else{quick(a,gt,hi);hi=lt;}
    }
}
void quickSort(vector<int>& a){quick(a,0,a.size());}
static void merge(vector<int>& a,vector<int>& tmp,size_t lo,size_t hi){
    if(hi-lo<2)return;
    size_t mid=lo+(hi-lo)/2;merge(a,tmp,lo,mid);merge(a,tmp,mid,hi);
    size_t i=lo,j=mid,k=lo;while(i<mid&&j<hi)tmp[k++]=(a[i]<=a[j])?a[i++]:a[j++];while(i<mid)tmp[k++]=a[i++];while(j<hi)tmp[k++]=a[j++];for(k=lo;k<hi;++k)a[k]=tmp[k];
}
void mergeSort(vector<int>& a){vector<int> tmp(a.size());merge(a,tmp,0,a.size());}
