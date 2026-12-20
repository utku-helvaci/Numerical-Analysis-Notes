function simpson(a,b,M)
%Inputs: a and b are upper and lower limits of integration 
%        M is the number of subintervals
%Output: s is the Simpson rule sum 
h=(b-a)/(2*M);
s1=0;
s2=0;
for k=1:M
    x=a+h*(2*k-1);
    s1=s1+f(x);
end
for k=1:(M-1)
     x=a+h*2*k;
     s2=s2+f(x);
end
s=h*(f(a)+f(b)+4*s1+2*s2)/3;

disp(' ')
disp(['The approximation integral of f(x) is ',' ', num2str(s)])
