
import logging


def get_logger(name):
    
    try:
        
        if not name:
            raise ValueError("Logger name cannot be empty")
        
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        
        logger = logging.getLogger(name)
        return logger
    
    except ValueError as e:
        print(f"Value error: {e}")
        raise
    
    except Exception as e:
        print(f"Error:{e}")
        raise
