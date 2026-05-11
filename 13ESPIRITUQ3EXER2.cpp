#include <iostream>
using namespace std;

int main()  {
    int N, num, highest;
    char choice;

    do {
        cout<<"Input postive integer N: ";
        cin>>N;

        while (N<=0) {
            cout<<"Please enter a positive integer only."<<endl;
            cout<<"Input: ";
            cin>>N;
        }

        //assigning first number value
        cout<<"Number: ";
        cin>>num;

        while (num<0) {
            cout<<"Enter a positive number only."<<endl;
            cout<<"Number: ";
            cin>>num;

        }
        
        highest=num;

        for (int i=2; i<=N; i++) {
            cout<<"Number: ";
            cin>>num;
            
            while (num<0) {
                cout<<"Enter a positive number only."<<endl;
                cout<<"Number: ";
                cin>>num;
            }

            if (num>highest) {
                highest=num;
            }
        }

        cout<<"\nHighest: "<<highest<<endl;
        
        cout<<"\nDo you want to continue? Input 'Y' to continue: ";
        cin>>choice;


    } while (choice=='Y');
    cout<<"\nThank you!\n";

    return 0;
 
}
