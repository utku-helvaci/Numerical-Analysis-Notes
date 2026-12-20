function Leastsquare(X,Y);

% X is the 1xN abscissa vector
% Y is the 1xN ordinate vector
% A is the coefficient of x in Ax+B  
% B is the constant coefficient in Ax+B


N=length(X);
Xmean=0;
    for k=1:N;
    Xmean=Xmean+X(k);
    end
    Xmean=Xmean/N;
  

Ymean=0;
   for k=1:N;
    Ymean=Ymean+Y(k);
   end
   
    Ymean=Ymean/N;
     sumX=0;
    for k=1:N;
    sumX=sumX+[X(k)-Xmean]^2;
    end
    
sumXY=0;
for k=1:N;
    sumXY=sumXY+[X(k)-Xmean]*[Y(k)-Ymean];
    
end

A=sumXY/sumX;
B=Ymean-A*Xmean;

disp(' ')

disp(['Least-square Line coefficients are :',' ', 'A=',' ',num2str(A),'  ', 'B=',' ',num2str(B),'  ']);


 