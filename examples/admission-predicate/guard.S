/* x86-64 SysV ABI, GNU assembler. Pure admission decision, no network or keys.
 * int pg_admit(unsigned known, unsigned authenticated, unsigned authority,
 *              unsigned live, uint64_t expected, uint64_t received);
 * 0 accept information only; 1 relationship; 2 authentication; 3 authority;
 * 4 liveness; 5 sequence; 6 sequence exhausted. Flags must equal 1.
 */
.text
.globl pg_admit
.type pg_admit,@function
pg_admit:
 mov $1,%eax
 cmp $1,%edi
 jne .Ldone
 mov $2,%eax
 cmp $1,%esi
 jne .Ldone
 mov $3,%eax
 cmp $1,%edx
 jne .Ldone
 mov $4,%eax
 cmp $1,%ecx
 jne .Ldone
 mov $5,%eax
 cmp %r8,%r9
 jne .Ldone
 mov $6,%eax
 cmp $-1,%r8
 je .Ldone
 xor %eax,%eax
.Ldone:
 ret
.size pg_admit,.-pg_admit
.section .note.GNU-stack,"",@progbits
