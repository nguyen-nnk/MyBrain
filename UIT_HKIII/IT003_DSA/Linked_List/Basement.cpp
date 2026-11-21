#include <iostream>
using namespace std;



/* --Structure-- */
struct Node{
    int data; 
    Node* pNext;
};


struct List{
    Node* pHead;
    Node* pTail;
};



/* --Creation-- */
void createEmptyList(List& L){
    L.pHead = nullptr;
    L.pTail = nullptr;
}

Node* createNode(int x){
    return new Node{x, nullptr};
}



/* --Addition-- */
void addTail(List& L, int x){
    Node* p = createNode(x);

    if (L.pHead == nullptr){
        L.pHead = L.pTail = p;
    }else{
        L.pTail->pNext = p;
        L.pTail = p;
    }
}


void addHead(List& L, int x){
    Node* p = createNode(x);

    if (L.pHead == nullptr){
        L.pHead = L.pTail = p;
    }else{
        p->pNext = L.pHead;
        L.pHead = p;
    }
}


void insertAfter(List& L, Node* pos, int x){
    if (pos == nullptr) return;

    Node* p = createNode(x);

    p->pNext = pos->pNext;
    pos->pNext = p;

    if (L.pTail == pos)
        L.pTail = p;
}



/* --Remove-- */
void removeHead(List& L){
    if (L.pHead == nullptr) return;

    Node* temp = L.pHead;
    L.pHead = L.pHead->pNext;

    if (L.pHead == nullptr){
        L.pTail = nullptr;
    }

    delete temp;
}


void remoteTail(List& L){
    if (L.pHead == nullptr){
        return;
    }

    if (L.pHead == L.pTail){
        delete L.pHead;
        L.pHead = L.pTail = nullptr;
        return;
    }

    Node* p = L.pHead;

    while(p->pNext != L.pTail){
        p = p->pNext;
    }
    delete L.pTail;

    L.pTail = p;
    L.pTail->pNext = nullptr;
}


void deleteValue(List& L, int x){
    if (L.pHead == nullptr) return;

    if (L.pHead->data == x){
        removeHead(L);
        return;
    }

    Node* prev = L.pHead;

    while(prev->pNext != nullptr &&
            prev->pNext->data != x){
        prev = prev->pNext;
    }
    if (prev->pNext == nullptr) return;

    Node* temp = prev->pNext;
    prev->pNext = temp->pNext;
    
    if (temp == L.pTail){
        L.pTail = prev;    
    }
    delete temp;
}


void deleteIndex(List& L, int i){
    if (i < 0 || L.pHead == nullptr){
        return;
    }

    if (i == 0){
        removeHead(L);
        return;
    }

    Node* prev = L.pHead;

    for (int j = 0; j < i-1 && prev->pNext != nullptr; ++j){
        prev = prev->pNext;
    }

    if (prev ==  nullptr || prev->pNext == nullptr){
        return;
    }

    Node* temp = prev->pNext;
    prev->pNext = temp->pNext;
    
    if (temp == L.pTail){
        L.pTail = prev;
    }

    delete temp;
}


void clearList(List& L){
    while(L.pHead != nullptr){
        removeHead(L);
    }
}


/* --Traversal-- */
void printList(const List& L){
    Node* p = L.pHead;
    
    while (p != nullptr){
        cout << p->data << " ";
        p = p->pNext;
    }
}


void reverseList(List& L){
    Node* prev = nullptr;
    Node* curr = L.pHead;

    L.pTail = L.pHead;

    while(curr != nullptr){
        Node* after = curr->pNext;
        curr->pNext = prev; // Dao nguoc mui ten
        // di chuyen cac pointer tu trai qua phai
        prev = curr;
        curr = after;
    }

    L.pHead = prev;
}



// Searching
Node* search(const List& L, int x){
    Node* p = L.pHead;

    while(p != nullptr){
        if (p->data == x){
            return p;
        }
        p = p->pNext;
    }
    return nullptr;
}


int main(){
    List L;
    createEmptyList(L);

    addTail(L, 30);
    addTail(L, 20);

    printList(L);

}   