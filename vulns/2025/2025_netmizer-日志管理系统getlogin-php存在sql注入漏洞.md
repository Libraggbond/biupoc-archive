---
title: NetMizer 日志管理系统getlogin.php存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: NetMizer
published: '2025-04-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7G1_Q7f9ugQcRrujNmICTcXlIMinm8YVHAkFeV4WyEcLNanVPP5npaMHsoNIIl9waPSN_zQiCyZK55TT-UOOaYyynEBe05GiBDJ0HIZsP3KUkfzOTnmf
references:
- https://mrxn.net/jswz/netmizer-data-login-getlogin-usersessionid-sqli.html
- https://www.ddpoc.com/DVB-2025-9060.html
- https://cn-sec.com/archives/3957219.html
- https://avd.aliyun.com/detail?id=AVD-2021-908777
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-46645
- https://mrxn.net/jswz/netmizer-data-login-dologin-username-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# NetMizer 日志管理系统getlogin.php存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7G1_Q7f9ugQcRrujNmICTcXlIMinm8YVHAkFeV4WyEcLNanVPP5npaMHsoNIIl9waPSN_zQiCyZK55TT-UOOaYyynEBe05GiBDJ0HIZsP3KUkfzOTnmf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：NetMizer
- **收录日期**：2025-04-09
- **PoC 状态**：Not yet public

## 描述

NetMizer 日志管理系统dologin.php存在SQL注入漏洞这是一个集内容管理与发布于一体的智能平台，广泛服务于新闻媒体及内容创作行业。平台支持多端协同和多渠道分发，拥有素材管理、内容编辑、智能审核等核心功能，并通过技术辅助创作与数据分析，显著提升内容生产效率与传播质量。从内容采集到发布实现全流程覆盖，优化工作流程，提高传播的精准度和时效性，帮助用户在数字化内容生态中实现高效协作与影响力扩展。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/netmizer-data-login-getlogin-usersessionid-sqli.html
- https://www.ddpoc.com/DVB-2025-9060.html
- https://cn-sec.com/archives/3957219.html
- https://avd.aliyun.com/detail?id=AVD-2021-908777
- https://www.cnvd.org.cn/flaw/show/CNVD-2019-46645
- https://mrxn.net/jswz/netmizer-data-login-dologin-username-sqli.html
- https://github.com/Mr-xn/Penetration_Testing_POC
