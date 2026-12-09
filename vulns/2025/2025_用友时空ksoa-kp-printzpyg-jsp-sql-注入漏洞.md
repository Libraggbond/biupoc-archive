---
title: 用友时空KSOA /kp/PrintZPYG.jsp SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 用友
product: 用友时空KSOA
published: '2025-02-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YNxc4VuSS6aG17ghbHjAs9LjFnIYjXD3NfO_2GmLYLyHE9g7a-VaMxEHNAAva3jKnPBzNMmIsBbtijLXSiEZvn2PbMUfvrjYXh_QI3fu
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZPYG.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/fengzun/articles/18335753
- https://www.ddpoc.com/DVB-2024-7708.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-15434
- https://www.sentinelone.com/vulnerability-database/cve-2025-15434/
- https://github.com/zan8in/wy876-POC
- https://cn-sec.com/archives/3005447.html
- https://blog.csdn.net/m0_50488257/article/details/138213493
- https://zhuanlan.zhihu.com/p/658151338
- https://www.cnblogs.com/0day-li/p/19007070
---

# 用友时空KSOA /kp/PrintZPYG.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YNxc4VuSS6aG17ghbHjAs9LjFnIYjXD3NfO_2GmLYLyHE9g7a-VaMxEHNAAva3jKnPBzNMmIsBbtijLXSiEZvn2PbMUfvrjYXh_QI3fu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：用友时空KSOA
- **收录日期**：2025-02-24
- **PoC 状态**：Not yet public

## 描述

用友时空 KSOA 是建立在 SOA 理念指导下研发的新一代产品，是根据流通企业前沿的 IT 需求推出的统一的IT基础架构，它可以让流通企业各个时期建立的 IT 系统之间彼此轻松对话。用友时空KSOA系统 PrintZPYG.jsp 接口处存在 SQL 注入漏洞，未经身份验证的远程攻击者可以利用该漏洞获取数据库中的敏感信息，甚至在高权限的情况下向服务器写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3PrintZPYG.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/fengzun/articles/18335753
- https://www.ddpoc.com/DVB-2024-7708.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-15434
- https://www.sentinelone.com/vulnerability-database/cve-2025-15434/
- https://github.com/zan8in/wy876-POC
- https://cn-sec.com/archives/3005447.html
- https://blog.csdn.net/m0_50488257/article/details/138213493
- https://zhuanlan.zhihu.com/p/658151338
- https://www.cnblogs.com/0day-li/p/19007070
