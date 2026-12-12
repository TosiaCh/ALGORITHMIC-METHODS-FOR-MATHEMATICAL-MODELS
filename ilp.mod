/*********************************************
 * OPL 22.2.0.0 Model
 * Author: tosiachwala
 * Creation Date: Dec 4, 2026 at 4:46:43 PM
 *********************************************/
int N=...;
int T=...;
int L=...;
int U=...;

range l = 1..N;
range s =0..N;

int E[i in l]=...;
int P[i in l]=...;

dvar boolean x_i[i in s];
dvar int y_i[i in l];

execute PARAMS {
    cplex.tilim = 1800;
}

//objective function
minimize sum(i in l) x_i[i]* E[i];

subject to{
  
  x_i[0]==0;
  //constraint 1
  0 >= T - sum(i in l) x_i[i] * P[i]; 
	
	//switch state
	forall (i in l){
	  y_i[i]== x_i[i] - x_i[i-1]; 
	}
	//lower bound
	forall(i in 1..(N-L+1)){
	  sum(j in 0..(L-1)) x_i[i+j]>= L * y_i[i];
	}
	//upper bound
	forall(i in 1..(N-U)){
	  sum(j in 0..U) x_i[i+j]<=U;
	  }
	
	forall(i in (N-L+2)..N){
	  y_i[i] <= 0;
	}
	 
}

execute {
    var f = new IloOplOutputFile("output.sol");
    var start = 0;

    for (var i = 1; i <= N; i++) {
        if (y_i[i] == 1) {
            start = i;
        }

        if (y_i[i] == -1) {
            f.writeln(start, " ", i - 1);
        }
    }

    //last interval if machine is ON
    if (x_i[N] == 1) {
        f.writeln(start, " ", N);
    }

    f.close();
}

