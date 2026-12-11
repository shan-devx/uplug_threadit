import p2p_uplug as p2p
import app

p2p.Log.init("log.txt")
db = p2p.Database()
user = p2p.UserManager()
transport = p2p.TransportManager(db)
payload = p2p.PayloadManager(db, transport, user)

app = app.App(db, user, payload)
app.mainloop()
