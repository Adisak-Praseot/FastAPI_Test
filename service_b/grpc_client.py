import grpc

import user_pb2
import user_pb2_grpc

# Create a function to fetch user details from Service A
def get_user_info(user_id: int):
    # Connect to the gRPC server
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = user_pb2_grpc.UserServiceStub(channel)
        
        request = user_pb2.UserRequest(user_id=user_id)
        try:
            response = stub.GetUser(request)
            return {
                "user_name": response.user_name,
                "email": response.email,
                "is_active": response.is_active
            }
        except grpc.RpcError as e:
            return {"error": e.details()}