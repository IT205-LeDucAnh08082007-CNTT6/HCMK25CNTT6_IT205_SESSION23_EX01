import os
import logging

logging.basicConfig(
    filemode= "a",
    format= "[%(levelname)s] %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

def create_log_dir(dir_name):
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
        logger.info("Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
    else:
        logger.info("Hệ thống log lưu trữ hành trình đã tồn tại.")
