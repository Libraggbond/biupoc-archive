---
title: 停车场后台管理系统GetPolicyPass存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 停车场后台管理系统
published: '2025-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a9Rcpap3VtQNZkzqEV9rcH3gtGSI8wgFGTY1U6ljQPtfkgRTh-Jky6-R2klaw3jkTyXuCGyZW6i3u-NLyIj5k3f7wskisAUU7M3QKJN-L5spMbsde7_6Tw
references:
- https://www.ddpoc.com/DVB-2025-8751.html
- https://47.114.112.33/DVB-2025-8751.html
---

# 停车场后台管理系统GetPolicyPass存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a9Rcpap3VtQNZkzqEV9rcH3gtGSI8wgFGTY1U6ljQPtfkgRTh-Jky6-R2klaw3jkTyXuCGyZW6i3u-NLyIj5k3f7wskisAUU7M3QKJN-L5spMbsde7_6Tw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：停车场后台管理系统
- **收录日期**：2025-02-09
- **PoC 状态**：Not yet public

## 描述

停车场后台管理系统是一种专为停车场管理者设计的综合管理平台，旨在提供全面、高效、智能的停车场运营管理解决方案，系统利用现代信息技术，如物联网、大数据、云计算等，实现对停0车场内车辆进出、车位管理、费用结算、安全监控等各个环节的自动化、智能化管理。该系统能够显著提升停车场的管理效率，降低运营成本，并为车主提供更加便捷、舒适的停车体验。。系统GetPolicyPass存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8751.html
- https://47.114.112.33/DVB-2025-8751.html
