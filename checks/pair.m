% Direct Hermitian diagonalization in the full occupation basis, in units
% with a single particle energy of 1/2. Bit p is the first member of a pair.
clear;
ann = zeros(256);
for a = 0:255
    for j = 0:3
        mask = bitshift(3,2*j);
        if bitand(a,mask) == mask
            ann(a-mask+1,a+1) = 1;
        end
    end
end
number=sum(dec2bin(0:255,8)=='1',2);
Hamiltonian=diag(number)/2-ann'*ann;
energies=sort(eig(Hamiltonian));
assert(max(abs(energies(1:4)-[-4;-3;-3;-1.5])) < 1e-10);
% Order the internal index last. Isospin rotations preserve the skew form.
eps2=[0 1;-1 0];
singlet=kron(blkdiag(eps2,eps2),eps2);
assert(isequal(singlet-singlet.',zeros(8)));
[xmin,minimum]=fminbnd(@(x)x.^2/4+.5-hypot(.5,x),0,4,optimset('TolX',1e-12));
assert(abs(xmin-sqrt(15)/2)<1e-6 && abs(minimum+9/16)<1e-12);
fprintf('T2 T4 T5 singlet zero, amplitude %.9f, minimum %.9f, levels %.2f %.2f %.2f %.2f\n',xmin,minimum,energies(1:4));
