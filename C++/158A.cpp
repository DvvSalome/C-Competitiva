#include <iostream>
using namespace std;
int main()
{
    
    
    int participantes;
    cin>>participantes;
    int posicion;
    cin>>posicion;
    
    int array[participantes];
    for(int i = 0; i<participantes; i++){
        cin>>array[i];
    }
    int contador = 0;
    for(int i = 0; i<participantes; i++){
        if(array[i] > 0 && array[i] >= array[posicion - 1]){
            contador++;
          
        }
        
    }
    cout<<contador;
    
    
    

    return 0;
}