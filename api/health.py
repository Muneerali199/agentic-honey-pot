import json

def handler(event, context):
    """
    Vercel serverless function handler for health check
    """
    try:
        # Parse HTTP method
        http_method = event.get('httpMethod', '').upper()
        
        # Handle OPTIONS request for CORS
        if http_method == 'OPTIONS':
            return {
                "statusCode": 200,
                "headers": {
                    "Access-Control-Allow-Origin": "*",
                    "Access-Control-Allow-Methods": "GET, OPTIONS",
                    "Access-Control-Allow-Headers": "Content-Type"
                },
                "body": ""
            }
        
        # Only allow GET requests to the health endpoint
        if http_method != 'GET':
            return {
                "statusCode": 405,
                "headers": {
                    "Content-Type": "application/json"
                },
                "body": json.dumps({"error": "Method not allowed"})
            }
        
        # Return health status
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({"status": "healthy"})
        }
        
    except Exception as e:
        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({"error": f"Internal server error: {str(e)}"})
        }