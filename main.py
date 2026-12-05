import os
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from sort import sort_file
import argparse

class DownloadHandler(FileSystemEventHandler):
    def on_created(self, event):

        if event.is_directory:
            return
        
        filepath = event.src_path
        filename = os.path.basename(filepath)

        
        if filename.endswith('.crdownload') or filename.endswith('.tmp') or filename.endswith('.part'):
            return
        print(f"New file detected at {filepath}")

        time.sleep(0.5)
        sort_file(filepath)


def main():
    parser = argparse.ArgumentParser(description="Add directories to watch list.")
    parser.add_argument('-f', '--dir',nargs= '+', help="Add folder")
    args = parser.parse_args()

    event_handler = DownloadHandler()
    observer = Observer()

    for path in args.dir:
                if os.path.exists(path):
                    observer.schedule(event_handler, path, recursive=False) #Add to watchdog list and schedule the custom event for each
                    print(f"Watching {path}")
                else:
                    print(f"Skipped, directory not found")
    
    
    observer.start()
    print("Press CTRL + C to stop watching...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    print("\nStopped watching.")
    
    observer.join()
        
if __name__ == "__main__":
    main()
    

    
    
