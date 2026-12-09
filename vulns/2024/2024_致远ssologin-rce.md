---
title: 致远SSOLogin RCE
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Gin
published: '2024-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/D0moY7mUKprgNlOFyrFSSlzPWbmu8f7q4Q3hfrNqOBi9PKLjQrLsTWfP
references:
- https://www.ddpoc.com/DVB-2024-7502.html
---

# 致远SSOLogin RCE

> 数据来源：[BiuPoC](https://poc.biu.life/ti/D0moY7mUKprgNlOFyrFSSlzPWbmu8f7q4Q3hfrNqOBi9PKLjQrLsTWfP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Gin
- **收录日期**：2024-07-16
- **PoC 状态**：Not yet public

## 描述

致远A8 是北京致远互联软件股份有限公司旗下一款企业数字化协同运营中台。致远oa 构造特殊payload通过/login/sso可进入到后台，配合后台漏洞攻击者可以利用该漏洞在服务器上执行恶意代码控制整个服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7502.html
