#!/usr/bin/env python3
import sys
import datetime
def main():
   print("Hello from Jenkins 👋")
   print(f"Current time: {datetime.datetime.now()}")
   print(f"Arguments passed: {sys.argv[1:]}")
if __name__ == "__main__":
   main()
