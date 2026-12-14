"""Invoke privately using AWS CLI credentials; no public API or real PII."""
import json, os, hashlib
import boto3

def handler(event, context):
    s3=boto3.client('s3'); table=boto3.resource('dynamodb').Table(os.environ['TABLE'])
    key=event.get('key','customers.jsonl'); lo=int(event.get('start',1)); hi=int(event.get('end',2000))
    if not (1<=lo<=hi<=10000 and hi-lo<2000): raise ValueError('Invalid wave')
    raw=s3.get_object(Bucket=os.environ['BUCKET'],Key=key)['Body'].read().decode()
    rows=[json.loads(x) for x in raw.splitlines() if x]; rows=sorted((x for x in rows if lo<=x['id']<=hi),key=lambda x:x['id'])
    if [r['id'] for r in rows]!=list(range(lo,hi+1)): raise ValueError('Missing or duplicate source IDs')
    with table.batch_writer() as batch:
        for row in rows: batch.put_item(Item=row)
    def canonical(r): return [int(r['id']),r['name'],r['region'],r['tier'],int(r['balance_cents'])]
    actual=[]; client=boto3.client('dynamodb'); from boto3.dynamodb.types import TypeDeserializer
    deser=TypeDeserializer()
    for i in range(0,len(rows),100):
        pending={os.environ['TABLE']:{'Keys':[{'id':{'N':str(r['id'])}} for r in rows[i:i+100]],'ConsistentRead':True}}
        import time
        for attempt in range(8):
            result=client.batch_get_item(RequestItems=pending); actual.extend({k:deser.deserialize(v) for k,v in x.items()} for x in result['Responses'].get(os.environ['TABLE'],[])); pending=result.get('UnprocessedKeys',{})
            if not pending: break
            time.sleep(min(2,.1*2**attempt))
        if pending: raise RuntimeError('Incomplete readback')
    actual.sort(key=lambda x:x['id']); a=[canonical(r) for r in rows]; b=[canonical(r) for r in actual]
    if a!=b: raise RuntimeError('Data reconciliation failed')
    return {'start':lo,'end':hi,'verified':True,'count':len(b),'sha256':hashlib.sha256(json.dumps(b,separators=(',',':')).encode()).hexdigest()}
