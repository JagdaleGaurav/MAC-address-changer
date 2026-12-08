#!/usr/bin/env python

import subprocess

import optparse

def get_arguments():

parser optparse. OptionParser()

parser.add_option ("-i","--interface", dest="interface", help="Interface to change its MAC address")

parser.add_option("-m","--mac", dest="new_mac", help="Enter the new mac address")

(options, arguments)=parser.parse_args()

if not options.interface:

parser.error("[+] please enter the Interface")

elif not options.new mac:

parser.error("[+]please enter the new MAC")

return options

def change mac(interface,new_mac):

print("[+] changing mac address of "+interface+ to "+new mac+" address")

subprocess.run(["ifconfig", interface, "down"],check=True)

subprocess.run(["ifconfig", interface, "hw", "ether", new_mac],check=True)

subprocess.run(["ifconfig", interface, "up"], check=True)

print("MAC address changed successfully to +new mac)

print("[+] Here u can see it: ")

subprocess.run(["ifconfig", interface), check=True)

options=get_arguments()

change_mac(options.interface,options.new_mac)
