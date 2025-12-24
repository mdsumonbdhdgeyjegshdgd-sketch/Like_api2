def handler(request):
    uid = request.args.get("uid")
    server = request.args.get("server_name")

    if not uid or not server:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "application/json"},
            "body": '{"status":"error","message":"uid and server_name required"}'
        }

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": f'{{"status":"success","message":"LIKE SENT for UID {uid} on server {server.upper()}"}}'
    }