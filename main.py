import threading
import datetime


MAX_LENGTH = 20
samples = []
lock = threading.Lock()
stop_event = threading.Event()
def run_status_command():
    with lock:
        if len(samples) >= 1:
            print(f"The samples array: {samples}\n")
            print(f"Latest system information sample: {samples[-1]}\n")
            print(f"Amount of saved samples: {len(samples)}\n")
        else:
            print("Samples array is empty")



def run_clear_command():
    with lock:
        samples.clear()

    print("samples list cleared successfully")

def run_exit_command():
    stop_event.set()

    print("stopped tracking")

def analyze_command(command):
    match command.lower():
        case "status":
            run_status_command()
        case "clear":
            run_clear_command()
        case "exit":
            run_exit_command()
        case _:
            print("unknown command")
def request_command():

    while not stop_event.is_set():
        try:
            command = input("Please enter the command you would like to execute: ")
            analyze_command(command)
        except KeyboardInterrupt:
            print("Error: keyboard interruption ")
            run_exit_command()
            break
        except EOFError:
            print("Error: End of file reached")
            run_exit_command()
            break
        except Exception as e:
            print(e)
            run_exit_command()
            break



def get_information():
    while not stop_event.is_set():
        with lock:
            if len(samples) <MAX_LENGTH:
                samples.append(datetime.datetime.now())
            else:
                del samples[0]
                samples.append(datetime.datetime.now())
        stop_event.wait(timeout=2)



def main():
    get_command_thread = threading.Thread(target=request_command)
    info_gather_thread = threading.Thread(target= get_information)

    get_command_thread.start()
    info_gather_thread.start()

    info_gather_thread.join()
    get_command_thread.join()
    print(samples)

if __name__ == "__main__":
    main()
