---
title: 九思OA weixin_Wxxzs XXE漏洞
cve: ''
severity: 中危
type: XXE
vendor: 九思
product: 九思OA
published: '2024-11-22 18:15:27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eMtp9XKDf_QM5inh2pvEOAH8Zz9cfvtYTek6dk6ee-IlvpgzLh48PQDKzdbJ8mlu9GSJL9oufPg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3WebServiceProxy%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6705.html
- https://github.com/szjr123/JiusiOAExploitTool
- http://download.csdn.net/blog/column/12769155/141469072
---

# 九思OA weixin_Wxxzs XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eMtp9XKDf_QM5inh2pvEOAH8Zz9cfvtYTek6dk6ee-IlvpgzLh48PQDKzdbJ8mlu9GSJL9oufPg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：九思OA
- **收录日期**：2024-11-22 18:15:27
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3WebServiceProxy%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-6705.html
- https://github.com/szjr123/JiusiOAExploitTool
- http://download.csdn.net/blog/column/12769155/141469072
