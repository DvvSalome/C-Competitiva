#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;
int main()
{
    
    
   string input = "3+2+1";
   cin>>input;
   
  vector<int> arr;
   int contador = 0;
   for(int i = 0; i<input.length(); i++){
       if(input[i] >= '0' && input[i] <= '9'){
           arr.push_back(input[i] - '0');

       }
       
   }
   
 
   
   sort(arr.begin(), arr.end());
   
   for(int i = 0; i<arr.size(); i++){
         
        cout << arr[i];
        if(i < arr.size() - 1) cout << "+"; 
            
       }
       
      
    return 0;
}