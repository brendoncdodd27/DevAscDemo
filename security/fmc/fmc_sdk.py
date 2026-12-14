#!/usr/bin/env python3

import fmcapi
import json
import sys
from getpass import getpass

def main():
    host = "fmcrestapisandbox.cisco.com"
    username = 'brendonc'
    password = getpass()

    try:
        with fmcapi.FMC(
                host = host,
                username = username,
                password = password,
                autodeploy = False,
                file_logging = False
                ) as fmc:
            devices = fmcapi.DeviceRecords(fmc=fmc)
            device_list = devices.get()
            if device_list:
                print("Devices:")
                print(json.dumps(device_list, indent=2))
    except Exception as e:
        print(f"ERROR: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()
