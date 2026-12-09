---
title: Webmin Package Updates update.cgi命令注入漏洞
cve: ''
severity: 高危
type: Injection
vendor: webmin
product: Webmin
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/96tkxHUod7bP-qT_RvZDy83Oll9JHZtZjfo5cuQ7u7P2J4-tfW_hJVHOk5WuSghQODeLHtPmkrlPStqdQIKow1_Q2wqxufeb8A
references:
- https://vuldb.com/vuln/136530
- https://www.exploit-db.com/exploits/46984
- https://www.sentinelone.com/vulnerability-database/cve-2020-35606/
- https://nvd.nist.gov/vuln/detail/cve-2019-12840
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=31756
- https://avd.aliyun.com/detail?id=AVD-2019-12840
- https://www.tenablecloud.cn/plugins/nessus/146488
- https://github.com/rapid7/metasploit-framework/blob/master//modules/exploits/linux/http/webmin_package_updates_rce.rb
- https://www.secrss.com/articles/13086
- https://juejin.cn/post/7166246223614214151
---

# Webmin Package Updates update.cgi命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/96tkxHUod7bP-qT_RvZDy83Oll9JHZtZjfo5cuQ7u7P2J4-tfW_hJVHOk5WuSghQODeLHtPmkrlPStqdQIKow1_Q2wqxufeb8A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Injection
- **影响产品**：Webmin
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Webmin存在命令注入漏洞，该漏洞是由于对软件包更新模块对输入验证不足造成的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vuldb.com/vuln/136530
- https://www.exploit-db.com/exploits/46984
- https://www.sentinelone.com/vulnerability-database/cve-2020-35606/
- https://nvd.nist.gov/vuln/detail/cve-2019-12840
- https://www.broadcom.com/support/security-center/attacksignatures/detail?asid=31756
- https://avd.aliyun.com/detail?id=AVD-2019-12840
- https://www.tenablecloud.cn/plugins/nessus/146488
- https://github.com/rapid7/metasploit-framework/blob/master//modules/exploits/linux/http/webmin_package_updates_rce.rb
- https://www.secrss.com/articles/13086
- https://juejin.cn/post/7166246223614214151
