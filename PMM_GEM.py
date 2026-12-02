#include <functional>
#include <iostream>
#include <algorithm>   // for sort
#include<string.h>
#include<ctype.h>
#include<stdio.h>
#include <atomic>
#include <thread>
#include <vector>
#include <mutex>
using namespace std;
std::atomic<bool> stop_all_for_m;
#define MAX_SEQ 3
#define MAX_LEN 400
#define PMM_ROW_SIZE (MAX_SEQ * MAX_LEN)
#define PAT_LEN 4
std::mutex plt_mutex[MAX_SEQ];
struct Data {
    char a[MAX_SEQ][MAX_LEN];
    int PMM[PMM_ROW_SIZE][4];
    int ka, kg, kc, kt;
    int ka_loc[MAX_SEQ], kg_loc[MAX_SEQ], kc_loc[MAX_SEQ], kt_loc[MAX_SEQ];
    
    char p[PAT_LEN];
   
    
};
vector<vector<int>> PLT;

/*  Function declarations */
void readSequence(Data &d);
void createPMM(Data &d);
void pattern_search(const Data &d, int m, int start_li, std::atomic<bool> &stop);
//void pattern_search(const Data &d,int m,int start_li);
void PLT_display(Data &d);
/*  main function */
int main() {
    Data d;
    PLT.resize(MAX_SEQ);
    vector<thread> threads;
    readSequence(d);
    createPMM(d);
    //Phase 2: Pattern identification
     cout<<"Enter sample pattern of length 3\n";
	 cout<<"Enter the pattern ";
	cin.getline(d.p, PAT_LEN);
	cout<<"pattern = "<<d.p<<"\n";
	 d.ka=0;d.kg=0;d.kc=0;d.kt=0;
	 int li,start_li,base_a,base_g,base_c,base_t,start_column,i,start_row;//location index
	 for(int m = 0; m < MAX_SEQ; m++) {
    switch(d.p[0])
	 {
	   case 'a': start_li=d.PMM[d.ka][0];base_a=d.ka;start_column=0;start_row=d.ka;d.ka++;
		
		 break;
	   case 'g': start_li=d.PMM[d.kg][1];base_g=d.kg;start_column=1;start_row=d.kg;d.kg++;
		
		 break;
	  case 'c': start_li=d.PMM[d.kc][2];base_c=d.kc;start_column=2;start_row=d.kc;d.kc++;
		
		 break;
	  case 't': start_li=d.PMM[d.kt][3];base_t=d.kt;start_column=3;start_row=d.kt;d.kt++;
	
		 break;
	default:cout<<"Invalid inside main\n";
		break;
	 }
	li=start_li;
	 int next_li=li+1;

	    
	    stop_all_for_m = false;   // reset for each m
    threads.clear();
	    
        for(int i=start_row; d.PMM[i][start_column]!=999; i++) {
            start_li=d.PMM[i][start_column];
            threads.emplace_back(
          pattern_search,
          std::cref(d),        // const reference
           m,
          start_li,
          std::ref(stop_all_for_m)
);// create thread
//pattern_search(d,m,start_li);
        }
    

   // wait for all threads of this m
    for (auto &t : threads) {
        if (t.joinable())
            t.join();
	}
	// now move to next m automatically
	
	d.ka=d.ka_loc[m]+1;
	d.kg=d.kg_loc[m]+1;
	d.kc=d.kc_loc[m]+1;
	d.kt=d.kt_loc[m]+1;
	//stop_all_for_m = false;
//	cout<<"#####";

	}
	PLT_display(d);
     
    return 0;
}

/* Function definitions */
void readSequence(Data &d) {
    //rewrite it with maxlenfth strings for loop
    cout<<"Enter sample strings of length 10\n";
	 cout<<"Enter Sequence 1: "; //Input string - atcgtggtac
	 cin.getline(d.a[0], MAX_LEN);
	 cout<<"Enter Sequence 2: ";
	 cin.getline(d.a[1], MAX_LEN);
	 cout<<"Enter Sequence 3: ";
	 cin.getline(d.a[2], MAX_LEN);
	      
	//	cout<<"Sequence 1 ="<<d.a[0]<<"\n"<<"Sequence 2 ="<<d.a[1]<<"\n"; 

}

void createPMM(Data &d) {
    // compute PMM
    int m,i,l1,l2,l,j;
    d.ka=0; d.kg=0; d.kc=0; d.kt=0;
    for(m=0;m<MAX_SEQ;m++)
     { int len = strlen(d.a[m]);
        //cout<<"length = "<<len<<"\n";
	for(i=0;i<len;i++)
	{
       // cout<<"d.a[m][i]="<<d.a[m][i]<<"\n";
	     switch(d.a[m][i])
	     {
		case 'a':
			   d.PMM[d.ka][0]=i;
			       d.ka++;
			       break;
		case 'g':
			 d.PMM[d.kg][1]=i;
			 d.kg++;
			 break;
		case 'c':
			 d.PMM[d.kc][2]=i;
			 d.kc++;
			 break;
		case 't':
			 d.PMM[d.kt][3]=i;
			 d.kt++;
			 break;
		default:cout<<"invalid character";
			break;

		}

	}
	//To identify end of one string add 999 as the last charactor
	d.PMM[d.ka][0]=999;
	d.PMM[d.kg][1]=999;
	d.PMM[d.kc][2]=999;
	d.PMM[d.kt][3]=999;
	d.ka_loc[m]=d.ka;
	d.kg_loc[m]=d.kg;
	d.kc_loc[m]=d.kc;
	d.kt_loc[m]=d.kt;
       
	d.ka++;
	d.kg++;
	d.kc++;
	d.kt++;
       }
//finding largest row number into l
      if(d.ka>d.kg)
	 l1=d.ka;
	 else
	 l1=d.kg;
	 if(d.kc>d.kt)
	 l2=d.kc;
	 else
	 l2=d.kt;
	 if(l1>l2)
	 l=l1;
	 else
	 l=l2;
	 //matrix display
	 //try to display only needed values
    /*  for(i=0;i<l;i++)
	 {
	   for(j=0;j<4;j++)
	   {

	   cout<<d.PMM[i][j]<<"\t";
	   }
	   cout<<"\n";
	 } */



}

