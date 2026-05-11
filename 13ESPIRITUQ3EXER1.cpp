#include <iostream>
#include <string>

using namespace std;
//simpler code
int main() {
	
	//initialization
	string name, bday, adress;
	double age;
	
	cout<<"-----------------------------------------\n";
	cout<<"Please include all the necessary details.\n";
	cout<<"-----------------------------------------\n";
	
	cout<<"Name: ";
	getline(cin, name);
	
	cout<<"Birthday: ";
	getline(cin, bday);
	
	cout<<"Age: ";
	cin>>age;
	cin.ignore();
	
	cout<<"Full Adress: ";
	getline(cin, adress);
	
	cout<<"\n\n**************************************\n"; //I gave up with alignments
	cout<<"             Hello, "<<name<<"!\n";
	cout<<"      Your birthday is on "<<bday<<".\n";
	cout<<"         You are "<<age<<" years old.\n";
	cout<<"          You reside at "<<adress<<".\n";
	cout<<"\n\n**************************************\n";
	
	return 0;
}


