---
title: 东胜物流软件 GetMblIsRepeat 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 东胜
product: 东胜物流软件GetMblIsRepeat
published: '2026-03-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RffSJVplVYhGUiFdfQB9tzH6gl3G6Ed24Ylr-_-bNbzZ8HBVNMaVhrKNpIoLDwP65juIBnuSjeIuclRPKLSmgEc3LJ9z8_SajL_rc15-rVDstQ
references:
- https://ddpoc.com/DVB-2026-10999.html
- https://mrxn.net/jswz/dongsheng-MsOpSeaeController-sqli.html
- https://poc.shuziguanxing.com/
- https://www.ddpoc.com/DVB-2026-10994.html
- https://ddpoc.com/DVB-2026-10879.html
---

# 东胜物流软件 GetMblIsRepeat 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RffSJVplVYhGUiFdfQB9tzH6gl3G6Ed24Ylr-_-bNbzZ8HBVNMaVhrKNpIoLDwP65juIBnuSjeIuclRPKLSmgEc3LJ9z8_SajL_rc15-rVDstQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：东胜物流软件GetMblIsRepeat
- **收录日期**：2026-03-23
- **PoC 状态**：Not yet public

## 描述

东胜物流管理软件 GetMblIsRepeat 接口存在SQL注入漏洞，未经身份验证的远程攻击者可以利用SQL注入漏洞获取数据库中的信息，甚至获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2026-10999.html
- https://mrxn.net/jswz/dongsheng-MsOpSeaeController-sqli.html
- https://poc.shuziguanxing.com/
- https://www.ddpoc.com/DVB-2026-10994.html
- https://ddpoc.com/DVB-2026-10879.html
