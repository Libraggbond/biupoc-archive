---
title: Walle Devops /api/passport/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令,两高一弱2025
vendor: ''
product: WalleDevops
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RtmDxwAIyK3hMrYV-mBYIR568hHQJacuaeeh2K0acK_ACI_d7lLcdqFrnVrQ0sx8wtyiaK5n_O_5LCS3PoReuuCh6We0Iw7ARE1HQv5a
references:
- https://cn-sec.com/archives/2235990.html
- https://www.sppc.edu.cn/_upload/article/files/7f/b7/ca5bd645413ea76b39b296414569/21d9f139-f611-4a29-96fe-ffee79c35669.docx
- https://www.cnblogs.com/yfceshi/p/18991662
- https://blog.gitcode.com/2328134bd5eff720955f1070516c6edd.html
- https://juejin.cn/post/7375006864054468648
---

# Walle Devops /api/passport/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RtmDxwAIyK3hMrYV-mBYIR568hHQJacuaeeh2K0acK_ACI_d7lLcdqFrnVrQ0sx8wtyiaK5n_O_5LCS3PoReuuCh6We0Iw7ARE1HQv5a) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令,两高一弱2025
- **影响产品**：WalleDevops
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

Walle Devops 是一款开源的自动化部署工具，广泛应用于企业的持续集成和部署流程中。该漏洞是由于系统存在默认账户（email: super@walle-web.io，password: Walle123），攻击者可以利用该默认账户登录系统，获取管理员权限，从而对系统进行未授权的操作，可能导致敏感信息泄露、数据篡改和服务中断等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2235990.html
- https://www.sppc.edu.cn/_upload/article/files/7f/b7/ca5bd645413ea76b39b296414569/21d9f139-f611-4a29-96fe-ffee79c35669.docx
- https://www.cnblogs.com/yfceshi/p/18991662
- https://blog.gitcode.com/2328134bd5eff720955f1070516c6edd.html
- https://juejin.cn/post/7375006864054468648
