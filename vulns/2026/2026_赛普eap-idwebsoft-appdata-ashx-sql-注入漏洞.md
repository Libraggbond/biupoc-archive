---
title: 赛普EAP /IDWebSoft/AppData.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 赛普EAP
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Cn_1qnsm-kJsDq2ezjZOfZ0yGK6Y9CIaEARrmvNJnH0Io7TRteDDLyZA5gbDuTKsavalvLBIlc1_Ty_InL3mpo_Y1I6pItCo5sP3gIc
references:
- https://cloud.tencent.com/developer/article/2597924
- https://github.com/tanjiti/sec_profile/blob/main/README_202512.md
- https://www.gm7.org/archives/13661
- https://zone.ci/secarticles/wx/477802.html
- https://bdziyi.com/61492/
- https://www.gm7.org/archives/28113
- https://idocdown.com/app/articles/blogs/detail/17530
---

# 赛普EAP /IDWebSoft/AppData.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Cn_1qnsm-kJsDq2ezjZOfZ0yGK6Y9CIaEARrmvNJnH0Io7TRteDDLyZA5gbDuTKsavalvLBIlc1_Ty_InL3mpo_Y1I6pItCo5sP3gIc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：赛普EAP
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

赛普 EAP 系统中，/IDWebSoft/AppData.ashx 接口存在 SQL 注入漏洞，该接口在处理用户提交的参数时未进行充分的过滤和参数化处理，攻击者可构造恶意 SQL 语句注入后台数据库查询，从而非法获取数据库中的敏感数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cloud.tencent.com/developer/article/2597924
- https://github.com/tanjiti/sec_profile/blob/main/README_202512.md
- https://www.gm7.org/archives/13661
- https://zone.ci/secarticles/wx/477802.html
- https://bdziyi.com/61492/
- https://www.gm7.org/archives/28113
- https://idocdown.com/app/articles/blogs/detail/17530
