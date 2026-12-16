import argparse
import json
from .assistant import Assistant
from .server import make_server
from .store import Store


def main(argv=None):
    p = argparse.ArgumentParser(prog="sapassist")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("analyze", help="analyser un texte de ticket")
    a.add_argument("text")
    s = sub.add_parser("serve", help="lancer l'API et le tableau de bord")
    s.add_argument("--port", type=int, default=8000)
    s.add_argument("--db", default="tickets.db")
    args = p.parse_args(argv)
    if args.cmd == "analyze":
        print(json.dumps(Assistant().analyze(args.text).to_dict(), ensure_ascii=False, indent=2))
    else:
        srv = make_server(Store(args.db), Assistant(), port=args.port)
        print(f"http://127.0.0.1:{args.port}")
        srv.serve_forever()


if __name__ == "__main__":
    main()
