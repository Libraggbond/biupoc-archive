---
title: KodExplorer 企业网盘默认口令漏洞
cve: ''
severity: 中危
type: 两高一弱2025,默认口令
vendor: ''
product: KodExplorer企业网盘
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dxqLebVwaR5kusiZP6bBhmEUuQUmL9BxXDb-Fo7e90nV83VhkJqRTr1MbVf41Z49WC25na-Z5Z9dBw8YVCKejscP4tNr
references:
- https://avd.aliyun.com/detail?id=AVD-2021-902897
- https://github.com/kalcaddle/KodExplorer
- https://kodcloud.com/
- https://www.sentinelone.com/vulnerability-database/cve-2026-6570/
- https://cve.imfht.com/product/KodExplorer?lang=en
- https://saucer-man.com/information_security/437.html
- https://blog.jasongzy.com/kodexplorer
- https://github.com/ajhalls/KODExplorer/blob/master/README.md
- https://avd.aliyun.com/detail?id=AVD-2023-6850
- https://www.exploit-db.com/exploits/51419
---

# KodExplorer 企业网盘默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dxqLebVwaR5kusiZP6bBhmEUuQUmL9BxXDb-Fo7e90nV83VhkJqRTr1MbVf41Z49WC25na-Z5Z9dBw8YVCKejscP4tNr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：两高一弱2025,默认口令
- **影响产品**：KodExplorer企业网盘
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

KodExplorer企业网盘弱口令漏洞是指KodExplorer系统中用户设置的登录密码强度不足，容易被攻击者猜测或破解。攻击者可利用弱口令登录系统，获取用户敏感信息，如企业内部文件、数据等，甚至可能控制整个网盘系统，进行文件篡改、删除等恶意操作。该漏洞的产生主要是因为用户安全意识不足，使用简单密码或未修改系统默认密码，同时系统可能缺乏有效的密码强度限制和防暴力破解措施。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2021-902897
- https://github.com/kalcaddle/KodExplorer
- https://kodcloud.com/
- https://www.sentinelone.com/vulnerability-database/cve-2026-6570/
- https://cve.imfht.com/product/KodExplorer?lang=en
- https://saucer-man.com/information_security/437.html
- https://blog.jasongzy.com/kodexplorer
- https://github.com/ajhalls/KODExplorer/blob/master/README.md
- https://avd.aliyun.com/detail?id=AVD-2023-6850
- https://www.exploit-db.com/exploits/51419
