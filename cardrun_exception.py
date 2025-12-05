#!/usr/bin/env python

""" Process a set of credit card transactions given a file and read in as strings. A log file tracks the processing"""

import types

def safe_float(object):
    """ safe version of float """
    try:
        retval = float(object)
    except (ValueError, TypeError):
        retval = 'argument must be number or numeric string'
    return retval

def main():
    """ Handles all the data processing """
    log = open('cardlog.txt', 'w')
    try:
        ccfile = open('carddata.txt', 'r')
    except IOError:
        log.write('no tnx this month\n')
        log.close()
        return 
    
    txns = ccfile.readlines()
    ccfile.close()
    total = 0.00
    log.write('account log:\n')

    for each_tnx in txns:
        result = safe_float(each_tnx)
        if float(result):
            total += result
        else:
            log.write(f'ignore: {result}')
    print(f'{total} (new balance)')
    log.close()


if __name__ == '__main__':
    main()