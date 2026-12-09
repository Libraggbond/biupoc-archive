---
title: 亿赛通电子文档安全管理系统 WorkFlowAction SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2025-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WhWNp-OcHBIx8-wqeyJNpGafGcmMn4Fb1x92XyGZ4QJ3IaTf26fTRFp7Ap9VIyrF-EAMLWz6iGErC8OlaFoz1ISOyoehtWNO3He8nFnCs3agPScpVX19YSvUTyc8WwnG2Q
references:
- https://www.yingjikeji.cn/sys-nd/714.html
- https://www.ddpoc.com/DVB-2024-8625.html
- https://mrxn.net/jswz/esafenet-WorkFlowAction-sqli-2.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://wiki.shikangsi.com/post/5931/
- https://mrxn.net/jswz/page/15
---

# 亿赛通电子文档安全管理系统 WorkFlowAction SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WhWNp-OcHBIx8-wqeyJNpGafGcmMn4Fb1x92XyGZ4QJ3IaTf26fTRFp7Ap9VIyrF-EAMLWz6iGErC8OlaFoz1ISOyoehtWNO3He8nFnCs3agPScpVX19YSvUTyc8WwnG2Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2025-07-24
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统的WorkFlowAction接口存在SQL注入漏洞。攻击者可以通过构造特定的POST请求，在flowId参数中注入恶意SQL代码，利用该漏洞对数据库执行任意SQL操作。攻击者可以通过注入WAITFORDELAY命令，导致数据库响应时间延迟，从而确认SQL注入的成功。此漏洞可能导致数据库中的敏感信息泄露、篡改或删除，严重威胁系统的安全性和数据完整性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.yingjikeji.cn/sys-nd/714.html
- https://www.ddpoc.com/DVB-2024-8625.html
- https://mrxn.net/jswz/esafenet-WorkFlowAction-sqli-2.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://wiki.shikangsi.com/post/5931/
- https://mrxn.net/jswz/page/15
