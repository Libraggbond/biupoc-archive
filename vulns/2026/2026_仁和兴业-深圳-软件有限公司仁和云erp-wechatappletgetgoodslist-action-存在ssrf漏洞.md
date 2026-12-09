---
title: 仁和兴业（深圳）软件有限公司仁和云ERP weChatAppletgetGoodsList.action 存在SSRF漏洞
cve: ''
severity: 中危
type: SSRF
vendor: ''
product: ''
published: '2026-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mm3NJM7P0e4BKd1dE_ryV4XsO_PTHddjuP5H3iIupHUQU5GXrnHkReAEKz1MFMto1L1rLmxWM_7q1GM4gbp77rs4QTV7d-FbTtxtWH8_YyGvFN0NzIf7O0ciJwVFR3xnrKLPfhwhS-b76ztnIBxntleo2ishJg6lnOfak0nxHypDJg
references:
- https://www.ddpoc.com/DVB-2026-11686.html
---

# 仁和兴业（深圳）软件有限公司仁和云ERP weChatAppletgetGoodsList.action 存在SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mm3NJM7P0e4BKd1dE_ryV4XsO_PTHddjuP5H3iIupHUQU5GXrnHkReAEKz1MFMto1L1rLmxWM_7q1GM4gbp77rs4QTV7d-FbTtxtWH8_YyGvFN0NzIf7O0ciJwVFR3xnrKLPfhwhS-b76ztnIBxntleo2ishJg6lnOfak0nxHypDJg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **收录日期**：2026-08-26
- **PoC 状态**：Not yet public

## 描述

Renhxy ERP（仁和云ERP）的 /weChatAppletgetGoodsList.action接口存在服务端请求伪造（SSRF）漏洞。攻击者可在未授权情况下指定任意 URL，由服务端发起内部 HTTP 请求，可用于探测内网或读取本地资源。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11686.html
