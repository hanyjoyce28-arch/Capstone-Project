def predict(d):
 cf=d['income']+d['receivables']-d['expenses']-d['payables']
 return {'cash_flow':cf}
