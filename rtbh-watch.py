#!/usr/bin/env python

import csv
import subprocess

def birdquery( comms, myfile='routes.csv' ):
	query = 'show route where (' + comms + ')~bgp_community'
	route = subprocess.Popen((['sudo','birdc','-r',query]), stdout=subprocess.PIPE)
	output = subprocess.Popen(('sed', 's| \* | |g'), stdin=route.stdout, stdout=subprocess.PIPE)
	output2 = subprocess.Popen(('grep','unreachable'), stdin=output.stdout, stdout=subprocess.PIPE)
	final = subprocess.check_output(('tr','-s','[:blank:]',','), stdin=output2.stdout)
	f = open(myfile, 'w')
	f.write(final)
	f.close()

	with open(myfile, 'rb') as f:
		reader = csv.reader(f)
		for row in reader:
			if row[0] != '':
				print row[0], row[7]
              
if __name__ == '__main__':
	birdquery('11537,911')
