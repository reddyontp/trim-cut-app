import inspect
import logging

import pytest


@pytest.mark.usefixtures("invokebrowser")
class BaseClass:

    def getlogger(self):
        loggername=inspect.stack()[1] [3]  #please see the logic of this line below
        #inspect.stack() is like a list that shows who is calling whom — like a call history on your phone.

        #[1] means:
        #Go to the previous caller (the person who called you).

        #  [3] means:
        #Tell me the name of that caller.

        logger=logging.getLogger(loggername)  # here creating log file (logger) for respective testcase( loggername)
        filehandler=logging.FileHandler("trimNcut.log")
        formatter=logging.Formatter("%(asctime)s:%(levelname)s:%(name)s:%(message)s")
        filehandler.setFormatter(formatter)
        logger.addHandler(filehandler)   #Think of a logger as a person writing a diary.
                                        #By default, they don't know where to write—on paper, a whiteboard, or a file?
                                        # addHandler(filehandler) tells them "Write in this file!" 📄
        logger.setLevel(logging.INFO)
        return logger


