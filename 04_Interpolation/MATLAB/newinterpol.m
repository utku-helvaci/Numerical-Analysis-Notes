function newinterpol(x)

% Divided_Difference table for constructing Newton Polynomial pk(x)
% By Newton approximation
% 
% x is the points of the function(i.e x=[x1, x2, ..., xk]) where the
% function should be defined in funcx.m
%
% 2011, Fato? B. Rizaner
%

n=length(x);
y=funcx(x);

f(1,:)=y;

for k=1:n-1,
    
    for j=1:n-k,
        f(k+1,j)=(f(k,j+1)-f(k,j))/(x(j+k)-x(j));
    end;

end;

for k=1:n,
    
    fi(k:n,k)=f(k,1:n-k+1)';

end;

fx=[x', fi];

disp('Divided-Difference Table');
disp(num2str(fx))





