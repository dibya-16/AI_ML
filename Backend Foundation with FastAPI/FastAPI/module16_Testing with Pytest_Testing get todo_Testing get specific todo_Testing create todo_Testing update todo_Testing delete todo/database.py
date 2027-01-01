# fastAPI er sathe database connect korte ekta ORM(Object-Relational Mapper or Mapping) laage.eta hocche sqlalchemy
# pip install sqlalchemy
# SQLite Database use for small or medium project whereas MYSQL and PostgreSQL Databse use for large project
# pip insatll pymysql (use to connect with MySQL)
# amra http://127.0.0.1:8000/docs FastAPI docs(fastAPI-Swagger UI) ah data handle kori..but eta amra Postman diyeu korte pari. and Postman diye API test o kora jay
# pip install alembic (alembic column add and others kaaj kore.jeta sudhu model file ah giye ekta new column add korte chaile hoito nah.but alembic ah column add upgrade ah likhe then model ah new column dile kaj korbe tokhon)
#alembic init alembic (initialize alembic.init er por alembic name same rakhsi.onno naam o rakhte partam.eta dile alembic naame file create hobe)
# settings (alembic er version er bhitor j env file ache oikhane amader model name jeta models naame save kora ache oita add korbo r ekta condition dewa ache..oita rakhbo nah, and abelic.ini file ah giye amra amader database url tah dibo
# alembic revision -m "phone number column adding for our users table" (ei naame alebic er version er bhitor bhiote ekta file cretae hobe.oikhnaei shob column add in upgrade delete in downgrade korte parbo)
# alembic upgrade d17710413fb2(revision file id) (eta diye terminal ah enter korle then update column database ah show korbe)
# alembic downgrade -1 (ekhane kono column downgrade means delete korte chaile korte parbo.eta terminal ah run korar aage then jekhane jekhane oi column tah likhecilam oigulau shoraia felte hobe.like ami auth file ah phone number add korechilam)
#pip freeze > requirements.txt (eibhabe ei file tah create korbo. then jah jah install korsi oigula likhbo)
# amra sqlite database diye deploy korar jonno project github ah upload korar por render website ah giye project deploy korbo. then live hobe..live link pabo
# amra postgresql database diye deploy korar jonno  aage supabase website ah kaaj ache.supabase ah project create er shomoy password tah mone rakhte hobe.then project create hole direct ah click korbo then session polar select, then type hobe URI.oikhan theke URL create kore code ah boshate hobe.then github ah code push korar por render diyei deploy korbo.then project live hobe.live link pabo render thekei.

#pip install pytest (unit testing kore) and pytest run korte command diteh hoy just pytest in terminal. and amra test er jonno shob folder,file, function name test likhe start korte hobe.then underscore diye onno naam
#pip install httpx. also for testing



from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:Dibya6134@localhost/ToDoApplicationDatabase' #ekhane supabase ah j URL tah create hobe oi URL tah dibo.

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()

