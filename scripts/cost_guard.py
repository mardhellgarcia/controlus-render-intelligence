#!/usr/bin/env python3
"""Offline estimator; never makes network requests."""
import argparse, json
from decimal import Decimal, InvalidOperation

def dec(x):
    try:
        d=Decimal(x)
        if not d.is_finite() or d<0: raise ValueError()
        return d
    except (InvalidOperation, ValueError):
        raise argparse.ArgumentTypeError("Informe número finito não negativo")

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--mode', choices=['free','economic','professional'],default='free')
    p.add_argument('--provider', choices=['native','free-external','external'],required=True)
    p.add_argument('--count',type=int,default=1)
    p.add_argument('--usd-per-call',type=dec)
    p.add_argument('--fx',type=dec,default=Decimal('5.50'))
    p.add_argument('--budget-brl',type=dec,default=Decimal(0))
    p.add_argument('--confirmed-included',action='store_true')
    p.add_argument('--external-transfer-approved',action='store_true')
    p.add_argument('--approved',action='store_true')
    a=p.parse_args()
    if a.count<1 or a.fx<=0: p.error("count e fx precisam ser positivos")
    cost=None if a.usd_per_call is None else a.usd_per_call*a.count*a.fx
    if a.provider in ('native','free-external'):
        ok=a.confirmed_included and (a.provider=='native' or a.external_transfer_approved) and (cost is None or cost==0)
        reason='franquia confirmada por operador; sujeito à quota' if ok else 'confirmar gratuidade e autorização de transferência externa'
        if ok: cost=Decimal(0)
    else:
        ok=a.mode!='free' and a.approved and a.external_transfer_approved and cost is not None and cost>0 and cost<=a.budget_brl
        reason='orçamento aprovado offline; nenhuma chamada efetuada' if ok else 'bloqueado: modo, preço, orçamento, autorização e transferência devem ser confirmados'
    print(json.dumps({'allowed':ok,'mode':a.mode,'provider':a.provider,'estimated_brl':None if cost is None else str(cost.quantize(Decimal('0.01'))),'reason':reason,'api_called':False},ensure_ascii=False))
    return 0 if ok else 3
if __name__=='__main__': raise SystemExit(main())
