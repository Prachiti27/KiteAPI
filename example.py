from main import Kite


def global_middleware(request):
    print("this was executed before any route!")

kite = Kite(middlewares=[global_middleware])


def local_middleware(request):
    request.queries["channel"] = "youtube"

@kite.get("/users/{id}", middlewares=[local_middleware])
def get_users(req, res, id):
    print(req.queries)
    res.send(id)


@kite.route("/users")
class User:
    def __init__(self) -> None:
        pass
    
    def get(req, res):
        print(req.queries)
        res.send("HELLO I AM HERE")
    
    def post(req, res):
        res.render("example", {"name": "Rivaan", "message": "Hello there!"})

    def hello():
        pass


    