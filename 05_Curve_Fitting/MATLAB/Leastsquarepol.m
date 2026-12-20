function Leastsquarepol(X,Y,M)

% X is the 1xN abscissa vector
% Y is the 1xN ordinate vector
% M is the degree of the least-squares polynomial
%
% Fato? B. Rizaner, 2011


N=length(X);
B=zeros(1:M+1);
F=zeros(N,M+1);

%Fill the columns of F with the powers of X

for k=1:M+1
    F(:,k)=X'.^(k-1);
end

A=F'*F;
B=F'*Y';
C=A\B;
C=flipud(C);
disp(' ')

fprintf('The least-squares parabola is:\n');
fprintf('y = ');

cnt=0;
for k=M:-1:0,
    
    cnt=cnt+1;
    if k>1
    fprintf('(%f)x^%d + ',C(cnt),k);
    elseif k==1,
    fprintf('(%f)x + ',C(cnt));
    elseif k==0,
    fprintf('(%f) \n\n ',C(cnt));
    end;
            
end;




 