void pattern_search(const Data &d,int m,int start_li, std::atomic<bool> &stop_all_for_m){
    //void pattern_search(const Data &d,int m,int start_li){
    
     int ka = d.ka;
int kg = d.kg;
int kc = d.kc;
int kt = d.kt;

     int li=start_li,count=1,flag=0;
	 int next_li=li+1;
     for(int i=1;i<(PAT_LEN-1)&&!stop_all_for_m;)
    // for(int i=1;i<(PAT_LEN-1);)
     {
         
         //Stop immediately if another thread asked to stop all
        //if (stop_all_for_m)
           // return;
	 switch(d.p[i])
	 {
	  case 'a':// kill ONLY this thread
            if (next_li < d.PMM[ka][0]) {
                return;   // stops this thread only
            }

            // kill ALL threads for this m
            if (d.PMM[ka][0] == 999) {
                stop_all_for_m = true;
                return;
            }

            // Continue normal execution
            if (next_li == d.PMM[ka][0]) {
                ka++;
                li++;
                next_li = li + 1;
                count++;
                i++;
            }
            else
            ka++;

            break;
    case 'g':// kill ONLY this thread
            if (next_li < d.PMM[kg][1]) {
                return;   // stops this thread only
            }

            // kill ALL threads for this m
            if (d.PMM[kg][1] == 999) {
                stop_all_for_m = true;
                return;
            }

            // Continue normal execution
            if (next_li == d.PMM[kg][1]) {
                kg++;
                li++;
                next_li = li + 1;
                count++;
                i++;
            }
            else
            kg++;

            break;
    case 'c':// kill ONLY this thread
            if (next_li < d.PMM[kc][2]) {
                return;   // stops this thread only
            }

            // kill ALL threads for this m
            if (d.PMM[kc][2] == 999) {
                stop_all_for_m = true;
                return;
            }

            // Continue normal execution
            if (next_li == d.PMM[kc][2]) {
                kc++;
                li++;
                next_li = li + 1;
                count++;
                i++;
            }
            else
            kc++;

            break;
        case 't':// kill ONLY this thread
            if (next_li < d.PMM[kt][3]) {
                return;   // stops this thread only
            }

            // kill ALL threads for this m
            if (d.PMM[kt][3] == 999) {
                stop_all_for_m = true;
                return;
            }

            // Continue normal execution
            if (next_li == d.PMM[kt][3]) {
                kt++;
                li++;
                next_li = li + 1;
                count++;
                i++;
            }
            else
            kt++;

            break;
        default:cout<<"invalid \t\n";
			break;

        }
    }
     if(count==(PAT_LEN-1))
	 {
		flag=1;
			//cout<<"pattern found in the text"<<m+1<<" at the location "<<start_li<<start_li+1<<start_li+2<<"\n";
			{
        std::lock_guard<std::mutex> lock(plt_mutex[m]);
        PLT[m].push_back(start_li);   // ✅ now safe
    }
	 }
	 
}
void PLT_display(Data &d)
{
    cout << "Pattern Location Table (PLT):\n";
    for (int i = 0; i < PLT.size(); i++) {
        cout << "Sequence " << i+1 << ": ";
        if (PLT[i].empty()) {
            cout << "No match";
        } else {
            for (int loc : PLT[i]) {
                cout << loc << " ";
            }
        }
        cout << endl;
    }
    
   // Since pattern occurrences may be detected in arbitrary order, the pattern location list for each sequence is sorted prior to overlap analysis.”
    

for (int seq = 0; seq < PLT.size(); seq++)
{
    sort(PLT[seq].begin(), PLT[seq].end());
}

    
    // Density calculation
    for (int seq = 0; seq < PLT.size(); seq++)
{
    int noOverlappedchar = 0;

    if (PLT[seq].empty())
    {
        cout << "\nSequence " << seq << ": No match";
        continue;
    }

    // Access locations one by one
    for (int j = 1; j < PLT[seq].size(); j++)
    {
        int loc1 = PLT[seq][j - 1];
        int loc2 = PLT[seq][j];
        int diff = loc2 - loc1;

        if (diff < (PAT_LEN - 1))
        {
            noOverlappedchar += (PAT_LEN - 1) - diff;
        }
    }

    cout << "\nSequence " << seq
         << " overlapped characters = " << noOverlappedchar;

    // Density calculation
    float density =
       (float) ((PLT[seq].size() * (PAT_LEN - 1)) - noOverlappedchar)
        / (float)MAX_LEN;   // or text length

    cout << "\nSequence " << seq
         << " density = " << density << "\n";
}


}   
