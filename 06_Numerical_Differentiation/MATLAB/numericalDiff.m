function numericalDiff(h,x0)
syms x
m1 = diff(f(x));
ind = input(['Enter: ',...
       '\n 1 for Farward Differentiation (1st Derivative).',...
       '\n 2 for Backward Differentiation (1st Derivative).',...
       '\n 3 for Central Differentiation (1st Derivative).',...
       '\n 4 for higher order Differentiation (2nd Derivative). ']);
if isempty(ind)
    disp('Incorrect Choice. Please run the program again.');
else
    if ind ~= 1 && ind ~= 2 && ind ~= 3 && ind ~= 4
        disp('Incorrect Choice. Please run the program again.');
    else
        if ind == 1
           q1 = eval(subs(m1,x,x0)); 
           m2 = (f(x+h)-f(x))/h;
           q2 = eval(subs(m2,x,x0));
           disp(' ');
           disp('First order Farward difference shceme for 1st derivative');
           disp(['The Exact solution is ',' ', num2str(q1)]);
           disp(['The Approximate solution is ',' ', num2str(q2)]);
           disp(['The Error is ',' ', num2str(abs(q1-q2))]);
        end
        if ind == 2
           q1 = eval(subs(m1,x,x0)); 
           m2 = (f(x)-f(x-h))/h;
           q2 = eval(subs(m2,x,x0));
           disp(' ');
           disp('First order Backward difference shceme for 1st derivative');
           disp(['The Exact solution is ',' ', num2str(q1)]);
           disp(['The Approximate solution is ',' ', num2str(q2)]);
           disp(['The Error is ',' ', num2str(abs(q1-q2))]);
        end
        if ind == 3
           q1 = eval(subs(m1,x,x0)); 
           m2 = ((f(x+h))-(f(x-h)))/(2*h);
           q2 = eval(subs(m2,x,x0));
           disp(' ');
           disp('Second order central difference shceme for 1st derivative');
           disp(['The Exact solution is ',' ', num2str(q1)]);
           disp(['The Approximate solution is ',' ', num2str(q2)]);
           disp(['The Error is ',' ', num2str(abs(q1-q2))]);
        end
        if ind == 4
           m1 = diff(f(x),2);
           q1 = eval(subs(m1,x,x0)); 
           m2 = ((f(x+h))+(f(x-h))-(2*f(x)))/(h^2);
           q2 = eval(subs(m2,x,x0));
           disp(' ');
           disp('Second order difference shceme for 2nd derivative');
           disp(['The Exact solution is ',' ', num2str(q1)]);
           disp(['The Approximate solution is ',' ', num2str(q2)]);
           disp(['The Error is ',' ', num2str(abs(q1-q2))]);
        end
    end
end
