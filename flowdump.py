import csv, ijson, urllib2

def loadapikey(key='deepfield.key'):
    """Load api_key from file"""
    with open(key) as f:
        api_key = f.readline().rstrip()
    return api_key

def loadip(myfile='ip.csv'):
    """Iterate over IPs in file and load to a list.
    Defaults to ip.csv"""
    with open(myfile) as f:
        ips = f.read().splitlines()
    return ips
    
def flowquery( ips, timestamp='-15min:', api_key=loadapikey() ):
    """Returns columns, data tuple
    
    Queries Deepfield flowdump context for all flows related to ips passed in via list
    Currently returns all fields and defaults to last 15 minutes
    
    Args:
        ips: list of IP addresses
        timestamp: begin[:end], defaults to -15min:
    
    Returns:
        columns: list of header names
        data: nested list of results
        
    """
    columns = []
    data = []
    filename = 'temp_output.json'
    
    for ip in ips:
        for flow in ['src','dst']:
            url = 'https://internet2-2.deepfield.net/cube/flowdump.json?api_key=' + api_key + '&d=timestamp,addr.src,port.src,addr.dst,port.dst,protocol,tcpflags&s=timestamp(' + timestamp + ')&a=timestep(auto)&slice=addr.' + flow + '(' + str(ip) + ')'
            
            print 'Querying data for ' + ip + ' (' + flow + '), timestamp = ' + timestamp
            page = urllib2.urlopen(url)
            f = open(filename, 'w')
            f.write(page.read())
            f.close()
            
            if not columns:
                with open(filename) as f:
                    dimensions = ijson.items(f, 'meta_data.dimensions.item')
                    columns = list(dimensions)
                with open(filename) as f:
                    measures = ijson.items(f, 'meta_data.measures.item')
                    columns = columns + list(measures)

            with open(filename, 'r') as f:
                objects = ijson.items(f, 'cube.item')
                for row in objects:
                    selected_row = []
                    for item in columns:
                        selected_row.append(row[columns.index(item)])
                    data.append(selected_row)    
    return columns, data

def flowwrite(columns, data, myfile='output.csv'):
    """Writes columns, data to a csv file
    
    Args:
        columns: column header list
        data: data list
        myfile: name of output file.  defaults to output.csv
    
    Returns:
        writes csv file
        
    """
    with open(myfile,'wb') as f:
        wr = csv.writer(f, dialect='excel')
        wr.writerow(columns)
        wr.writerows(data)

def main(args):
    parser = argparse.ArgumentParser()
    parser.add_argument('-i','--ip', help='IP address to search for')
    parser.add_argument('-t','--timestamp', help='timestamp')
    parser.add_argument('-f','--file', help='File to read IPs from')
    parser.add_argument('-w','--write', help='File to write results to')
    args = parser.parse_args()
    ips = [args.ip]
    
if __name__ == '__main__':
    import sys, argparse
    main(sys.argv)
