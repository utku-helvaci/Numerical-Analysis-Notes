function trapezoidal(a,b,M)
%Inputs: a and b are upper and lower limits of integration 
%        M is the number of subintervals
%Output: s is the Simpson rule sum 
h=(b-a)/(M);
s=0;
for k=1:(M-1)
    x=a+h*k;
    s=s+f(x);
end
s=h*(f(a)+f(b))/2+h*s;

disp(' ')
disp(['The approximation integral of f(x) is ',' ', num2str(s)])
