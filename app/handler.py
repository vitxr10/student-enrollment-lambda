import json
import boto3
from boto3.dynamodb.conditions import Key, Attr


def lambda_handler(event, context):
    #print('iniciando lambda')
    dynamodb = boto3.resource('dynamodb', region_name='sa-east-1')
    table = dynamodb.Table('student-enrollment-db')

    #print('criou a table')
    # O body chega como string, convertemos para dict
    data = json.loads(event["body"])

    # Faz o insert no Dynamo
    table.put_item(Item=data)

    return {
        "statusCode": 201,
        "body": json.dumps({
            "message": "Aluno cadastrado com sucesso",
            "item": data
        })
    }