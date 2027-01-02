#!/bin/bash
# pr.sh shots... : probe shots on three workers
rm -f ../st/p?;a=();b=();c=();n=0;for i in "$@";do case $((n%3)) in 0)a+=($i);;1)b+=($i);;2)c+=($i);;esac;n=$((n+1));done
IFS=,;timeout 560 node rep.mjs probe 90 "${a[*]}" > ../st/p0 2>&1 & IFS=,;[ ${#b[*]} -gt 0 ] && timeout 560 node rep.mjs probe 90 "${b[*]}" > ../st/p1 2>&1 & IFS=,;[ ${#c[*]} -gt 0 ] && timeout 560 node rep.mjs probe 90 "${c[*]}" > ../st/p2 2>&1 & wait;unset IFS
grep -hE "^P |ERR|Error" ../st/p? | sort -s -k2,2n | cut -c1-330
