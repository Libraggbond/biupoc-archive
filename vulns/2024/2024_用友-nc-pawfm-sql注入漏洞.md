---
title: 用友 NC PaWfm SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2024-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kR6-2bBXpIuN8O2E9VVSw0KVcve3vkMfRduZONKLL2_eL0aKhGsiG_2rfBur2rLiMgfhi5Q8UHk
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6700.html
- https://github.com/zan8in/wy876-POC
- https://gitee.com/hxyue/POC1
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-nc-PaWfm-sqli.yaml
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
---

# 用友 NC PaWfm SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kR6-2bBXpIuN8O2E9VVSw0KVcve3vkMfRduZONKLL2_eL0aKhGsiG_2rfBur2rLiMgfhi5Q8UHk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2024-04-29
- **PoC 状态**：Not yet public

## 描述

用友 NC /portal/pt/PaWfm/open接口的proDefPK参数实现sql注入，从而窃取服务器的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E6%8E%A5%E5%8F%A3PaWfm%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6700.html
- https://github.com/zan8in/wy876-POC
- https://gitee.com/hxyue/POC1
- https://github.com/Co5mos/nuclei-tps/blob/main/http/vulnerabilities/yonyou/yonyou-nc-PaWfm-sqli.yaml
- https://www.scribd.com/document/870380103/2025-Attack-Defense-Vulnerability-List
