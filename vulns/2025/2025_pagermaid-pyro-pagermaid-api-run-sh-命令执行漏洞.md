---
title: PagerMaid-Pyro /pagermaid/api/run_sh 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行
vendor: ''
product: PagerMaid
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ujKbD_OHBNMMV-3x1NzOEqTkr42YBUSK0THezRW-bL0ry-88r9quF1h1XNQRoFosmifkriY17O8NiP0bbZ6KqJSoIJwOLaPvjWabuwY
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/PagerMaid-Pyro%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/PagerMaid-Pyro%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Frun_sh%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://www.gm7.org/archives/32778
---

# PagerMaid-Pyro /pagermaid/api/run_sh 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ujKbD_OHBNMMV-3x1NzOEqTkr42YBUSK0THezRW-bL0ry-88r9quF1h1XNQRoFosmifkriY17O8NiP0bbZ6KqJSoIJwOLaPvjWabuwY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行
- **影响产品**：PagerMaid
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

PagerMaid-Pyro&nbsp;是一个开源的&nbsp;Telegram&nbsp;人形自走&nbsp;Bot&nbsp;方案。当PagerMaid-Pyro未设置&nbsp;WEB_SECRET_KEY&nbsp;的情况下存在命令注入漏洞，允许远程攻击者通过未验证的HTTP请求执行任意命令。攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/PagerMaid-Pyro%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/PagerMaid-Pyro%E5%90%8E%E5%8F%B0%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Frun_sh%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://www.gm7.org/archives/32778
