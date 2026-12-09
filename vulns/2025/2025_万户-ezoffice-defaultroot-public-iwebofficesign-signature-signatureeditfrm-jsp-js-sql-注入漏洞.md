---
title: 万户 ezOFFICE /defaultroot/public/iWebOfficeSign/Signature/SignatureEditFrm.jsp;.js SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 万户
product: 万户ezOFFICE
published: '2025-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I1K9C1nIWBsfnRv62OQZ28vlcAEW3rsZHyi0uFdTZU8TybHcQOdxFGTQZUv0wnQo8xDnEMH7g_1ClJrxC6G4CBb634wUrKia3Nje9ylohoqgbAcRHyj8DTfAf__uRjELyr57FKn8_AzcnigMqDCMArm_gA
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezoffice%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0SignatureEditFrm%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/mashiro_hibiki/article/details/143382868
- https://cn-sec.com/archives/3355278.html
- https://ddpoc.com/DVB-2024-8374.html
- https://cn-sec.com/archives/3377549.html
- https://cn-sec.com/archives/3340483.html
- https://cn-sec.com/archives/3319767.html
---

# 万户 ezOFFICE /defaultroot/public/iWebOfficeSign/Signature/SignatureEditFrm.jsp;.js SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I1K9C1nIWBsfnRv62OQZ28vlcAEW3rsZHyi0uFdTZU8TybHcQOdxFGTQZUv0wnQo8xDnEMH7g_1ClJrxC6G4CBb634wUrKia3Nje9ylohoqgbAcRHyj8DTfAf__uRjELyr57FKn8_AzcnigMqDCMArm_gA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-03-14
- **PoC 状态**：Not yet public

## 描述

万户OA ezoffice是一款中高端市场的OA协同办公软件产品，提供统一的基础管理平台。该漏洞存在于万户 ezOFFICE 的 /defaultroot/public/iWebOfficeSign/Signature/SignatureEditFrm.jsp;.js 文件中，攻击者可以通过SQL注入获取数据库权限，进一步利用可获取服务器权限，可能导致敏感信息泄露和系统被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezoffice%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0SignatureEditFrm%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/mashiro_hibiki/article/details/143382868
- https://cn-sec.com/archives/3355278.html
- https://ddpoc.com/DVB-2024-8374.html
- https://cn-sec.com/archives/3377549.html
- https://cn-sec.com/archives/3340483.html
- https://cn-sec.com/archives/3319767.html
