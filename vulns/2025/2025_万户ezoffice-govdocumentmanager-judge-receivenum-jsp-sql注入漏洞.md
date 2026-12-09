---
title: 万户ezOFFICE govdocumentmanager_judge_receivenum.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户ezOFFICE
published: '2025-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_s8oSlwXfvUimW2ZaKgLMvOiM1hBJAwFUkfcg1SBFPBVPrfQPLMyA1bezyef0y0NJVyfPc-P9eiqngJ5UbaiCnogXQ0uPtVHXlKtZ4m8tCYVTpLQtX-Y0y63t_qoRv0
references:
- https://mrxn.net/jswz/defaultroot-ezOFFICE-govdocumentmanager_judge_receivenum-numId-sqli.html
- https://cn-sec.com/archives/4096975.html
- https://vulners.com/seebug/SSV:91581
- https://qkl.seebug.org/vuldb/ssvid-92175
- https://mrxn.net/record/202505
- https://mrxn.net/tag/ezOFFICE
- https://www.ddpoc.com/DVB-2025-9236.html
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 万户ezOFFICE govdocumentmanager_judge_receivenum.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_s8oSlwXfvUimW2ZaKgLMvOiM1hBJAwFUkfcg1SBFPBVPrfQPLMyA1bezyef0y0NJVyfPc-P9eiqngJ5UbaiCnogXQ0uPtVHXlKtZ4m8tCYVTpLQtX-Y0y63t_qoRv0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-05-29
- **PoC 状态**：Not yet public

## 描述

万户OA ezoffice是万户网络协同办公产品多年来一直将主要精力致力于中高端市场的一款OA协同办公软件产品，统一的基础管理平台，实现用户数据统一管理、权限统一分配、身份统一认证。统一规划门户网站群和协同办公平台，将外网信息维护、客户服务、互动交流和日常工作紧密结合起来，有效提高工作效率。万户ezOFFICE govdocumentmanager_judge_receivenum.jsp接口存在SQL注入漏洞，未授权的攻击者可利用此漏洞获取数据库权限，深入利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/defaultroot-ezOFFICE-govdocumentmanager_judge_receivenum-numId-sqli.html
- https://cn-sec.com/archives/4096975.html
- https://vulners.com/seebug/SSV:91581
- https://qkl.seebug.org/vuldb/ssvid-92175
- https://mrxn.net/record/202505
- https://mrxn.net/tag/ezOFFICE
- https://www.ddpoc.com/DVB-2025-9236.html
- https://github.com/Mr-xn/Penetration_Testing_POC
