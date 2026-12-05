import sys
from network_security.logging import logger

def error_message_detail(error, error_detail: sys):
    _, _, exc_tb = error_detail.exc_info() 
    file_name = exc_tb.tb_frame.f_code.co_filename #Navigates inside the traceback object (exc_tb) to extract the exact filename where the script crashed (e.g., data_ingestion.py).
    line_number = exc_tb.tb_lineno #Extracts the exact line number inside the script where the error was triggered.
    error_message = f"Error occurred in python script name [{file_name}] line number [{line_number}] error message [{str(error)}]"
    return error_message

class NetworkSecurityException(Exception):
    def __init__(self, error_message, error_detail: sys):
        super().__init__(error_message)
        self.error_message = error_message_detail(error_message, error_detail=error_detail)

    def __str__(self):
        return self.error_message


if __name__=="__main__":
    try:
        logger.logging.info("Enter the try block")
        a = 1/0
        print("This is invalid",a)
    except Exception as e:
        raise NetworkSecurityException(e,sys)