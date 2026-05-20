from pydantic import BaseModel
from typing import Optional



class ProcessReaquest(BaseModel):

    file_id : str =None
    chunck_size: Optional[int] = 100 # we made it optional  because user maybe will not send it 
    overlap : Optional[int]  = 20
    do_reset   : Optional[int] = 0 # its a boolean but we deal with it by numbers i like it 
    
